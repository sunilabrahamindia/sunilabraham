#!/usr/bin/env python3
"""Build and validate the independent EDRL II EPUB 3 edition."""
from pathlib import Path
import re
import html
import shutil
import subprocess
import sys
import zipfile
import urllib.request
import xml.etree.ElementTree as ET
import posixpath
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "ebook" / "edrl-ii"
EPUB = BASE / "epub"
OUT = EPUB / "output"
MANIFEST = BASE / "manifest.yml"
FRONT_MATTER = EPUB / "front-matter.md"
FOREWORD_SOURCE = EPUB / "content" / "foreword.md"
OUT.mkdir(parents=True, exist_ok=True)
COVER_URL = "https://raw.githubusercontent.com/sunilabrahamindia/sunilabrahammedia/main/amaa/edrl-ii-v0.2.jpg"
COVER_PATH = OUT / "edrl-ii-cover.jpg"
AUTHOR_PHOTO_URL = "https://raw.githubusercontent.com/sunilabrahamindia/sunilabrahammedia/main/amaa/a-m-a-ayrookuzhiel-print-book-photo-01.png"
AUTHOR_PHOTO_PATH = OUT / "author-portrait.png"

def parse_manifest(path):
    items = []
    current = None
    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"\s*-\s*order:\s*(\d+)", line)
        if match:
            if current:
                items.append(current)
            current = {"order": int(match.group(1))}
            continue
        if current is not None:
            match = re.match(r'^\s*(title|source|publication_date|publication_note|date_precision):\s*"((?:[^"\\]|\\.)*)"\s*$', line)
            if match:
                current[match.group(1)] = match.group(2).replace(r'\"', '"').replace(r'\\', '\\')
    if current:
        items.append(current)
    items.sort(key=lambda item: item["order"])
    if [item["order"] for item in items] != list(range(1, len(items) + 1)):
        raise SystemExit("Manifest order values must be consecutive, starting at 1.")
    return items

def remove_section(lines, heading_pattern):
    """Return (remaining lines, removed section lines) for a level 2+ heading."""
    start = next((i for i, line in enumerate(lines) if re.match(heading_pattern, line.strip(), re.I)), None)
    if start is None:
        return lines, []
    end = next((i for i in range(start + 1, len(lines)) if re.match(r"^#{1,6}\s+", lines[i].strip())), len(lines))
    return lines[:start] + lines[end:], lines[start:end]

def promote_headings(lines):
    """Match print-book heading promotion inside an omitted Full text wrapper.

    Both Markdown and raw HTML headings are used in the source essays.
    Promote H3-H6 by one level, but leave H2 unchanged beneath the book's H1.
    """
    promoted = []
    for line in lines:
        line = re.sub(
            r"^(#{3,6})(?=\\s)",
            lambda match: match.group(1)[1:],
            line,
        )
        line = re.sub(
            r"(<\\s*/?\\s*h)([3-6])(?=[\\s>])",
            lambda match: match.group(1) + str(int(match.group(2)) - 1),
            line,
            flags=re.I,
        )
        promoted.append(line)
    return promoted

def tidy_markdown(text):
    text = re.sub(r"^\s*\{%.*?%\}\s*$", "", text, flags=re.M)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"<style\b[^>]*>.*?</style\s*>", "", text, flags=re.I | re.S)
    # Preserve explicitly marked poems as Pandoc fenced divs before stripping
    # the source's presentation-only HTML wrappers. This retains poem semantics
    # through conversion to EPUB XHTML, where epub.css can centre the verses.
    poem_pattern = re.compile(
        r'<div\b(?=[^>]*\bclass=["\']poem["\'])(?=[^>]*\bmarkdown=["\']1["\'])[^>]*>(.*?)</div\s*>',
        flags=re.I | re.S,
    )
    text, _poem_count = poem_pattern.subn(
        lambda match: "\n::: {.poem}\n" + match.group(1).strip() + "\n:::\n",
        text,
    )
    text = re.sub(r'<div\s+class=["\']full-text["\']\s+markdown=["\']1["\']\s*>', "", text, flags=re.I)
    # Strip other presentation-only div wrappers; poem wrappers have already
    # been converted to Pandoc fenced divs and are therefore preserved.
    text = re.sub(r"<div\b[^>]*>|</div\s*>", "", text, flags=re.I)
    # XHTML requires explicit closing syntax for HTML void elements.
    text = re.sub(r"<br\s*/?>", "<br />", text, flags=re.I)
    text = re.sub(r"<hr\s*/?>", "<hr />", text, flags=re.I)
    # Convert source paragraphs inside raw note lists into safe inline
    # breaks before converting the list wrappers to Markdown. Leaving <p>
    # elements inside a Markdown-generated paragraph creates invalid nested
    # XHTML paragraphs in EPUB readers.
    text = re.sub(r"</p>\s*<p\b[^>]*>", "<br /><br />", text, flags=re.I)
    text = re.sub(r"</?p\b[^>]*>", "", text, flags=re.I)
    # Convert raw HTML lists to Markdown so malformed source list wrappers
    # cannot produce invalid XHTML when Pandoc splits the book into chapters.
    text = re.sub(r"</?(?:ol|ul)\b[^>]*>", "", text, flags=re.I)
    text = re.sub(
        r'<li\b[^>]*\bid=["\']note-([^"\']+)["\'][^>]*>',
        lambda match: f'\n1. <span id="note-{match.group(1)}"></span>',
        text,
        flags=re.I,
    )
    text = re.sub(r"<li\b[^>]*>", "\n- ", text, flags=re.I)
    text = re.sub(r"</li\s*>", "\n", text, flags=re.I)
    # Internal TSAP page links are not useful navigation in a standalone book.
    text = re.sub(r"\[([^\]]+)\]\((?:https?://sunilabraham\.in)?/(?!#)[^)]*\)", r"\1", text)
    text = re.sub(r"\n[ \t]*\n(?:[ \t]*\n)+", "\n\n", text)
    return text.strip()

def clean_source(path):
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"\A---\s*\n.*?\n---\s*\n", "", text, flags=re.S)
    text = re.sub(r"^\s*\{%.*?%\}\s*$", "", text, flags=re.M)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    # Remove the website introduction and generated article Contents list.
    # The first heading after that list is the beginning of the essay itself.
    contents_heading = re.search(
        r'(?im)^\s*(?:<h[1-6]\b[^>]*>\s*Contents\s*</h[1-6]>|#{1,6}\s+Contents\b[^\n]*)\s*',
        text,
    )
    if contents_heading:
        tail = text[contents_heading.end():]
        next_heading = re.search(r'(?im)^\s*(?:<h[1-6]\b|#{1,6}\s+)', tail)
        text = tail[next_heading.start():] if next_heading else ""

    lines = text.splitlines()

    # Dedicated full-text pages have a web introduction before their Contents list.
    # Summary pages use a Full text section, with publication metadata outside it.
    full_index = next((i for i, line in enumerate(lines)
                       if re.match(r"^##\s+Full\s+[Tt]ext\b", line.strip())), None)
    notes_section = []
    if full_index is not None:
        main = lines[full_index + 1:]
        publication_index = next((i for i, line in enumerate(main)
                                  if re.match(r"^##\s+Publication\b", line.strip())), len(main))
        main = main[:publication_index]
        # Notes are sometimes placed after Publication; always collect them separately.
        _, notes_section = remove_section(lines, r"^#{1,6}\s+Notes\b")
        main, embedded_notes = remove_section(main, r"^#{1,6}\s+Notes\b")
        if not notes_section:
            notes_section = embedded_notes
        # The source page's H2 "Full text" wrapper is omitted from the book.
        # Promote its internal headings so the essay starts at H2 beneath the book's H1.
        main = promote_headings(main)
        notes_section = promote_headings(notes_section)
    else:
        # Drop the introductory web description and generated contents list.
        contents_index = next((i for i, line in enumerate(lines)
                               if re.match(r"^##\s+Contents\b", line.strip())), None)
        if contents_index is not None:
            next_heading = next((i for i in range(contents_index + 1, len(lines))
                                 if re.match(r"^#{1,6}\s+", lines[i].strip())), len(lines))
            lines = lines[next_heading:]
        main = lines
        main, _publication_section = remove_section(main, r"^#{1,6}\s+Publication\b")
        main, notes_section = remove_section(main, r"^#{1,6}\s+Notes\b")

    source_poem_count = len(re.findall(
        r"""<div\b(?=[^>]*\bclass=["']poem["'])(?=[^>]*\bmarkdown=["']1["'])[^>]*>""",
        "\n".join(main),
        flags=re.I,
    ))
    body = tidy_markdown("\n".join(main))
    # Some source essays cite the same note more than once. Each backlink
    # target must still have a unique XHTML ID; retain the first ref-N ID and
    # suffix subsequent occurrences while keeping every href pointed at note-N.
    reference_ids = {}
    def make_reference_id(match):
        prefix, identifier, suffix = match.groups()
        reference_ids[identifier] = reference_ids.get(identifier, 0) + 1
        if reference_ids[identifier] == 1:
            return match.group(0)
        return prefix + identifier + "-" + str(reference_ids[identifier]) + suffix
    body = re.sub(
        r'(<sup\b[^>]*\bid=["\'])(ref-[^"\']+)(["\'])',
        make_reference_id,
        body,
        flags=re.I,
    )
    output_poem_count = body.count("::: {.poem}")
    if output_poem_count != source_poem_count:
        raise SystemExit(
            f"Poem preservation check failed for {path.name}: "
            f"source {source_poem_count}, manuscript {output_poem_count}."
        )
    notes = tidy_markdown("\n".join(notes_section))
    if notes:
        body += "\n\n" + notes
    return body

items = parse_manifest(MANIFEST)
if len(items) != 9:
    raise SystemExit(f"Expected exactly 9 essays in manifest; found {len(items)}.")
if not FRONT_MATTER.is_file():
    raise SystemExit(f"Missing front-matter source: {FRONT_MATTER}")

front_matter = FRONT_MATTER.read_text(encoding="utf-8").strip()
# Promote front-matter page headings to H1 so Pandoc creates independent
# XHTML spine documents for the title, publication information, portrait,
# epigraph, Foreword, editorial matter and Contents. Essays already use H1.
front_matter = re.sub(r"(?m)^##(?!#)\s+", "# ", front_matter)
if not FOREWORD_SOURCE.is_file():
    raise SystemExit(f"Missing foreword source: {FOREWORD_SOURCE}")
foreword_text = FOREWORD_SOURCE.read_text(encoding="utf-8").strip()
# Remove the print-only Typst spacing token from the shared foreword for EPUB.
foreword_text = foreword_text.replace("`#h(0.25em)`{=typst}", " ")
foreword_marker = "<!-- FOREWORD_SOURCE_INSERTION_POINT -->"
if foreword_marker not in front_matter:
    raise SystemExit("Foreword insertion marker is missing from front-matter.md.")
# Convert the Foreword's two Markdown notes into explicit EPUB endnotes.
# This avoids Pandoc relocating or dropping notes across the front-matter split.
definition_pattern = re.compile(
    r"(?ms)^\[\^(\d+)\]:[ \t]*(.*?)(?=^\[\^\d+\]:|\Z)"
)
foreword_definitions = {
    match.group(1): match.group(2).strip()
    for match in definition_pattern.finditer(foreword_text)
}
foreword_refs = re.findall(r"\[\^(\d+)\](?!:)", foreword_text)
if len(foreword_refs) != 2 or len(foreword_definitions) != 2:
    raise SystemExit(
        f"Foreword reference check failed: {len(foreword_refs)} markers, "
        f"{len(foreword_definitions)} reference entries."
    )
if set(foreword_refs) != set(foreword_definitions):
    raise SystemExit("Foreword footnote references and definitions do not match.")

foreword_text = definition_pattern.sub("", foreword_text).rstrip()
foreword_lines = foreword_text.splitlines()
signature_indices = [i for i, line in enumerate(foreword_lines) if line.strip()]
expected_signature = [
    "**Dr. Y. T. Vinayaraj**",
    "Director",
    "Christian Institute for the Study of Religion and Society",
    "9 November 2026",
]
if [foreword_lines[i].strip() for i in signature_indices[-4:]] != expected_signature:
    raise SystemExit("Foreword signature formatting check failed: source signature differs from expected text.")
signature_html = (
    '<div class="signature" style="display:block; text-align:right; margin-top:0.55em;">'
    '<p class="signature-name" style="display:block; text-align:right; text-indent:0; margin:0.08em 0; line-height:1.12;"><strong>Dr. Y. T. Vinayaraj</strong></p>'
    '<p class="signature-role" style="display:block; text-align:right; text-indent:0; margin:0.08em 0; line-height:1.12;">Director</p>'
    '<p class="signature-institution" style="display:block; text-align:right; text-indent:0; margin:0.08em 0; line-height:1.12;">Christian Institute for the Study of Religion and Society</p>'
    '<p class="signature-date" style="display:block; text-align:right; text-indent:0; margin:0.08em 0; line-height:1.12;">9 November 2026</p>'
    '</div>'
)
foreword_text = "\n".join(foreword_lines[:signature_indices[-4]] + [signature_html])
foreword_text = re.sub(
    r"\[\^(\d+)\](?!:)",
    lambda match: (
        f'<sup id="ref-{match.group(1)}"><a class="footnote-ref" '
        f'href="#note-{match.group(1)}">{match.group(1)}</a></sup>'
    ),
    foreword_text,
)
def foreword_note_html(note_id, note_text):
    note_text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", note_text)
    return (
        f'<li id="note-{note_id}" style="display:list-item; text-align:left; margin:0.25em 0; line-height:1.22;">{note_text} '
        f'<a href="#ref-{note_id}" aria-label="Back to note reference">↩</a></li>'
    )
foreword_notes_html = (
    '\n\n<section class="endnotes" style="display:block; text-align:left;">\n'
    '<h3 id="notes" style="text-align:left; text-indent:0;">Notes</h3>\n'
    '<ol style="display:block; text-align:left; margin:0.3em 0; padding-left:1.5em;">\n'
    + "\n".join(
        foreword_note_html(note_id, foreword_definitions[note_id])
        for note_id in sorted(foreword_definitions, key=int)
    )
    + '\n</ol>\n</section>'
)
# Endnotes are inserted later as a standalone XHTML block, not escaped as prose.
# Convert the Foreword independently to HTML before inserting it. This
# guarantees real paragraph elements in the EPUB instead of loose text nodes
# inside Pandoc section wrappers (which ReadEra was dropping).
pandoc_for_front_matter = shutil.which("pandoc")
if not pandoc_for_front_matter:
    raise SystemExit("Pandoc is required to prepare the Foreword XHTML.")
# Build robust XHTML paragraphs directly. The source contains ordinary Markdown
# prose plus a poem, inline footnote anchors and two HTML endnote/signature blocks.
# Converting each mixed block through Pandoc was flattening paragraph boundaries.
def foreword_inline_html(value):
    protected = {}
    def protect_sup(match):
        token = f"FOREWORD_SUP_{len(protected)}"
        protected[token] = match.group(0)
        return token
    value = re.sub(r"<sup\b[^>]*>.*?</sup>", protect_sup, value, flags=re.S | re.I)
    value = html.escape(" ".join(value.split()))
    value = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value)
    value = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", value)
    for token, markup in protected.items():
        value = value.replace(token, markup)
    return value

foreword_for_html = foreword_text
poem_open = "::: {.poem}"
poem_start = foreword_for_html.find(poem_open)
poem_close = foreword_for_html.find(":::", poem_start + len(poem_open)) if poem_start >= 0 else -1
if poem_start >= 0 and poem_close >= 0:
    poem_body = foreword_for_html[poem_start + len(poem_open):poem_close]
    poem_lines = [line.strip().rstrip("  ") for line in poem_body.splitlines() if line.strip()]
    poem_html = '<div class="poem">' + ''.join(
        '<span class="poem-line">' + foreword_inline_html(line) + '</span>'
        for line in poem_lines
    ) + '</div>'
    poem_end = poem_close + len(":::")
    foreword_for_html = foreword_for_html[:poem_start] + "FOREWORD_POEM_BLOCK" + foreword_for_html[poem_end:]
else:
    raise SystemExit("Foreword poem block is missing.")
foreword_for_html = foreword_for_html.replace(signature_html, "FOREWORD_SIGNATURE_BLOCK")
foreword_for_html += "\n\nFOREWORD_ENDNOTES_BLOCK"
foreword_blocks = {
    "FOREWORD_POEM_BLOCK": poem_html,
    "FOREWORD_SIGNATURE_BLOCK": signature_html,
    "FOREWORD_ENDNOTES_BLOCK": foreword_notes_html,
}
foreword_fragments = []
for block in re.split(r"\n[ \t]*\n", foreword_for_html):
    block = block.strip()
    if not block:
        continue
    if block in foreword_blocks:
        foreword_fragments.append(foreword_blocks[block])
    else:
        foreword_fragments.append("<p>" + foreword_inline_html(block) + "</p>")
foreword_html = '<div class="foreword-content">' + chr(10) + chr(10).join(foreword_fragments) + chr(10) + '</div>'
print(f"Foreword source audit: {len(foreword_fragments)} blocks, {foreword_html.count('<p>')} paragraph tags, {foreword_text.count(chr(10) + chr(10))} blank-line separators.")
front_matter = front_matter.replace(foreword_marker, foreword_html)

# Retain the author portrait and the Cittar Gnanakkovai epigraph recorded
# in the print source, but present them as responsive EPUB content.
try:
    request = urllib.request.Request(AUTHOR_PHOTO_URL, headers={"User-Agent": "EDRL-II-ebook-build"})
    with urllib.request.urlopen(request, timeout=30) as response:
        author_photo_bytes = response.read()
    if len(author_photo_bytes) < 10000 or not author_photo_bytes.startswith(bytes.fromhex("89504e470d0a1a0a")):
        raise SystemExit("Author photograph failed PNG validation.")
    AUTHOR_PHOTO_PATH.write_bytes(author_photo_bytes)
except Exception as exc:
    raise SystemExit(f"Could not retrieve the author's photograph: {exc}")

author_material = """# Portrait {#author-portrait-page .reader-page-break}

::: {.author-portrait}
![Portrait of A. M. Abraham Ayrookuzhiel](author-portrait.png)
:::

# Epigraph {#epigraph-page .reader-page-break}

::: {.poem .epigraph}
> So dance snake, dance!  
> We'll set fire to divisions of caste,  
> We'll debate philosophical questions in the market place;  
> We'll have dealings with despised households,  
> We'll go around in different paths.
>
> — *Cittar Gnanakkovai*  
> Pambatti Cittar, verse 123.
:::

"""
author_material_marker = "<!-- AUTHOR_MATERIAL_INSERTION_POINT -->"
if author_material_marker not in front_matter:
    raise SystemExit("Author portrait and epigraph insertion point is missing.")
front_matter = front_matter.replace(author_material_marker, author_material)

def insert_epub_section(filename, marker):
    source = EPUB / filename
    if not source.is_file():
        raise SystemExit(f"Missing EPUB front-matter source: {source}")
    if marker not in front_matter:
        raise SystemExit(f"Missing insertion marker in front-matter.md: {marker}")
    return source.read_text(encoding="utf-8").strip()

front_matter = front_matter.replace(
    "<!-- EDITORS_NOTE_SOURCE_INSERTION_POINT -->",
    insert_epub_section("content/editor-note.md", "<!-- EDITORS_NOTE_SOURCE_INSERTION_POINT -->")
)
front_matter = front_matter.replace(
    "<!-- ACKNOWLEDGEMENT_SOURCE_INSERTION_POINT -->",
    insert_epub_section("content/acknowledgement.md", "<!-- ACKNOWLEDGEMENT_SOURCE_INSERTION_POINT -->")
)
front_matter = front_matter.replace(
    "<!-- AUTHOR_BIOGRAPHY_SOURCE_INSERTION_POINT -->",
    insert_epub_section("content/about-the-author.md", "<!-- AUTHOR_BIOGRAPHY_SOURCE_INSERTION_POINT -->")
)
if re.search(r"<!-- [A-Z_]+_SOURCE_INSERTION_POINT -->", front_matter):
    raise SystemExit("An EPUB front-matter insertion marker was not replaced.")
parts = [front_matter, ""]
checks = []
for item in items:
    source = ROOT / item["source"]  # Book-local snapshot, independent of live article pages.
    if not source.is_file():
        raise SystemExit(f"Missing source file: {item['source']}")
    body = clean_source(source)
    if len(body) < 500:
        raise SystemExit(f"Extraction looks incomplete for {item['title']} ({len(body)} characters).")
    source_text = source.read_text(encoding="utf-8")
    ref_count = len(re.findall(r'<sup\s+id=["\']ref-', source_text, re.I))
    note_count = len(re.findall(r'<li\s+id=["\']note-', source_text, re.I))
    out_ref_count = len(re.findall(r'<sup\s+id=["\']ref-', body, re.I))
    out_note_count = len(re.findall(r'id=["\']note-', body, re.I))
    if ref_count and out_ref_count < ref_count:
        raise SystemExit(f"Footnote references missing from {item['title']}: source {ref_count}, manuscript {out_ref_count}.")
    if note_count and out_note_count < note_count:
        raise SystemExit(f"Footnote notes missing from {item['title']}: source {note_count}, manuscript {out_note_count}.")
    parts.extend(["# " + item["title"] + " {#essay-" + str(item["order"]) + " .chapter-title}", "", f"*Original publication: {item['publication_note']}*", "", body, "", "[Back to Contents](#contents){.back-to-contents}", ""])
    checks.append((item["title"], len(body), ref_count, note_count, out_ref_count, out_note_count))

manuscript = "\n".join(parts).rstrip() + "\n"
# Match the print build: use straight quotation marks and apostrophes throughout.
manuscript = manuscript.translate(str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"'}))
manuscript_path = OUT / "manuscript.md"
manuscript_path.write_text(manuscript, encoding="utf-8")
print(f"Manuscript created: {manuscript_path} ({len(manuscript):,} characters; {len(items)} essays).")
print("Extraction and note-integrity checks:")
for title, chars, src_refs, src_notes, out_refs, out_notes in checks:
    print(f"  OK | {title} | {chars:,} characters | note refs {out_refs}/{src_refs} | note bodies {out_notes}/{src_notes}")

pandoc = shutil.which("pandoc")
if not pandoc:
    raise SystemExit("Pandoc is required. Manuscript was written, but no EPUB/PDF was generated.")

meta = EPUB / "metadata.yml"
css = EPUB / "epub.css"
epub = OUT / "edrl-ii-preview.epub"

# Fetch the cover from the dedicated media repository so the main repository does not
# need a second committed copy of the image.
try:
    request = urllib.request.Request(COVER_URL, headers={"User-Agent": "EDRL-II-ebook-build"})
    with urllib.request.urlopen(request, timeout=30) as response:
        cover_bytes = response.read()
    if len(cover_bytes) < 10000 or not cover_bytes.startswith(b"\xff\xd8\xff"):
        raise SystemExit("Cover download failed validation; expected a JPEG image.")
    COVER_PATH.write_bytes(cover_bytes)
except Exception as exc:
    raise SystemExit(f"Could not retrieve the EDRL II cover from the media repository: {exc}")


def rebuild_epub_navigation(epub_path):
    """Build complete EPUB navigation and the visible Contents list from XHTML headings."""
    xhtml_ns = "http://www.w3.org/1999/xhtml"
    epub_ns = "http://www.idpf.org/2007/ops"
    container_ns = "urn:oasis:names:tc:opendocument:xmlns:container"
    opf_ns = "http://www.idpf.org/2007/opf"
    ET.register_namespace("", xhtml_ns)
    ET.register_namespace("epub", epub_ns)

    def qname(namespace, name):
        return f"{{{namespace}}}{name}"

    def local_name(tag):
        return tag.rsplit("}", 1)[-1]

    def navigation_heading_text(element):
        """Return heading text without linked superscript footnote numbers."""
        if local_name(element.tag) == "sup" and any(
            local_name(child.tag) == "a"
            and "footnote-ref" in child.attrib.get("class", "").split()
            for child in element.iter()
        ):
            return ""
        pieces = [element.text or ""]
        for child in element:
            pieces.append(navigation_heading_text(child))
            pieces.append(child.tail or "")
        return "".join(pieces)

    with zipfile.ZipFile(epub_path, "r") as source_zip:
        names = set(source_zip.namelist())
        container = ET.fromstring(source_zip.read("META-INF/container.xml"))
        rootfile = container.find(f".//{{{container_ns}}}rootfile")
        if rootfile is None:
            raise SystemExit("EPUB navigation check failed: package document is missing.")
        opf_path = rootfile.attrib["full-path"]
        opf_dir = posixpath.dirname(opf_path)
        opf = ET.fromstring(source_zip.read(opf_path))

        manifest = {}
        nav_path = None
        for item in opf.findall(f".//{{{opf_ns}}}manifest/{{{opf_ns}}}item"):
            item_id = item.attrib.get("id")
            href = item.attrib.get("href")
            if item_id and href:
                resolved = posixpath.normpath(posixpath.join(opf_dir, unquote(href.split("#", 1)[0])))
                manifest[item_id] = resolved
                if "nav" in item.attrib.get("properties", "").split():
                    nav_path = resolved

        if not nav_path or nav_path not in names:
            raise SystemExit("EPUB navigation check failed: EPUB 3 navigation document is missing.")

        spine_paths = []
        for itemref in opf.findall(f".//{{{opf_ns}}}spine/{{{opf_ns}}}itemref"):
            item_path = manifest.get(itemref.attrib.get("idref"))
            if item_path in names and item_path.endswith((".xhtml", ".html")) and item_path not in spine_paths:
                spine_paths.append(item_path)

        documents = {}
        id_locations = {}
        headings = []
        for path in spine_paths:
            raw_xhtml = source_zip.read(path)
            try:
                root = ET.fromstring(raw_xhtml)
            except ET.ParseError as exc:
                bad_lines = raw_xhtml.decode("utf-8", errors="replace").splitlines()
                bad_line, bad_column = exc.position
                error_line = bad_lines[bad_line - 1] if 0 < bad_line <= len(bad_lines) else ""
                excerpt = error_line[max(0, bad_column - 300):bad_column + 300]
                raise SystemExit(
                    f"Malformed EPUB XHTML in {path} at line {bad_line}, column {bad_column}: "
                    f"{exc}. Source: {excerpt[:240]}"
                )
            # Repair semantic EPUB structures before navigation is collected.
            parent_map = {child: parent for parent in root.iter() for child in parent}
            for footnotes in (element for element in list(root.iter())
                              if local_name(element.tag) == "section"
                              and ("footnotes" in element.attrib.get("class", "").split()
                                   or "endnotes" in element.attrib.get("class", "").split())):
                footnotes.set("class", "endnotes")
                footnotes.attrib.pop("role", None)
                for note_item in footnotes.iter():
                    if local_name(note_item.tag) == "li":
                        note_item.attrib.pop("role", None)
                # Pandoc can leave an empty footnotes section when an essay has
                # a Notes heading but no note bodies. Do not publish or navigate
                # to an orphan Notes heading in that case.
                has_note_items = any(
                    local_name(node.tag) == "li"
                    for node in footnotes.iter()
                )
                if not has_note_items:
                    parent = parent_map.get(footnotes)
                    if parent is not None:
                        parent.remove(footnotes)
                    continue
                if not any(local_name(child.tag) in ("h1", "h2", "h3") for child in footnotes):
                    heading_level = "h2"
                    ancestor = parent_map.get(footnotes)
                    while ancestor is not None:
                        if ancestor.attrib.get("id") == "foreword":
                            heading_level = "h3"
                            break
                        ancestor = parent_map.get(ancestor)
                    notes_heading = ET.Element(qname(xhtml_ns, heading_level), {"id": "notes"})
                    notes_heading.text = "Notes"
                    footnotes.insert(0, notes_heading)
            # Add EPUB footnote semantics to the essay's source-authored links.
            for link in root.iter():
                if local_name(link.tag) != "a":
                    continue
                href = link.attrib.get("href", "")
                # Keep ordinary in-book links to endnotes. Do not mark them as
                # EPUB pop-up footnotes: some readers render those a second time
                # at the bottom of the page while also showing the Notes section.
                if href.startswith("#note-") or href.startswith("#ref-"):
                    link.attrib.pop(qname(epub_ns, "type"), None)
                    link.attrib.pop("role", None)
                    link.attrib.pop("class", None)
                    parent = parent_map.get(link)
                    if parent is not None and local_name(parent.tag) == "sup":
                        parent.attrib.pop(qname(epub_ns, "type"), None)
                        parent.attrib.pop("role", None)
            # Pandoc emits linked footnote markers without a <sup> wrapper.
            for link in list(root.iter()):
                if local_name(link.tag) != "a" or "footnote-ref" not in link.attrib.get("class", "").split():
                    continue
                parent = parent_map.get(link)
                if parent is None or local_name(parent.tag) == "sup":
                    continue
                superscript = ET.Element(qname(xhtml_ns, "sup"))
                superscript.append(link)
                link_tail = link.tail
                link.tail = None
                superscript.tail = link_tail
                index = list(parent).index(link)
                parent.remove(link)
                parent.insert(index, superscript)
            # Align the Foreword sign-off only. Other front-matter paragraphs
            # may mention Dr. Vinayaraj (for example, in the Acknowledgement)
            # and must not be mistaken for the Foreword signature.
            parent_map = {child: parent for parent in root.iter() for child in parent}
            foreword_section = next(
                (node for node in root.iter()
                 if local_name(node.tag) == "section"
                 and node.attrib.get("id") == "foreword"),
                None,
            )
            for paragraph in root.iter():
                if local_name(paragraph.tag) != "p":
                    continue
                paragraph_text = " ".join("".join(paragraph.itertext()).split())
                normalised_signature = re.sub(r"\s+", "", paragraph_text).casefold()
                current = paragraph
                inside_foreword = False
                while current in parent_map:
                    current = parent_map[current]
                    if current is foreword_section:
                        inside_foreword = True
                        break
                if inside_foreword and "y.t.vinayaraj" in normalised_signature:
                    paragraph.set("class", (paragraph.attrib.get("class", "") + " signature").strip())
                if "Cittar Gnanakkovai" in paragraph_text or "Pambatti Cittar, verse 123" in paragraph_text:
                    paragraph.set("class", (paragraph.attrib.get("class", "") + " epigraph-attribution").strip())
            # Pandoc inserts a metadata title block before the authored
            # half-title. Keep the title in OPF metadata, but remove that
            # extra in-body heading so the front matter has only its three
            # intentional entries: cover, half-title and full title.
            parent_map = {child: parent for parent in root.iter() for child in parent}
            for heading in list(root.iter()):
                if local_name(heading.tag) != "h1":
                    continue
                heading_text = " ".join("".join(heading.itertext()).split())
                if heading_text != "Essays on Dalits, Religion and Liberation II":
                    continue
                section = parent_map.get(heading)
                if section is None or "unnumbered" not in section.attrib.get("class", "").split():
                    continue
                # Remove only Pandoc's redundant title heading. The
                # surrounding section also contains all authored front matter.
                section.remove(heading)
                section.attrib.pop("id", None)
                section.attrib.pop("class", None)
                break

            documents[path] = root
            if posixpath.basename(path) == "cover.xhtml":
                # Use the body itself as a silent navigation destination.
                # No visible heading or label is inserted into the cover page.
                cover_body = next((element for element in root.iter() if local_name(element.tag) == "body"), None)
                if cover_body is None:
                    raise SystemExit("EPUB cover check failed: cover.xhtml has no body element.")
                cover_body.set("id", "cover-heading")
            parent_map = {child: parent for parent in root.iter() for child in parent}
            for element in root.iter():
                element_id = element.attrib.get("id")
                if element_id:
                    id_locations.setdefault(element_id, []).append(path)
                tag = local_name(element.tag)
                if tag in ("h1", "h2", "h3") or (tag == "body" and element_id == "cover-heading"):
                    # Pandoc places heading identifiers on the surrounding
                    # section element, not always on the heading element.
                    heading_id = element_id
                    if not heading_id:
                        parent = parent_map.get(element)
                        heading_id = parent.attrib.get("id") if parent is not None else None
                    title = "Front Cover" if tag == "body" and heading_id == "cover-heading" else " ".join(navigation_heading_text(element).split())
                    if title and title.casefold() != "contents" and heading_id:
                        # Keep the actual title-page text unchanged, but give
                        # each front-matter page its proper, distinct TOC label.
                        toc_title = {
                            "half-title": "Half Title Page",
                            "title-page": "Full Title Page",
                            "cover-heading": "Front Cover",
                        }.get(heading_id, title)
                        front_matter_ids = {"cover-heading", "half-title", "title-page", "publication-information", "foreword", "editors-note", "about-the-author"}
                        nav_level = 1 if heading_id in front_matter_ids else (1 if tag == "body" else int(tag[1]))
                        headings.append((nav_level, toc_title, path, heading_id))

        if not headings:
            raise SystemExit("EPUB navigation check failed: no identified book headings were found.")

        # Resolve fragment-only links across split XHTML files. This makes
        # the visible Contents entries and chapter return links portable.
        for path, root in documents.items():
            for element in root.iter():
                if local_name(element.tag) != "a":
                    continue
                href = element.attrib.get("href", "")
                if not href.startswith("#") or len(href) == 1:
                    continue
                fragment = unquote(href[1:])
                candidates = id_locations.get(fragment, [])
                if path in candidates:
                    continue
                unique_targets = list(dict.fromkeys(candidates))
                if len(unique_targets) == 1:
                    target_path = unique_targets[0]
                    relative = posixpath.relpath(target_path, posixpath.dirname(path) or ".")
                    element.set("href", relative + "#" + fragment)

        def make_contents_list(from_path):
            ordered_list = ET.Element(qname(xhtml_ns, "ol"))
            stack = [(0, ordered_list)]
            for level, title, target_path, target_id in headings:
                while stack[-1][0] >= level:
                    stack.pop()
                effective_level = min(level, stack[-1][0] + 1)
                if effective_level != level:
                    level = effective_level
                li = ET.SubElement(stack[-1][1], qname(xhtml_ns, "li"))
                relative = posixpath.relpath(target_path, posixpath.dirname(from_path) or ".")
                anchor = ET.SubElement(li, qname(xhtml_ns, "a"), {"href": relative + "#" + target_id})
                anchor.text = title
                nested = ET.SubElement(li, qname(xhtml_ns, "ol"))
                stack.append((level, nested))

            parent_map = {child: parent for parent in ordered_list.iter() for child in parent}
            for empty_list in list(ordered_list.iter(qname(xhtml_ns, "ol"))):
                if len(empty_list) == 0:
                    parent = parent_map.get(empty_list)
                    if parent is not None:
                        parent.remove(empty_list)
            return ordered_list

        # Rebuild the EPUB 3 reader navigation (the left-panel TOC).
        nav_root = ET.fromstring(source_zip.read(nav_path))
        toc_nav = next(
            (element for element in nav_root.iter()
             if local_name(element.tag) == "nav"
             and (element.attrib.get(qname(epub_ns, "type"), "") == "toc"
                  or element.attrib.get("role") == "doc-toc")),
            None,
        )
        if toc_nav is None:
            raise SystemExit("EPUB navigation check failed: no table-of-contents nav element exists.")
        old_ol = next((element for element in toc_nav if local_name(element.tag) == "ol"), None)
        new_nav_list = make_contents_list(nav_path)
        if old_ol is not None:
            index = list(toc_nav).index(old_ol)
            toc_nav.remove(old_ol)
            toc_nav.insert(index, new_nav_list)
        else:
            toc_nav.append(new_nav_list)

        # Add a start-of-content landmark for assistive technology and
        # reading systems, pointing to the first essay rather than front matter.
        first_essay = next((entry for entry in headings if entry[3] == "essay-1"), None)
        if first_essay:
            landmarks = next(
                (element for element in nav_root.iter()
                 if local_name(element.tag) == "nav"
                 and element.attrib.get(qname(epub_ns, "type"), "") == "landmarks"),
                None,
            )
            if landmarks is None:
                body = next((element for element in nav_root.iter() if local_name(element.tag) == "body"), nav_root)
                landmarks = ET.SubElement(body, qname(xhtml_ns, "nav"), {
                    qname(epub_ns, "type"): "landmarks",
                    "hidden": "hidden",
                })
            landmark_list = next((element for element in landmarks if local_name(element.tag) == "ol"), None)
            if landmark_list is None:
                landmark_list = ET.SubElement(landmarks, qname(xhtml_ns, "ol"))
            else:
                landmark_list.clear()
            li = ET.SubElement(landmark_list, qname(xhtml_ns, "li"))
            relative = posixpath.relpath(first_essay[2], posixpath.dirname(nav_path) or ".")
            ET.SubElement(li, qname(xhtml_ns, "a"), {
                qname(epub_ns, "type"): "bodymatter",
                "href": relative + "#" + first_essay[3],
            }).text = "Start of content"

        # Rebuild the visible Contents page, including H1, H2 and H3 entries.
        contents_path = None
        for path, root in documents.items():
            contents_node = next(
                (element for element in root.iter() if element.attrib.get("id") == "contents"),
                None,
            )
            if contents_node is None:
                continue
            parent_map = {child: parent for parent in root.iter() for child in parent}
            if local_name(contents_node.tag) in ("h1", "h2", "h3"):
                contents_heading = contents_node
                section = parent_map.get(contents_heading)
            else:
                section = contents_node
                contents_heading = next(
                    (element for element in section.iter()
                     if local_name(element.tag) in ("h1", "h2", "h3")),
                    None,
                )
            if section is None:
                continue
            contents_path = path
            old_list = next((element for element in section if local_name(element.tag) == "ol"), None)
            new_visible_list = make_contents_list(path)
            section.set("role", "doc-toc")
            if old_list is not None:
                index = list(section).index(old_list)
                section.remove(old_list)
                section.insert(index, new_visible_list)
            elif contents_heading is not None:
                index = list(section).index(contents_heading) + 1
                section.insert(index, new_visible_list)
            else:
                section.append(new_visible_list)
            break

        if not contents_path:
            raise SystemExit("EPUB navigation check failed: visible Contents section was not found.")

        # Declare a reflowable, non-spread publication to avoid print-style
        # recto/verso blank pages in reading systems that honour rendition metadata.
        prefix_value = opf.attrib.get("prefix", "").strip()
        rendition_prefix = "rendition: http://www.idpf.org/vocab/rendition/#"
        if "rendition:" not in prefix_value:
            opf.set("prefix", (prefix_value + " " + rendition_prefix).strip())
        metadata_node = opf.find(f"{{{opf_ns}}}metadata")
        if metadata_node is not None:
            for prop, value in (("rendition:layout", "reflowable"), ("rendition:spread", "none")):
                for existing in list(metadata_node):
                    if existing.attrib.get("property") == prop:
                        metadata_node.remove(existing)
                ET.SubElement(metadata_node, qname(opf_ns, "meta"), {"property": prop}).text = value

        updated = {
            nav_path: ET.tostring(nav_root, encoding="utf-8", xml_declaration=True),
            opf_path: ET.tostring(opf, encoding="utf-8", xml_declaration=True),
        }

        # Rebuild the legacy NCX from the verified EPUB 3 navigation tree.
        # This prevents stale Pandoc note links from pointing into another essay.
        ncx_item = next((item for item in opf.findall(f".//{{{opf_ns}}}manifest/{{{opf_ns}}}item")
                         if item.attrib.get("media-type") == "application/x-dtbncx+xml"), None)
        if ncx_item:
            ncx_path = posixpath.normpath(posixpath.join(opf_dir, unquote(ncx_item.attrib["href"])))
            ncx_ns = "http://www.daisy.org/z3986/2005/ncx/"
            ncx_root = ET.fromstring(source_zip.read(ncx_path))
            old_nav_map = next((element for element in ncx_root if local_name(element.tag) == "navMap"), None)
            new_nav_map = ET.Element(qname(ncx_ns, "navMap"))
            play_order = 0
            def add_ncx_items(source_ol, target_parent):
                nonlocal play_order
                for li in (child for child in source_ol if local_name(child.tag) == "li"):
                    anchor = next((child for child in li if local_name(child.tag) == "a"), None)
                    if anchor is None:
                        continue
                    play_order += 1
                    nav_point = ET.SubElement(target_parent, qname(ncx_ns, "navPoint"), {
                        "id": f"navPoint-{play_order}", "playOrder": str(play_order)
                    })
                    nav_label = ET.SubElement(nav_point, qname(ncx_ns, "navLabel"))
                    ET.SubElement(nav_label, qname(ncx_ns, "text")).text = " ".join("".join(anchor.itertext()).split())
                    ET.SubElement(nav_point, qname(ncx_ns, "content"), {"src": anchor.attrib["href"]})
                    nested = next((child for child in li if local_name(child.tag) == "ol"), None)
                    if nested is not None:
                        add_ncx_items(nested, nav_point)
            add_ncx_items(new_nav_list, new_nav_map)
            if old_nav_map is not None:
                index = list(ncx_root).index(old_nav_map)
                ncx_root.remove(old_nav_map)
                ncx_root.insert(index, new_nav_map)
            else:
                ncx_root.append(new_nav_map)
            updated[ncx_path] = ET.tostring(ncx_root, encoding="utf-8", xml_declaration=True)

        for path, root in documents.items():
            updated[path] = ET.tostring(root, encoding="utf-8", xml_declaration=True)

        temp_path = epub_path.with_suffix(".tmp")
        with zipfile.ZipFile(temp_path, "w") as target_zip:
            for info in source_zip.infolist():
                data = updated.get(info.filename)
                if data is None:
                    data = source_zip.read(info.filename)
                target_zip.writestr(info, data)

    shutil.move(str(temp_path), str(epub_path))

    # Rebuild NCX directly from the final EPUB 3 navigation file. This keeps
    # legacy-reader destinations identical to nav.xhtml, including each
    # essay's own Notes section.
    with zipfile.ZipFile(epub_path, "r") as source_zip:
        container = ET.fromstring(source_zip.read("META-INF/container.xml"))
        rootfile = container.find(f".//{{{container_ns}}}rootfile")
        package_path = rootfile.attrib["full-path"]
        package_dir = posixpath.dirname(package_path)
        package = ET.fromstring(source_zip.read(package_path))
        nav_item = next(item for item in package.findall(f".//{{{opf_ns}}}manifest/{{{opf_ns}}}item")
                        if "nav" in item.attrib.get("properties", "").split())
        ncx_item = next((item for item in package.findall(f".//{{{opf_ns}}}manifest/{{{opf_ns}}}item")
                         if item.attrib.get("media-type") == "application/x-dtbncx+xml"), None)
        if ncx_item:
            final_nav_path = posixpath.normpath(posixpath.join(package_dir, unquote(nav_item.attrib["href"])))
            final_ncx_path = posixpath.normpath(posixpath.join(package_dir, unquote(ncx_item.attrib["href"])))
            final_nav = ET.fromstring(source_zip.read(final_nav_path))
            final_toc = next(element for element in final_nav.iter()
                             if local_name(element.tag) == "nav"
                             and element.attrib.get(qname(epub_ns, "type"), "") == "toc")
            final_ol = next(element for element in final_toc if local_name(element.tag) == "ol")
            ncx_namespace = "http://www.daisy.org/z3986/2005/ncx/"
            final_ncx = ET.fromstring(source_zip.read(final_ncx_path))
            old_map = next((element for element in final_ncx if local_name(element.tag) == "navMap"), None)
            new_map = ET.Element(qname(ncx_namespace, "navMap"))
            play_order = 0
            def copy_nav_points(source_ol, target_parent):
                nonlocal play_order
                for li in (child for child in source_ol if local_name(child.tag) == "li"):
                    link = next((child for child in li if local_name(child.tag) == "a"), None)
                    if link is None:
                        continue
                    play_order += 1
                    point = ET.SubElement(target_parent, qname(ncx_namespace, "navPoint"), {
                        "id": f"navPoint-{play_order}", "playOrder": str(play_order)
                    })
                    label = ET.SubElement(ET.SubElement(point, qname(ncx_namespace, "navLabel")),
                                          qname(ncx_namespace, "text"))
                    label.text = " ".join("".join(link.itertext()).split())
                    ET.SubElement(point, qname(ncx_namespace, "content"), {"src": link.attrib["href"]})
                    nested = next((child for child in li if local_name(child.tag) == "ol"), None)
                    if nested is not None:
                        copy_nav_points(nested, point)
            copy_nav_points(final_ol, new_map)
            if old_map is not None:
                index = list(final_ncx).index(old_map)
                final_ncx.remove(old_map)
                final_ncx.insert(index, new_map)
            else:
                final_ncx.append(new_map)
            replacement = ET.tostring(final_ncx, encoding="utf-8", xml_declaration=True)
            ncx_temp = epub_path.with_suffix(".ncx.tmp")
            with zipfile.ZipFile(ncx_temp, "w") as target_zip:
                for info in source_zip.infolist():
                    target_zip.writestr(info, replacement if info.filename == final_ncx_path else source_zip.read(info.filename))
    if ncx_item:
        shutil.move(str(ncx_temp), str(epub_path))

    # Re-open the rewritten package and verify every TOC destination.
    with zipfile.ZipFile(epub_path, "r") as check_zip:
        check_container = ET.fromstring(check_zip.read("META-INF/container.xml"))
        check_rootfile = check_container.find(f".//{{{container_ns}}}rootfile")
        check_opf_path = check_rootfile.attrib["full-path"]
        check_opf = ET.fromstring(check_zip.read(check_opf_path))
        check_dir = posixpath.dirname(check_opf_path)
        check_manifest = {
            item.attrib["id"]: posixpath.normpath(posixpath.join(check_dir, unquote(item.attrib["href"])))
            for item in check_opf.findall(f".//{{{opf_ns}}}manifest/{{{opf_ns}}}item")
            if item.attrib.get("id") and item.attrib.get("href")
        }
        check_nav = next(
            (path for item_id, path in check_manifest.items()
             if "nav" in next((item.attrib.get("properties", "").split()
                              for item in check_opf.findall(f".//{{{opf_ns}}}manifest/{{{opf_ns}}}item")
                              if item.attrib.get("id") == item_id), [])),
            None,
        )
        nav_root = ET.fromstring(check_zip.read(check_nav))
        toc_nav = next(element for element in nav_root.iter()
                       if local_name(element.tag) == "nav"
                       and element.attrib.get(qname(epub_ns, "type"), "") == "toc")
        toc_links = [element for element in toc_nav.iter() if local_name(element.tag) == "a"]
        for link in toc_links:
            href = link.attrib.get("href", "")
            file_part, _, fragment = href.partition("#")
            target_file = posixpath.normpath(posixpath.join(posixpath.dirname(check_nav), unquote(file_part))) if file_part else check_nav
            if target_file not in check_zip.namelist():
                raise SystemExit(f"EPUB navigation link points to missing file: {href}")
            if fragment:
                target_root = ET.fromstring(check_zip.read(target_file))
                if not any(element.attrib.get("id") == unquote(fragment) for element in target_root.iter()):
                    raise SystemExit(f"EPUB navigation link points to missing anchor: {href}")
        print(f"EPUB navigation rebuilt and checked: {len(toc_links)} entries (H1-H3).")


subprocess.run([
    pandoc, str(manuscript_path), "--from=markdown+fenced_divs+raw_html+footnotes-smart",
    "--to=epub3", "--output", str(epub), "--metadata-file", str(meta), "--epub-title-page=false",
    "--resource-path=" + str(OUT), "--split-level=1", "--css=" + str(css), "--epub-cover-image=" + str(COVER_PATH),
], check=True)

rebuild_epub_navigation(epub)

def rebuild_legacy_ncx_from_nav(epub_path):
    xhtml_ns = "http://www.w3.org/1999/xhtml"
    epub_ns = "http://www.idpf.org/2007/ops"
    ncx_ns = "http://www.daisy.org/z3986/2005/ncx/"
    opf_ns = "http://www.idpf.org/2007/opf"
    container_ns = "urn:oasis:names:tc:opendocument:xmlns:container"
    def qname(namespace, name):
        return f"{{{namespace}}}{name}"
    with zipfile.ZipFile(epub_path, "r") as source_zip:
        container = ET.fromstring(source_zip.read("META-INF/container.xml"))
        rootfile = container.find(f".//{{{container_ns}}}rootfile")
        opf_path = rootfile.attrib["full-path"]
        opf_dir = posixpath.dirname(opf_path)
        opf = ET.fromstring(source_zip.read(opf_path))
        items = opf.findall(f".//{{{opf_ns}}}manifest/{{{opf_ns}}}item")
        nav_item = next(item for item in items if "nav" in item.attrib.get("properties", "").split())
        ncx_item = next((item for item in items if item.attrib.get("media-type") == "application/x-dtbncx+xml"), None)
        if ncx_item is None:
            return
        nav_path = posixpath.normpath(posixpath.join(opf_dir, unquote(nav_item.attrib["href"])))
        ncx_path = posixpath.normpath(posixpath.join(opf_dir, unquote(ncx_item.attrib["href"])))
        nav_root = ET.fromstring(source_zip.read(nav_path))
        toc = next(element for element in nav_root.iter()
                   if element.tag == qname(xhtml_ns, "nav")
                   and element.attrib.get(qname(epub_ns, "type")) == "toc")
        toc_list = next(element for element in toc if element.tag == qname(xhtml_ns, "ol"))
        ncx_root = ET.fromstring(source_zip.read(ncx_path))
        old_map = next((element for element in ncx_root if element.tag == qname(ncx_ns, "navMap")), None)
        new_map = ET.Element(qname(ncx_ns, "navMap"))
        play_order = 0
        def add_points(source_list, parent):
            nonlocal play_order
            for li in (child for child in source_list if child.tag == qname(xhtml_ns, "li")):
                link = next((child for child in li if child.tag == qname(xhtml_ns, "a")), None)
                if link is None:
                    continue
                play_order += 1
                point = ET.SubElement(parent, qname(ncx_ns, "navPoint"), {
                    "id": f"navPoint-{play_order}", "playOrder": str(play_order)
                })
                label = ET.SubElement(ET.SubElement(point, qname(ncx_ns, "navLabel")),
                                      qname(ncx_ns, "text"))
                label.text = " ".join("".join(link.itertext()).split())
                ET.SubElement(point, qname(ncx_ns, "content"), {"src": link.attrib["href"]})
                nested = next((child for child in li if child.tag == qname(xhtml_ns, "ol")), None)
                if nested is not None:
                    add_points(nested, point)
        add_points(toc_list, new_map)
        if old_map is not None:
            index = list(ncx_root).index(old_map)
            ncx_root.remove(old_map)
            ncx_root.insert(index, new_map)
        else:
            ncx_root.append(new_map)
        replacement = ET.tostring(ncx_root, encoding="utf-8", xml_declaration=True)
        temp_path = epub_path.with_suffix(".ncx.tmp")
        with zipfile.ZipFile(temp_path, "w") as target_zip:
            for info in source_zip.infolist():
                target_zip.writestr(info, replacement if info.filename == ncx_path else source_zip.read(info.filename))
    shutil.move(str(temp_path), str(epub_path))

rebuild_legacy_ncx_from_nav(epub)

# Correct legacy NCX Notes destinations using each essay's own chapter file.
def repair_legacy_ncx(epub_path):
    ncx_namespace = "http://www.daisy.org/z3986/2005/ncx/"
    opf_namespace = "http://www.idpf.org/2007/opf"
    with zipfile.ZipFile(epub_path, "r") as source_zip:
        container = ET.fromstring(source_zip.read("META-INF/container.xml"))
        container_namespace = "urn:oasis:names:tc:opendocument:xmlns:container"
        rootfile = container.find(f".//{{{container_namespace}}}rootfile")
        opf_path = rootfile.attrib["full-path"]
        opf_dir = posixpath.dirname(opf_path)
        opf = ET.fromstring(source_zip.read(opf_path))
        ncx_item = next((item for item in opf.findall(f".//{{{opf_namespace}}}manifest/{{{opf_namespace}}}item")
                         if item.attrib.get("media-type") == "application/x-dtbncx+xml"), None)
        if not ncx_item:
            return
        ncx_path = posixpath.normpath(posixpath.join(opf_dir, unquote(ncx_item.attrib["href"])))
        ncx_root = ET.fromstring(source_zip.read(ncx_path))
        parent_map = {child: parent for parent in ncx_root.iter() for child in parent}
        updated = False
        for nav_point in ncx_root.iter(f"{{{ncx_namespace}}}navPoint"):
            label = nav_point.find(f"{{{ncx_namespace}}}navLabel/{{{ncx_namespace}}}text")
            if label is None or (label.text or "").strip().casefold() != "notes":
                continue
            parent = parent_map.get(nav_point)
            while parent is not None and parent.tag != f"{{{ncx_namespace}}}navPoint":
                parent = parent_map.get(parent)
            if parent is None:
                continue
            parent_content = parent.find(f"{{{ncx_namespace}}}content")
            if parent_content is None:
                continue
            parent_file = parent_content.attrib.get("src", "").split("#", 1)[0]
            chapter_path = posixpath.normpath(posixpath.join(posixpath.dirname(ncx_path), unquote(parent_file)))
            if chapter_path not in source_zip.namelist():
                continue
            chapter = ET.fromstring(source_zip.read(chapter_path))
            note_ids = [element.attrib["id"] for element in chapter.iter()
                        if element.attrib.get("id", "").startswith("notes")]
            if not note_ids:
                continue
            note_id = "notes" if "notes" in note_ids else note_ids[0]
            note_content = nav_point.find(f"{{{ncx_namespace}}}content")
            if note_content is not None:
                note_content.set("src", parent_file + "#" + note_id)
                updated = True
        if updated:
            replacement = ET.tostring(ncx_root, encoding="utf-8", xml_declaration=True)
            temp_path = epub_path.with_suffix(".ncx.tmp")
            with zipfile.ZipFile(temp_path, "w") as target_zip:
                for info in source_zip.infolist():
                    target_zip.writestr(info, replacement if info.filename == ncx_path else source_zip.read(info.filename))
    if updated:
        shutil.move(str(temp_path), str(epub_path))

repair_legacy_ncx(epub)

# Verify that both Foreword footnotes survived Pandoc conversion and EPUB
# post-processing before allowing the preview artifact to be published.
with zipfile.ZipFile(epub) as foreword_check:
    foreword_documents = [
        name for name in foreword_check.namelist()
        if name.endswith((".xhtml", ".html"))
    ]
    foreword_note_count = 0
    def _ancestors(root_node, target):
        parents = {child: parent for parent in root_node.iter() for child in parent}
        current = target
        while current in parents:
            current = parents[current]
            yield current

    for name in foreword_documents:
        root = ET.fromstring(foreword_check.read(name))
        foreword_section = next(
            (node for node in root.iter() if node.attrib.get("id") == "foreword"),
            None,
        )
        if foreword_section is None:
            continue
        # Pandoc may place the chapter's endnote section as a sibling of
        # the identified heading section, rather than inside it. Search the
        # complete XHTML document containing the Foreword, not just that section.
        foreword_note_count = sum(
            1 for node in root.iter()
            if node.tag.rsplit("}", 1)[-1] == "li"
            and any(
                ancestor.tag.rsplit("}", 1)[-1] == "section"
                and ("footnotes" in ancestor.attrib.get("class", "").split()
                     or "endnotes" in ancestor.attrib.get("class", "").split())
                for ancestor in _ancestors(root, node)
            )
        )
        break
    if foreword_note_count != 2:
        raise SystemExit(
            f"Foreword footnote check failed: expected 2 rendered notes, found {foreword_note_count}."
        )
    print("Foreword footnote check passed: 2 rendered notes.")

with zipfile.ZipFile(epub) as archive:
    bad_member = archive.testzip()
    if bad_member:
        raise SystemExit(f"EPUB ZIP integrity failure in {bad_member}")
    names = archive.namelist()
    if not names or names[0] != "mimetype":
        raise SystemExit("EPUB package check failed: mimetype must be the first archive member.")
    container = ET.fromstring(archive.read("META-INF/container.xml"))
    ns = {"c": "urn:oasis:names:tc:opendocument:xmlns:container"}
    rootfile = container.find("c:rootfiles/c:rootfile", ns)
    if rootfile is None:
        raise SystemExit("EPUB package check failed: package document not found.")
    opf = ET.fromstring(archive.read(rootfile.attrib["full-path"]))
    opf_ns = {"dc": "http://purl.org/dc/elements/1.1/"}
    epub_titles = [node.text for node in opf.findall(".//dc:title", opf_ns) if node.text]
    if not epub_titles or "Essays on Dalits, Religion and Liberation II" not in epub_titles[0]:
        raise SystemExit("EPUB metadata check failed: book title is missing.")
    if len([name for name in names if name.endswith(".xhtml")]) < len(items) + 7:
        raise SystemExit("EPUB chapter check failed: front matter and essay documents were not split as expected.")
    # Verify front-matter isolation and content integrity, not merely ZIP validity.
    xhtml_docs = {}
    for name in names:
        if name.endswith(".xhtml"):
            xhtml_docs[name] = ET.fromstring(archive.read(name))
    def find_id(identifier):
        for doc_name, doc_root in xhtml_docs.items():
            node = next((element for element in doc_root.iter()
                         if element.attrib.get("id") == identifier), None)
            if node is not None:
                return doc_name, node
        return None, None
    required_ids = ["publication-information", "author-portrait-page", "epigraph-page", "foreword", "editors-note", "contents"]
    locations = {identifier: find_id(identifier)[0] for identifier in required_ids}
    if any(value is None for value in locations.values()):
        raise SystemExit(f"Front-matter structure check failed: {locations}")
    if len(set(locations.values())) != len(locations):
        raise SystemExit(f"Front-matter page isolation failed: {locations}")
    foreword_file, foreword_node = find_id("foreword")
    foreword_content_location = next(
        ((doc_name, node) for doc_name, doc_root in xhtml_docs.items()
         for node in doc_root.iter()
         if "foreword-content" in node.attrib.get("class", "").split()),
        None,
    )
    if foreword_content_location is None:
        raise SystemExit("Foreword content wrapper is missing.")
    foreword_content_file, foreword_content_node = foreword_content_location
    foreword_document = xhtml_docs[foreword_content_file]
    foreword_text_content = " ".join("".join(foreword_content_node.itertext()).split())
    if len(foreword_text_content) < 5000:
        raise SystemExit(f"Foreword content check failed: only {len(foreword_text_content)} characters survived conversion.")
    foreword_paragraphs = [node for node in foreword_content_node.iter()
                           if node.tag.rsplit("}", 1)[-1] == "p"]
    print(f"Foreword XHTML audit: {len(foreword_paragraphs)} paragraphs, {len(foreword_text_content)} text characters.")
    if len(foreword_paragraphs) < 15:
        raise SystemExit(f"Foreword paragraph check failed: expected at least 15 paragraphs, found {len(foreword_paragraphs)}.")
    foreword_classes = " ".join(node.attrib.get("class", "") for node in foreword_document.iter())
    if "footnotes" in foreword_classes:
        raise SystemExit("Duplicate footnote semantics remain in the Foreword.")
    if "signature" not in foreword_classes:
        raise SystemExit("Foreword signature block is missing.")
    print("Front-matter checks passed: separate XHTML pages, complete Foreword paragraphs and signature.")
print(f"EPUB created and package checks passed: {epub} ({epub.stat().st_size:,} bytes).")

print("PREVIEW BUILD COMPLETE. This is a review proof, not a publication-approved edition.")