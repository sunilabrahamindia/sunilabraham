#!/usr/bin/env python3
"""
wayback-last-archiver.py

Archive the latest N pages from the TSAP pages.json file to the Internet
Archive Wayback Machine. Defaults to the latest 10 pages.

The latest N are selected by their `created` date. Every selected URL is
submitted for a fresh Wayback snapshot, even if it appears in the archive
log. The shared archive log is retained as a history of successful saves.

The repository is strictly READ ONLY. Runtime data remains under
~/Documents/Reports/WaybackMachine/ and shares archive_log.json with the
random archiver so both scripts recognise one another's successful saves.

Usage:
    python3 wayback-last-archiver.py       # latest 10
    python3 wayback-last-archiver.py 25    # latest 25
    python3 wayback-last-archiver.py 100   # latest 100

External dependency: requests
"""

from __future__ import annotations

import json
import signal
import sys
import time
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import quote

import requests

# --------------------------------------------------------------------------
# Configuration
# --------------------------------------------------------------------------

REPO_ROOT = Path.home() / "Projects" / "sunilabraham"
SITE_BASE_URL = "https://sunilabraham.in"
PAGES_JSON_CANDIDATES: tuple[Path, ...] = (
    REPO_ROOT / "pages.json",
    REPO_ROOT / "_data" / "pages.json",
    REPO_ROOT / "assets" / "data" / "pages.json",
    REPO_ROOT / "_site" / "pages.json",
)

DATA_ROOT = Path.home() / "Documents" / "Reports" / "WaybackMachine"
LOGS_DIR = DATA_ROOT / "logs"
REPORTS_DIR = DATA_ROOT / "reports"
ARCHIVE_LOG_FILE = DATA_ROOT / "archive_log.json"

DEFAULT_LIMIT = 10
DELAY_SECONDS = 20
RATE_LIMIT_WAIT_SECONDS = 300
MAX_NETWORK_RETRIES = 3
NETWORK_RETRY_BACKOFF_SECONDS = 10
REQUEST_TIMEOUT_SECONDS = 60
WAYBACK_SAVE_URL_TEMPLATE = "https://web.archive.org/save/{url}"
USER_AGENT = "wayback-last-archiver/1.0 (+https://sunilabraham.in)"


# --------------------------------------------------------------------------
# Data structures
# --------------------------------------------------------------------------

@dataclass
class PageEntry:
    url: str
    title: str
    created: date


@dataclass
class ArchiveSuccess:
    url: str
    snapshot_url: str
    timestamp: str
    http_status: int


@dataclass
class ArchiveFailure:
    url: str
    title: str
    reason: str
    timestamp: str


@dataclass
class RunStats:
    start_time: datetime
    finish_time: datetime | None = None
    attempted: int = 0
    successes: list[ArchiveSuccess] = field(default_factory=list)
    failures: list[ArchiveFailure] = field(default_factory=list)
    skipped: int = 0


class GracefulShutdown:
    """Record Ctrl+C / SIGTERM and stop after the current request."""

    def __init__(self) -> None:
        self.stop_requested = False
        signal.signal(signal.SIGINT, self._handle_signal)
        signal.signal(signal.SIGTERM, self._handle_signal)

    def _handle_signal(self, signum: int, frame: Any) -> None:
        print("\nInterrupt received. Finishing current request, then exiting cleanly...")
        self.stop_requested = True


# --------------------------------------------------------------------------
# Runtime data and persistent archive log
# --------------------------------------------------------------------------

def ensure_runtime_directories() -> None:
    for directory in (DATA_ROOT, LOGS_DIR, REPORTS_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    if not ARCHIVE_LOG_FILE.exists():
        ARCHIVE_LOG_FILE.write_text(
            json.dumps({"entries": []}, indent=2),
            encoding="utf-8",
        )


def load_archive_log() -> list[dict[str, Any]]:
    try:
        raw = json.loads(ARCHIVE_LOG_FILE.read_text(encoding="utf-8"))
        if not isinstance(raw, dict) or not isinstance(raw.get("entries", []), list):
            raise ValueError("archive log must contain an 'entries' list")
        return raw.get("entries", [])
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, OSError, ValueError) as exc:
        # Do not treat a damaged log as empty: that could cause repeat saves.
        raise RuntimeError(
            f"Could not safely read archive log {ARCHIVE_LOG_FILE}: {exc}"
        ) from exc


def recently_archived_url_set(
    entries: list[dict[str, Any]],
    now: datetime,
    cooldown: timedelta = timedelta(hours=48),
) -> set[str]:
    """Return URLs with a successful snapshot recorded within the cooldown."""
    recent: set[str] = set()
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        url = entry.get("url")
        raw_timestamp = entry.get("timestamp")
        if not url or not isinstance(raw_timestamp, str):
            continue
        try:
            captured_at = datetime.fromisoformat(raw_timestamp)
            if captured_at.tzinfo is None:
                captured_at = captured_at.replace(tzinfo=timezone.utc)
            else:
                captured_at = captured_at.astimezone(timezone.utc)
        except ValueError:
            continue
        age = now - captured_at
        # Treat future timestamps conservatively as recent as well.
        if age < cooldown:
            recent.add(str(url))
    return recent


def save_archive_log(entries: list[dict[str, Any]]) -> None:
    # Atomic replacement protects the existing log if the process is interrupted.
    temporary = ARCHIVE_LOG_FILE.with_suffix(".json.tmp")
    temporary.write_text(
        json.dumps({"entries": entries}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    temporary.replace(ARCHIVE_LOG_FILE)


def append_success_to_log(
    entries: list[dict[str, Any]],
    success: ArchiveSuccess,
) -> None:
    entries.append({
        "url": success.url,
        "snapshot_url": success.snapshot_url,
        "timestamp": success.timestamp,
        "http_status": success.http_status,
    })


# --------------------------------------------------------------------------
# Read and select the latest N pages from pages.json
# --------------------------------------------------------------------------

def locate_pages_json() -> Path:
    for candidate in PAGES_JSON_CANDIDATES:
        if candidate.is_file():
            return candidate
    searched = "\n".join(f"  - {path}" for path in PAGES_JSON_CANDIDATES)
    raise FileNotFoundError(f"pages.json was not found. Checked:\n{searched}")


def parse_created(value: Any, context: str) -> date:
    if not isinstance(value, str):
        raise ValueError(f"Missing or invalid 'created' date for {context}: {value!r}")
    try:
        return date.fromisoformat(value.strip())
    except ValueError as exc:
        raise ValueError(
            f"Invalid 'created' date for {context}: {value!r}; expected YYYY-MM-DD"
        ) from exc


def normalise_url(value: Any, context: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing permalink/URL for {context}")
    value = value.strip()
    if value.startswith(("http://", "https://")):
        return value
    path = value if value.startswith("/") else f"/{value}"
    return SITE_BASE_URL.rstrip("/") + path


def load_latest_pages(
    limit: int,
    source: Path | None = None,
) -> tuple[list[PageEntry], Path, int]:
    source = source or locate_pages_json()
    try:
        raw = json.loads(source.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Could not read/parse {source}: {exc}") from exc

    items = raw.get("pages") if isinstance(raw, dict) else raw
    if not isinstance(items, list):
        raise ValueError(
            "Unsupported pages.json structure: expected a list or an object "
            "containing a 'pages' list"
        )

    parsed: list[tuple[date, int, PageEntry]] = []
    invalid_count = 0

    for position, item in enumerate(items):
        if not isinstance(item, dict):
            invalid_count += 1
            continue

        label = item.get("title") or f"item {position + 1}"
        try:
            created = parse_created(item.get("created"), str(label))
            url = normalise_url(item.get("permalink") or item.get("url"), str(label))
        except ValueError as exc:
            invalid_count += 1
            print(f"Warning: excluding pages.json entry {position + 1}: {exc}")
            continue

        page = PageEntry(url=url, title=str(label), created=created)
        # Original position is a stable tie-breaker for same-day entries.
        parsed.append((created, position, page))

    # Sort by date, regardless of the current order in pages.json.
    parsed.sort(key=lambda row: (row[0], -row[1]), reverse=True)

    # Select the latest N records first. Deduplicate only within this window;
    # do not backfill duplicate URLs with older pages.
    latest_records = parsed[:limit]
    latest: list[PageEntry] = []
    seen_urls: set[str] = set()
    for _, _, page in latest_records:
        if page.url not in seen_urls:
            seen_urls.add(page.url)
            latest.append(page)

    # Submit oldest-to-newest inside the selected latest-N window.
    latest.sort(key=lambda page: (page.created, page.url))
    return latest, source, invalid_count


# --------------------------------------------------------------------------
# Wayback Machine archiving
# --------------------------------------------------------------------------

def archive_url(url: str, session: requests.Session) -> tuple[bool, int, str]:
    save_url = WAYBACK_SAVE_URL_TEMPLATE.format(
        url=quote(url, safe=":/?=&%#@+,$!()*'~-")
    )
    response = session.get(
        save_url,
        headers={"User-Agent": USER_AGENT},
        timeout=REQUEST_TIMEOUT_SECONDS,
        allow_redirects=False,
        stream=True,
    )
    try:
        status_code = response.status_code
        headers = response.headers
    finally:
        response.close()

    if status_code == 429:
        return False, status_code, "Rate limited by Wayback Machine (HTTP 429)"
    if status_code >= 400:
        return False, status_code, f"Wayback Machine returned HTTP {status_code}"

    snapshot_path = headers.get("Content-Location") or headers.get("Location")
    if snapshot_path:
        snapshot_url = (
            snapshot_path
            if snapshot_path.startswith(("http://", "https://"))
            else "https://web.archive.org" + snapshot_path
        )
    else:
        snapshot_url = save_url

    return True, status_code, snapshot_url


def countdown_sleep(seconds: int, shutdown: GracefulShutdown) -> None:
    remaining = seconds
    while remaining > 0 and not shutdown.stop_requested:
        print(
            f"  Waiting {remaining:>4}s until next request...",
            end="\r",
            flush=True,
        )
        time.sleep(1)
        remaining -= 1
    print(" " * 55, end="\r")


def archive_with_retries(
    url: str,
    session: requests.Session,
    shutdown: GracefulShutdown,
) -> tuple[bool, int, str]:
    network_attempts = 0

    while not shutdown.stop_requested:
        try:
            success, status_code, message = archive_url(url, session)
        except requests.RequestException as exc:
            network_attempts += 1
            if network_attempts > MAX_NETWORK_RETRIES:
                return (
                    False,
                    0,
                    f"Network error after {MAX_NETWORK_RETRIES} retries: {exc}",
                )
            print(
                f"Network error ({exc}). Retrying in "
                f"{NETWORK_RETRY_BACKOFF_SECONDS}s "
                f"({network_attempts}/{MAX_NETWORK_RETRIES})..."
            )
            countdown_sleep(NETWORK_RETRY_BACKOFF_SECONDS, shutdown)
            continue

        if not success and status_code == 429:
            print(
                f"Rate limited (HTTP 429). Waiting "
                f"{RATE_LIMIT_WAIT_SECONDS // 60} minutes before retrying..."
            )
            countdown_sleep(RATE_LIMIT_WAIT_SECONDS, shutdown)
            continue

        return success, status_code, message

    return False, 0, "Aborted before completion due to user interrupt"


# --------------------------------------------------------------------------
# Reporting
# --------------------------------------------------------------------------

def write_report(
    stats: RunStats,
    report_path: Path,
    limit: int,
    selected_pages: list[PageEntry],
    source: Path,
    invalid_count: int,
) -> None:
    finish = stats.finish_time or datetime.now(timezone.utc)
    lines = [
        "# Wayback Last Archiver Report",
        "",
        f"- Source: `{source}`",
        f"- Latest-N limit: {limit}",
        f"- Pages selected by `created` (after URL deduplication): {len(selected_pages)}",
        f"- Entries excluded (invalid/missing date or URL): {invalid_count}",
        f"- Start time: {stats.start_time.isoformat()}",
        f"- Finish time: {finish.isoformat()}",
        f"- Elapsed time: {finish - stats.start_time}",
        f"- Attempted: {stats.attempted}",
        f"- Successful: {len(stats.successes)}",
        f"- Failed: {len(stats.failures)}",
        f"- Skipped (successful snapshot within the last 48 hours): {stats.skipped}",
        "",
    ]

    if stats.successes:
        created_by_url = {
            page.url: page.created.isoformat()
            for page in selected_pages
        }
        lines += [
            "## Successful archives",
            "",
            "| Created | Original URL | Snapshot URL | Timestamp | HTTP Status |",
            "|---|---|---|---|---|",
        ]
        for item in stats.successes:
            created = created_by_url.get(item.url, "-")
            lines.append(
                f"| {created} | {item.url} | {item.snapshot_url} | "
                f"{item.timestamp} | {item.http_status} |"
            )
        lines.append("")

    if stats.failures:
        lines += [
            "## Failures",
            "",
            "| Original URL | Reason | Timestamp |",
            "|---|---|---|",
        ]
        for item in stats.failures:
            safe_reason = item.reason.replace("|", "\\|").replace("\n", " ")
            lines.append(
                f"| {item.url} | {safe_reason} | {item.timestamp} |"
            )
        lines.append("")

    report_path.write_text("\n".join(lines), encoding="utf-8")


def timestamped_paths() -> tuple[Path, Path]:
    now = datetime.now()
    tag = now.strftime("%Y%m%d_%H%M%S")
    session_log = LOGS_DIR / f"last-session_{tag}.log"
    report = REPORTS_DIR / (
        f"wayback-last-report-{now.strftime('%Y-%m-%d-%H%M%S')}.md"
    )
    return session_log, report


# --------------------------------------------------------------------------
# Main orchestration
# --------------------------------------------------------------------------

def parse_limit(argv: list[str]) -> int:
    if len(argv) > 2:
        raise ValueError("Usage: python3 wayback-last-archiver.py [N]")
    if len(argv) == 1:
        return DEFAULT_LIMIT
    try:
        limit = int(argv[1])
    except ValueError as exc:
        raise ValueError("N must be a positive integer") from exc
    if limit < 1:
        raise ValueError("N must be a positive integer")
    return limit


def run(limit: int) -> None:
    ensure_runtime_directories()
    log_entries = load_archive_log()
    shutdown = GracefulShutdown()
    session_log_path, report_path = timestamped_paths()

    def log_line(message: str) -> None:
        print(message)
        with session_log_path.open("a", encoding="utf-8") as handle:
            handle.write(message + "\n")

    selected_pages, source, invalid_count = load_latest_pages(limit)
    log_line(f"Using pages.json: {source}")
    log_line(
        f"Found {len(selected_pages)} page(s) in the latest-{limit} selection; "
        f"excluded {invalid_count} invalid entr(y/ies)."
    )
    log_line(
        "Selection is based on 'created'; previous snapshots older than "
        "48 hours do not prevent a fresh submission."
    )

    # Only enforce the 48-hour local resubmission cooldown. Older snapshots
    # never prevent a page from being submitted again.
    now = datetime.now(timezone.utc)
    recent_urls = recently_archived_url_set(log_entries, now)
    pending_pages = [
        page for page in selected_pages
        if page.url not in recent_urls
    ]

    stats = RunStats(start_time=now)
    stats.skipped = len(selected_pages) - len(pending_pages)
    log_line(
        f"Skipped because a successful snapshot is less than 48 hours old: "
        f"{stats.skipped}"
    )
    log_line(f"Pages to archive: {len(pending_pages)}")

    with requests.Session() as session:
        for index, page in enumerate(pending_pages, start=1):
            if shutdown.stop_requested:
                log_line("Stopping before next request due to user interrupt.")
                break

            stats.attempted += 1
            log_line(
                f"[{index}/{len(pending_pages)}] Archiving "
                f"({page.created.isoformat()}): {page.title}"
            )
            log_line(f"    {page.url}")

            success, status_code, message = archive_with_retries(
                page.url,
                session,
                shutdown,
            )
            now_iso = datetime.now(timezone.utc).isoformat()

            if success:
                log_line(f"    HTTP {status_code} -> {message}")
                record = ArchiveSuccess(
                    page.url,
                    message,
                    now_iso,
                    status_code,
                )
                stats.successes.append(record)
                append_success_to_log(log_entries, record)
                save_archive_log(log_entries)  # Persist every success immediately.
            else:
                if message != "Aborted before completion due to user interrupt":
                    log_line(f"    Failed (HTTP {status_code}): {message}")
                    stats.failures.append(
                        ArchiveFailure(
                            page.url,
                            page.title,
                            message,
                            now_iso,
                        )
                    )

            if shutdown.stop_requested:
                log_line("Interrupt detected after current request. Exiting cleanly.")
                break

            if index < len(pending_pages):
                countdown_sleep(DELAY_SECONDS, shutdown)

    stats.finish_time = datetime.now(timezone.utc)
    write_report(
        stats,
        report_path,
        limit,
        selected_pages,
        source,
        invalid_count,
    )
    save_archive_log(log_entries)
    log_line(f"Report written to: {report_path}")
    log_line(f"Shared archive log saved to: {ARCHIVE_LOG_FILE}")


if __name__ == "__main__":
    try:
        run(parse_limit(sys.argv))
    except (FileNotFoundError, ValueError, RuntimeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
    except Exception as exc:  # noqa: BLE001 - top-level safety net
        print(f"Unexpected fatal error: {exc}", file=sys.stderr)
        sys.exit(1)
