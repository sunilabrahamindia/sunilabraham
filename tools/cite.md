---
layout: default
title: "Citation & Reference Generator"
description: "Generate formatted citations and reference records from TSAP pages, ISBNs, DOIs, or manual bibliographic details."
permalink: /tools/cite/
categories: [Tools]
created: 2027-01-01
---

Generate formatted citations and reference records from pages on this site, ISBNs, DOIs, or manually entered bibliographic details. Output is provided in APA 7th, MLA 9th, Chicago 17th, Harvard, Wikipedia citation templates, BibTeX, RIS, and TSAP Markdown, with a local reference list for collecting and exporting multiple sources.

External catalogue records and automated formatting can be incomplete or vary in style. Always check generated citations against the original source and your target style guide before publishing.

<section class="cite-tool" id="cite-root" aria-labelledby="cite-tool-heading">
  <h2 id="cite-tool-heading" class="cite-sr-only">Citation generator</h2>

  <div class="cite-tabs" role="tablist" aria-label="Source input mode">
    <button type="button" class="cite-tab is-active" role="tab" id="cite-tab-tsap" aria-controls="cite-panel-tsap" aria-selected="true" tabindex="0" data-tab="tsap">TSAP page</button>
    <button type="button" class="cite-tab" role="tab" id="cite-tab-lookup" aria-controls="cite-panel-lookup" aria-selected="false" tabindex="-1" data-tab="lookup">ISBN / DOI lookup</button>
    <button type="button" class="cite-tab" role="tab" id="cite-tab-manual" aria-controls="cite-panel-manual" aria-selected="false" tabindex="-1" data-tab="manual">Manual entry</button>
  </div>

  <!-- Tab 1: TSAP Page Picker -->
  <div id="cite-panel-tsap" class="cite-panel" role="tabpanel" aria-labelledby="cite-tab-tsap">
    <p class="cite-help">Search the site's indexed pages (loaded from <code>pages.json</code>) to populate the form below. Fields that are absent from the index—such as authors or Page IDs—are left blank rather than guessed.</p>
    <div class="cite-search-row">
      <div class="cite-field">
        <label for="cite-tsap-search">Search TSAP pages</label>
        <input id="cite-tsap-search" type="search" autocomplete="off" spellcheck="false" placeholder="Title, author, category, source, or path...">
      </div>
      <div class="cite-field cite-field--cat">
        <label for="cite-tsap-category">Category</label>
        <select id="cite-tsap-category">
          <option value="">All categories</option>
        </select>
      </div>
    </div>
    <div id="cite-tsap-status" class="cite-status" role="status" aria-live="polite">Loading page index when you open search...</div>
    <ul id="cite-tsap-results" class="cite-results" aria-label="Matching TSAP pages"></ul>
  </div>

  <!-- Tab 2: ISBN / DOI Lookup -->
  <div id="cite-panel-lookup" class="cite-panel" role="tabpanel" aria-labelledby="cite-tab-lookup" hidden>
    <p class="cite-help">Enter an ISBN-10, ISBN-13, or DOI (with or without <code>https://doi.org/</code>). Books are queried from Open Library; scholarly works are queried from Crossref. For side-by-side verification, see the <a href="/tools/isbn-checker/">ISBN Checker &amp; Book Lookup</a> and <a href="/tools/doi-checker/">DOI Checker &amp; Research Lookup</a>.</p>
    <form id="cite-lookup-form" novalidate>
      <div class="cite-input-row">
        <div class="cite-field">
          <label for="cite-lookup-input">ISBN or DOI</label>
          <input id="cite-lookup-input" type="text" inputmode="text" autocomplete="off" spellcheck="false" placeholder="e.g. 9780306406157 or 10.1000/182">
        </div>
        <button type="submit" id="cite-lookup-submit" class="cite-btn cite-btn--primary">Look up</button>
      </div>
    </form>
    <div id="cite-lookup-status" class="cite-status" role="status" aria-live="polite">Enter an ISBN-10, ISBN-13, or DOI to begin.</div>
  </div>

  <!-- Tab 3: Manual note -->
  <div id="cite-panel-manual" class="cite-panel" role="tabpanel" aria-labelledby="cite-tab-manual" hidden>
    <p class="cite-help">Fill in whichever bibliographic fields you have below. Blank fields are omitted cleanly from every citation format.</p>
  </div>

  <!-- Structured Metadata Editor -->
  <form id="cite-editor" class="cite-editor" novalidate aria-labelledby="cite-editor-heading">
    <div class="cite-editor-head">
      <h3 id="cite-editor-heading">Source details</h3>
      <div class="cite-editor-actions">
        <button type="button" id="cite-copy-link-btn" class="cite-btn cite-btn--ghost">Copy shareable link</button>
        <button type="button" id="cite-reset-btn" class="cite-btn cite-btn--ghost">Clear fields</button>
      </div>
    </div>

    <div class="cite-grid cite-grid--2">
      <div class="cite-field">
        <label for="f-type">Source type</label>
        <select id="f-type">
          <option value="web">Webpage / Online archive</option>
          <option value="book">Book / Edited volume</option>
          <option value="journal">Journal article</option>
          <option value="news">News / Blog article</option>
          <option value="report">Report / Working paper</option>
          <option value="paper">Conference paper / Talk</option>
        </select>
      </div>
      <div class="cite-field">
        <label for="f-title">Title</label>
        <input id="f-title" type="text" placeholder="Full title of the work">
      </div>
    </div>

    <div class="cite-grid cite-grid--2">
      <div class="cite-field">
        <label for="f-authors">Authors <span class="cite-label-hint">(one per line, or separated by semicolons)</span></label>
        <textarea id="f-authors" rows="2" placeholder="Sunil Abraham&#10;A. M. Abraham Ayrookuzhiel"></textarea>
      </div>
      <div class="cite-field">
        <label for="f-editors">Editors <span class="cite-label-hint">(optional, one per line)</span></label>
        <textarea id="f-editors" rows="2" placeholder="Y. T. Vinayaraj"></textarea>
      </div>
    </div>

    <div class="cite-grid cite-grid--3">
      <div class="cite-field">
        <label for="f-container">Site / Journal / Publication</label>
        <input id="f-container" type="text" placeholder="e.g. Religion and Society">
      </div>
      <div class="cite-field">
        <label for="f-publisher">Publisher / Institution</label>
        <input id="f-publisher" type="text" placeholder="e.g. CISRS">
      </div>
      <div class="cite-field">
        <label for="f-location">Place of publication</label>
        <input id="f-location" type="text" placeholder="e.g. Bengaluru">
      </div>
    </div>

    <div class="cite-grid cite-grid--4">
      <div class="cite-field">
        <label for="f-date">Date <span class="cite-label-hint">(YYYY, YYYY-MM, or YYYY-MM-DD)</span></label>
        <input id="f-date" type="text" placeholder="e.g. 2026-10-24">
      </div>
      <div class="cite-field">
        <label for="f-access-date">Access date</label>
        <input id="f-access-date" type="date">
      </div>
      <div class="cite-field">
        <label for="f-edition">Edition</label>
        <input id="f-edition" type="text" placeholder="e.g. 2nd">
      </div>
      <div class="cite-field">
        <label for="f-language">Language</label>
        <input id="f-language" type="text" placeholder="e.g. English">
      </div>
    </div>

    <div class="cite-grid cite-grid--4">
      <div class="cite-field">
        <label for="f-volume">Volume</label>
        <input id="f-volume" type="text" placeholder="e.g. 32">
      </div>
      <div class="cite-field">
        <label for="f-issue">Issue</label>
        <input id="f-issue" type="text" placeholder="e.g. 1">
      </div>
      <div class="cite-field">
        <label for="f-pages">Pages <span class="cite-label-hint">(auto en dash)</span></label>
        <input id="f-pages" type="text" placeholder="e.g. 12-25">
      </div>
      <div class="cite-field">
        <label for="f-page-id">TSAP Page ID <span class="cite-label-hint">(optional)</span></label>
        <input id="f-page-id" type="text" placeholder="e.g. TSAP-1352">
      </div>
    </div>

    <div class="cite-grid cite-grid--3">
      <div class="cite-field">
        <label for="f-url">URL</label>
        <input id="f-url" type="url" placeholder="https://...">
      </div>
      <div class="cite-field">
        <label for="f-doi">DOI</label>
        <input id="f-doi" type="text" placeholder="e.g. 10.1000/182">
      </div>
      <div class="cite-field">
        <label for="f-isbn">ISBN</label>
        <input id="f-isbn" type="text" placeholder="e.g. 978-0-306-40615-7">
      </div>
    </div>

    <details class="cite-disclosure">
      <summary>Web archiving &amp; notes (optional)</summary>
      <div class="cite-disclosure-body">
        <div class="cite-grid cite-grid--3">
          <div class="cite-field">
            <label for="f-archive-url">Archive URL</label>
            <input id="f-archive-url" type="url" placeholder="https://web.archive.org/web/...">
          </div>
          <div class="cite-field">
            <label for="f-archive-date">Archive date</label>
            <input id="f-archive-date" type="date">
          </div>
          <div class="cite-field">
            <label for="f-note">Note / Annotation</label>
            <input id="f-note" type="text" placeholder="Optional editorial note">
          </div>
        </div>
      </div>
    </details>
  </form>

  <!-- Live Quality Hints -->
  <div id="cite-hints" class="cite-hints" aria-live="polite" hidden></div>

  <!-- Output Section -->
  <section class="cite-outputs" aria-labelledby="cite-outputs-heading">
    <div class="cite-outputs-head">
      <h3 id="cite-outputs-heading">Generated citations</h3>
      <div class="cite-outputs-actions">
        <button type="button" id="cite-add-list-btn" class="cite-btn cite-btn--primary">+ Add to reference list</button>
      </div>
    </div>

    <div class="cite-format-pills" role="tablist" aria-label="Citation style">
      <button type="button" class="cite-pill is-active" role="tab" aria-selected="true" data-fmt="apa">APA 7th</button>
      <button type="button" class="cite-pill" role="tab" aria-selected="false" data-fmt="mla">MLA 9th</button>
      <button type="button" class="cite-pill" role="tab" aria-selected="false" data-fmt="chicago">Chicago 17th</button>
      <button type="button" class="cite-pill" role="tab" aria-selected="false" data-fmt="harvard">Harvard</button>
      <button type="button" class="cite-pill" role="tab" aria-selected="false" data-fmt="wikipedia">Wikipedia</button>
      <button type="button" class="cite-pill" role="tab" aria-selected="false" data-fmt="bibtex">BibTeX</button>
      <button type="button" class="cite-pill" role="tab" aria-selected="false" data-fmt="ris">RIS</button>
      <button type="button" class="cite-pill" role="tab" aria-selected="false" data-fmt="markdown">TSAP Markdown</button>
    </div>

    <div class="cite-preview-card">
      <div class="cite-preview-meta">
        <span id="cite-preview-label" class="cite-preview-label">APA 7th</span>
        <span id="cite-action-status" class="cite-action-status" role="status" aria-live="polite"></span>
      </div>
      <div id="cite-preview-box" class="cite-preview-box" tabindex="0"></div>
      <div id="cite-intext-row" class="cite-intext-row" hidden>
        <span class="cite-intext-label">In-text:</span>
        <code id="cite-intext-val" class="cite-intext-val"></code>
        <button type="button" id="cite-copy-intext-btn" class="cite-btn cite-btn--small">Copy in-text</button>
      </div>
      <div class="cite-preview-buttons">
        <button type="button" id="cite-copy-plain-btn" class="cite-btn cite-btn--primary">Copy citation</button>
        <button type="button" id="cite-copy-md-btn" class="cite-btn cite-btn--ghost">Copy Markdown</button>
        <button type="button" id="cite-download-single-btn" class="cite-btn cite-btn--ghost" hidden>Download file</button>
      </div>
    </div>

    <details class="cite-disclosure" id="cite-all-disclosure" open>
      <summary>All 8 citation formats</summary>
      <div id="cite-all-formats" class="cite-all-formats"></div>
    </details>
  </section>

  <!-- Reference List / Bibliography Builder -->
  <section class="cite-list-section" aria-labelledby="cite-list-heading">
    <div class="cite-outputs-head">
      <h3 id="cite-list-heading">Reference list (<span id="cite-list-count">0</span>)</h3>
      <div class="cite-editor-actions">
        <label for="cite-list-format" class="cite-sr-only">Bibliography format</label>
        <select id="cite-list-format" class="cite-list-select">
          <option value="apa">APA 7th</option>
          <option value="mla">MLA 9th</option>
          <option value="chicago">Chicago 17th</option>
          <option value="harvard">Harvard</option>
          <option value="wikipedia">Wikipedia</option>
          <option value="bibtex">BibTeX</option>
          <option value="ris">RIS</option>
          <option value="csljson">CSL-JSON</option>
          <option value="markdown">TSAP Markdown</option>
        </select>
        <button type="button" id="cite-list-copy-btn" class="cite-btn cite-btn--ghost">Copy all</button>
        <button type="button" id="cite-list-export-btn" class="cite-btn cite-btn--ghost">Export file</button>
        <button type="button" id="cite-list-clear-btn" class="cite-btn cite-btn--danger">Clear list</button>
      </div>
    </div>
    <p class="cite-help">Saved locally in your browser (<code>localStorage</code>). Nothing is uploaded to any server. Entries are sorted alphabetically by primary author or title when copied or exported.</p>
    <div id="cite-list-empty" class="cite-empty">No references added yet. Configure a source above and select "Add to reference list".</div>
    <ol id="cite-list-items" class="cite-list-items"></ol>
  </section>
</section>

<h2>About the generator</h2>
<p>This tool runs entirely in your browser. When you use the <strong>TSAP page</strong> tab, it reads the project's existing <code>pages.json</code> index (1,400+ entries). Because <code>pages.json</code> does not include permanent Page IDs and some records omit fields such as authors or publication dates, blank fields are left empty rather than guessed; you can add or edit any detail before copying.</p>
<p>When you use the <strong>ISBN / DOI lookup</strong> tab, books are queried directly from <a href="https://openlibrary.org/dev/docs/api/books">Open Library</a> and scholarly works from <a href="https://www.crossref.org/documentation/retrieve-metadata/rest-api/">Crossref</a>. No account or API key is required. Your reference list is stored only in your browser's local storage.</p>
<p>For TSAP internal pages, the <strong>TSAP Markdown</strong> output uses root-relative links (in line with the project's <a href="/tsap/agents/">AI Agent Instructions</a>) and applies en dashes (–) for page ranges. For external URLs, optional archive URL and archive date fields are supported so citations can record preserved snapshots such as the Wayback Machine.</p>
<p>Always verify author names, transliteration, publisher details, edition numbers, and dates against the physical book, PDF, or original webpage. Automated metadata can contain errors or omit co-authors and editors.</p>

<script>
(function () {
  "use strict";

  var SITE_NAME = "The Sunil Abraham Project";
  var SITE_ORIGIN = "https://sunilabraham.in";
  var STORAGE_KEY = "tsap_cite_ref_list_v1";
  var FORMAT_LABELS = {
    apa: "APA 7th",
    mla: "MLA 9th",
    chicago: "Chicago 17th",
    harvard: "Harvard",
    wikipedia: "Wikipedia",
    bibtex: "BibTeX",
    ris: "RIS",
    markdown: "TSAP Markdown"
  };
  var MONTHS_LONG = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var MONTHS_SHORT = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."];
  var MONTHS_HARV = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var PARTICLES = /^(van|von|de|del|della|di|da|dos|das|la|le|du|st\.?|al-?|bin|ibn|ter|ten)$/i;

  var state = {
    pages: null,
    pagesPromise: null,
    activeFormat: "apa",
    refList: []
  };

  function byId(id) { return document.getElementById(id); }

  function make(tag, className, text) {
    var el = document.createElement(tag);
    if (className) el.className = className;
    if (text !== undefined && text !== null && text !== "") el.textContent = String(text);
    return el;
  }

  function todayIso() {
    var d = new Date();
    var m = String(d.getMonth() + 1).padStart(2, "0");
    var day = String(d.getDate()).padStart(2, "0");
    return d.getFullYear() + "-" + m + "-" + day;
  }

  function normaliseRange(value) {
    return String(value || "").trim().replace(/\s*[-–—]+\s*/g, "–");
  }

  function bibtexRange(value) {
    return String(value || "").trim().replace(/\s*[-–—]+\s*/g, "--");
  }

  function cleanDoi(raw) {
    var s = String(raw || "").trim();
    s = s.replace(/^https?:\/\/(dx\.)?doi\.org\//i, "").replace(/^doi:\s*/i, "");
    return s.trim();
  }

  function cleanIsbn(raw) {
    return String(raw || "").replace(/[\s-]/g, "").toUpperCase();
  }

  function validIsbn10(v) {
    if (!/^\d{9}[\dX]$/.test(v)) return false;
    var sum = 0;
    for (var i = 0; i < 10; i++) sum += (v.charAt(i) === "X" ? 10 : Number(v.charAt(i))) * (10 - i);
    return sum % 11 === 0;
  }

  function validIsbn13(v) {
    if (!/^\d{13}$/.test(v)) return false;
    var sum = 0;
    for (var i = 0; i < 12; i++) sum += Number(v.charAt(i)) * (i % 2 === 0 ? 1 : 3);
    return (10 - (sum % 10)) % 10 === Number(v.charAt(12));
  }

  function toRootRelativeIfTsap(url) {
    var s = String(url || "").trim();
    if (!s) return "";
    if (s.indexOf("/") === 0 && s.indexOf("//") !== 0) return s;
    if (/^https?:\/\/(www\.)?sunilabraham\.in(\/|$)/i.test(s)) {
      return s.replace(/^https?:\/\/(www\.)?sunilabraham\.in/i, "") || "/";
    }
    return s;
  }

  function toAbsoluteUrl(url) {
    var s = String(url || "").trim();
    if (!s) return "";
    if (s.indexOf("/") === 0 && s.indexOf("//") !== 0) return SITE_ORIGIN + s;
    return s;
  }

  function parseDateParts(raw) {
    var s = String(raw || "").trim();
    if (!s) return { year: "", month: 0, day: 0, raw: "" };
    var m = s.match(/^(\d{4})(?:-(\d{1,2})(?:-(\d{1,2}))?)?$/);
    if (m) {
      return {
        year: m[1],
        month: m[2] ? Math.max(0, Math.min(12, Number(m[2]))) : 0,
        day: m[3] ? Math.max(0, Math.min(31, Number(m[3]))) : 0,
        raw: s
      };
    }
    var y = s.match(/\b(\d{4})\b/);
    return { year: y ? y[1] : "", month: 0, day: 0, raw: s };
  }

  function fmtDateDmy(parts, monthNames) {
    if (!parts || !parts.year) return parts ? parts.raw : "";
    if (parts.month && parts.day) return parts.day + " " + monthNames[parts.month - 1] + " " + parts.year;
    if (parts.month) return monthNames[parts.month - 1] + " " + parts.year;
    return parts.year;
  }

  function fmtDateApa(parts) {
    if (!parts || !parts.year) return "n.d.";
    if (parts.month && parts.day) return parts.year + ", " + MONTHS_LONG[parts.month - 1] + " " + parts.day;
    if (parts.month) return parts.year + ", " + MONTHS_LONG[parts.month - 1];
    return parts.year;
  }

  function fmtDateIso(parts) {
    if (!parts || !parts.year) return parts ? parts.raw : "";
    if (parts.month && parts.day) return parts.year + "-" + String(parts.month).padStart(2, "0") + "-" + String(parts.day).padStart(2, "0");
    if (parts.month) return parts.year + "-" + String(parts.month).padStart(2, "0");
    return parts.year;
  }

  function parsePerson(raw) {
    var s = String(raw || "").trim();
    if (!s) return null;
    if (s.indexOf(",") !== -1) {
      var segs = s.split(",");
      return { family: segs[0].trim(), given: segs.slice(1).join(",").trim(), literal: false, full: s };
    }
    // Heuristic: institutional names stay un-inverted
    if (/\b(Centre|Center|Institute|Ministry|Government|University|Committee|Commission|Foundation|Organisation|Organization|Project|Society|Association|Council|Trust|Board|Department|Library|Archive|Press|Publications?|Editors?)\b/i.test(s) && s.split(/\s+/).length >= 2) {
      return { family: s, given: "", literal: true, full: s };
    }
    var words = s.split(/\s+/);
    if (words.length === 1) return { family: words[0], given: "", literal: true, full: s };
    var idx = words.length - 1;
    while (idx > 1 && PARTICLES.test(words[idx - 1])) idx--;
    return {
      family: words.slice(idx).join(" "),
      given: words.slice(0, idx).join(" "),
      literal: false,
      full: s
    };
  }

  function parsePeopleList(raw) {
    return String(raw || "")
      .split(/[\n;]+/)
      .map(parsePerson)
      .filter(Boolean);
  }

  function initials(given, withSpace) {
    if (!given) return "";
    return given.split(/[\s]+/).filter(Boolean).map(function (part) {
      return part.split("-").map(function (sub) {
        if (!sub) return "";
        if (/^[A-Z]\.$/.test(sub)) return sub;
        return sub.charAt(0).toUpperCase() + ".";
      }).join("-");
    }).join(withSpace ? " " : "");
  }

  function joinNames(arr, lastSep) {
    if (arr.length === 0) return "";
    if (arr.length === 1) return arr[0];
    if (arr.length === 2) return arr[0] + lastSep + arr[1];
    return arr.slice(0, -1).join(", ") + lastSep + arr[arr.length - 1];
  }

  function formatAuthorsApa(people) {
    if (!people.length) return "";
    var formatted = people.map(function (p) {
      return p.literal || !p.given ? p.family : p.family + ", " + initials(p.given, true);
    });
    if (formatted.length > 20) return formatted.slice(0, 19).join(", ") + ", . . . " + formatted[formatted.length - 1];
    if (formatted.length === 1) return formatted[0];
    if (formatted.length === 2) return formatted[0] + ", & " + formatted[1];
    return formatted.slice(0, -1).join(", ") + ", & " + formatted[formatted.length - 1];
  }

  function formatAuthorsMla(people) {
    if (!people.length) return "";
    var first = people[0];
    var fStr = first.literal || !first.given ? first.family : first.family + ", " + first.given;
    if (people.length === 1) return fStr;
    if (people.length === 2) return fStr + ", and " + people[1].full;
    return fStr + ", et al.";
  }

  function formatAuthorsChicago(people) {
    if (!people.length) return "";
    var formatted = people.map(function (p, i) {
      if (p.literal || !p.given) return p.family;
      return i === 0 ? p.family + ", " + p.given : p.given + " " + p.family;
    });
    if (formatted.length > 10) return formatted.slice(0, 7).join(", ") + ", et al.";
    if (formatted.length === 1) return formatted[0];
    if (formatted.length === 2) return formatted[0] + ", and " + formatted[1];
    return formatted.slice(0, -1).join(", ") + ", and " + formatted[formatted.length - 1];
  }

  function formatAuthorsHarvard(people) {
    if (!people.length) return "";
    var formatted = people.map(function (p) {
      return p.literal || !p.given ? p.family : p.family + ", " + initials(p.given, false);
    });
    if (formatted.length === 1) return formatted[0];
    if (formatted.length === 2) return formatted[0] + " and " + formatted[1];
    if (formatted.length === 3) return formatted[0] + ", " + formatted[1] + " and " + formatted[2];
    return formatted[0] + " et al.";
  }

  function ensurePeriod(s) {
    var t = String(s || "").trim();
    if (!t) return "";
    return /[.!?]$/.test(t) ? t : t + ".";
  }

  function readForm() {
    return {
      type: byId("f-type").value || "web",
      title: byId("f-title").value.trim(),
      authorsRaw: byId("f-authors").value.trim(),
      editorsRaw: byId("f-editors").value.trim(),
      container: byId("f-container").value.trim(),
      publisher: byId("f-publisher").value.trim(),
      location: byId("f-location").value.trim(),
      date: byId("f-date").value.trim(),
      accessDate: byId("f-access-date").value.trim(),
      edition: byId("f-edition").value.trim(),
      language: byId("f-language").value.trim(),
      volume: byId("f-volume").value.trim(),
      issue: byId("f-issue").value.trim(),
      pages: byId("f-pages").value.trim(),
      pageId: byId("f-page-id").value.trim(),
      url: byId("f-url").value.trim(),
      doi: cleanDoi(byId("f-doi").value),
      isbn: byId("f-isbn").value.trim(),
      archiveUrl: byId("f-archive-url").value.trim(),
      archiveDate: byId("f-archive-date").value.trim(),
      note: byId("f-note").value.trim()
    };
  }

  function writeForm(d) {
    byId("f-type").value = d.type || "web";
    byId("f-title").value = d.title || "";
    byId("f-authors").value = d.authorsRaw || "";
    byId("f-editors").value = d.editorsRaw || "";
    byId("f-container").value = d.container || "";
    byId("f-publisher").value = d.publisher || "";
    byId("f-location").value = d.location || "";
    byId("f-date").value = d.date || "";
    byId("f-access-date").value = d.accessDate !== undefined ? d.accessDate : todayIso();
    byId("f-edition").value = d.edition || "";
    byId("f-language").value = d.language || "";
    byId("f-volume").value = d.volume || "";
    byId("f-issue").value = d.issue || "";
    byId("f-pages").value = d.pages || "";
    byId("f-page-id").value = d.pageId || "";
    byId("f-url").value = d.url || "";
    byId("f-doi").value = d.doi || "";
    byId("f-isbn").value = d.isbn || "";
    byId("f-archive-url").value = d.archiveUrl || "";
    byId("f-archive-date").value = d.archiveDate || "";
    byId("f-note").value = d.note || "";
    renderAll();
  }

  // Segment helpers: [{t: text, i: italic, u: url, b: bold}]
  function segText(segs) { return segs.map(function (s) { return s.t; }).join(""); }
  function segMarkdown(segs) {
    return segs.map(function (s) {
      if (s.u) return "[" + s.t + "](" + s.u + ")";
      if (s.i) return "*" + s.t + "*";
      if (s.b) return "**" + s.t + "**";
      return s.t;
    }).join("");
  }

  function appendSegs(parent, segs) {
    segs.forEach(function (s) {
      if (s.u && /^(https?:\/\/|\/)/i.test(s.u)) {
        var a = make("a", "", s.t);
        a.href = s.u;
        if (/^https?:\/\//i.test(s.u)) { a.rel = "noopener noreferrer"; a.target = "_blank"; }
        parent.appendChild(a);
      } else if (s.i) {
        parent.appendChild(make("em", "", s.t));
      } else if (s.b) {
        parent.appendChild(make("strong", "", s.t));
      } else {
        parent.appendChild(document.createTextNode(s.t));
      }
    });
  }

  function buildCitation(d, fmt) {
    var authors = parsePeopleList(d.authorsRaw);
    var editors = parsePeopleList(d.editorsRaw);
    var dp = parseDateParts(d.date);
    var ap = parseDateParts(d.archiveDate);
    var acc = parseDateParts(d.accessDate);
    var pages = normaliseRange(d.pages);
    var absUrl = toAbsoluteUrl(d.url);
    var doiUrl = d.doi ? "https://doi.org/" + d.doi : "";
    var segs = [];

    if (!d.title && !d.authorsRaw && !absUrl && !d.doi && !d.isbn) {
      return { segs: [{ t: "Select a TSAP page, look up an ISBN or DOI, or enter source details above to generate a citation." }], plain: "", md: "", code: false };
    }

    if (fmt === "apa") {
      var auth = formatAuthorsApa(authors);
      var ed = formatAuthorsApa(editors);
      if (auth) segs.push({ t: ensurePeriod(auth) + " " });
      else if (ed && d.type === "book") segs.push({ t: ed + (editors.length > 1 ? " (Eds.). " : " (Ed.). ") });
      else if (d.title) {
        segs.push({ t: d.title, i: (d.type === "book" || d.type === "report" || d.type === "web") });
        segs.push({ t: ". " });
      }

      segs.push({ t: "(" + fmtDateApa(dp) + "). " });

      if (auth || (ed && d.type === "book")) {
        if (d.title) {
          var italicTitle = (d.type === "book" || d.type === "report" || d.type === "web");
          segs.push({ t: d.title, i: italicTitle });
          if (d.edition && d.type === "book") segs.push({ t: " (" + d.edition + " ed.)" });
          segs.push({ t: ". " });
        }
      }

      if (d.type === "journal" && d.container) {
        segs.push({ t: d.container, i: true });
        if (d.volume) { segs.push({ t: ", " }); segs.push({ t: d.volume, i: true }); }
        if (d.issue) segs.push({ t: "(" + d.issue + ")" });
        if (pages) segs.push({ t: ", " + pages });
        segs.push({ t: ". " });
      } else if (d.type === "book") {
        if (auth && ed) segs.push({ t: "In " + ed + (editors.length > 1 ? " (Eds.). " : " (Ed.). ") });
        if (d.publisher) segs.push({ t: ensurePeriod(d.publisher) + " " });
      } else {
        if (d.container && d.container !== d.publisher) {
          segs.push({ t: d.container, i: (d.type === "news") });
          segs.push({ t: ". " });
        }
        if (d.publisher) segs.push({ t: ensurePeriod(d.publisher) + " " });
      }

      if (doiUrl) segs.push({ t: doiUrl, u: doiUrl });
      else if (absUrl) {
        if (!dp.year && acc.year) segs.push({ t: "Retrieved " + fmtDateDmy(acc, MONTHS_LONG) + ", from " });
        segs.push({ t: absUrl, u: absUrl });
      }
      if (d.archiveUrl) segs.push({ t: " (Archived" + (ap.year ? " " + fmtDateDmy(ap, MONTHS_LONG) : "") + ": " + d.archiveUrl + ")" });
      return { segs: segs, plain: segText(segs).trim(), md: segMarkdown(segs).trim(), code: false };
    }

    if (fmt === "mla") {
      var samePub = !!(d.container && d.publisher && d.container.toLowerCase() === d.publisher.toLowerCase());
      var mAuth = formatAuthorsMla(authors);
      if (mAuth) segs.push({ t: ensurePeriod(mAuth) + " " });
      if (d.title) {
        if (d.type === "book" || d.type === "report") {
          segs.push({ t: d.title, i: true });
          segs.push({ t: ". " });
        } else {
          segs.push({ t: '"' + ensurePeriod(d.title) + '" ' });
        }
      }
      if (d.container) {
        segs.push({ t: d.container, i: true });
        segs.push({ t: ", " });
      }
      if (d.edition && d.type === "book") segs.push({ t: d.edition + " ed., " });
      if (d.volume) segs.push({ t: "vol. " + d.volume + ", " });
      if (d.issue) segs.push({ t: "no. " + d.issue + ", " });
      if (d.publisher && !samePub) segs.push({ t: d.publisher + ", " });
      if (dp.year) segs.push({ t: fmtDateDmy(dp, MONTHS_SHORT) + ", " });
      if (pages) segs.push({ t: "pp. " + pages + ", " });
      if (doiUrl) { segs.push({ t: doiUrl, u: doiUrl }); segs.push({ t: "." }); }
      else if (absUrl) { segs.push({ t: absUrl, u: absUrl }); segs.push({ t: "." }); }
      if (acc.year && absUrl) segs.push({ t: " Accessed " + fmtDateDmy(acc, MONTHS_SHORT) + "." });
      var mPlain = segText(segs).trim().replace(/,\s*$/, ".").replace(/\.\.+/g, ".");
      var mMd = segMarkdown(segs).trim().replace(/,\s*$/, ".");
      return { segs: segs, plain: mPlain, md: mMd, code: false };
    }

    if (fmt === "chicago") {
      var samePubC = !!(d.container && d.publisher && d.container.toLowerCase() === d.publisher.toLowerCase());
      var cAuth = formatAuthorsChicago(authors);
      var cEd = formatAuthorsChicago(editors);
      if (cAuth) segs.push({ t: ensurePeriod(cAuth) + " " });
      else if (cEd && d.type === "book") segs.push({ t: cEd + (editors.length > 1 ? ", eds. " : ", ed. ") });
      if (d.title) {
        if (d.type === "book" || d.type === "report") {
          segs.push({ t: d.title, i: true });
          segs.push({ t: ". " });
        } else {
          segs.push({ t: '"' + ensurePeriod(d.title) + '" ' });
        }
      }
      if (d.type === "journal" && d.container) {
        segs.push({ t: d.container, i: true });
        if (d.volume) segs.push({ t: " " + d.volume });
        if (d.issue) segs.push({ t: ", no. " + d.issue });
        if (dp.year) segs.push({ t: " (" + (dp.month ? MONTHS_LONG[dp.month - 1] + " " + dp.year : dp.year) + ")" });
        if (pages) segs.push({ t: ": " + pages });
        segs.push({ t: ". " });
      } else if (d.type === "book") {
        if (d.edition) segs.push({ t: d.edition + " ed. " });
        if (d.location) segs.push({ t: d.location + ": " });
        if (d.publisher) segs.push({ t: d.publisher + (dp.year ? ", " : ". ") });
        if (dp.year) segs.push({ t: dp.year + ". " });
      } else {
        if (d.container) { segs.push({ t: d.container, i: true }); segs.push({ t: ". " }); }
        if (d.publisher && !samePubC) segs.push({ t: d.publisher + ", " });
        if (dp.year) segs.push({ t: fmtDateDmy(dp, MONTHS_LONG) + ". " });
      }
      if (doiUrl) { segs.push({ t: doiUrl, u: doiUrl }); segs.push({ t: "." }); }
      else if (absUrl) {
        if (acc.year && !dp.year) segs.push({ t: "Accessed " + fmtDateDmy(acc, MONTHS_LONG) + ". " });
        segs.push({ t: absUrl, u: absUrl });
        segs.push({ t: "." });
      }
      return { segs: segs, plain: segText(segs).trim(), md: segMarkdown(segs).trim(), code: false };
    }

    if (fmt === "harvard") {
      var samePubH = !!(d.container && d.publisher && d.container.toLowerCase() === d.publisher.toLowerCase());
      var hAuth = formatAuthorsHarvard(authors);
      var hTitleInLead = !hAuth && !!d.title;
      if (hAuth) segs.push({ t: hAuth + " " });
      else if (hTitleInLead) {
        if (d.type === "book" || d.type === "report" || d.type === "web") {
          segs.push({ t: d.title, i: true });
          segs.push({ t: " " });
        } else {
          segs.push({ t: "'" + d.title + "' " });
        }
      }
      segs.push({ t: "(" + (dp.year || "n.d.") + ") " });
      if (d.title && !hTitleInLead) {
        if (d.type === "book" || d.type === "report" || d.type === "web") {
          segs.push({ t: d.title, i: true });
          segs.push({ t: ". " });
        } else {
          segs.push({ t: "'" + d.title + "', " });
        }
      }
      if (d.type === "journal" && d.container) {
        segs.push({ t: d.container, i: true });
        if (d.volume) segs.push({ t: ", " + d.volume });
        if (d.issue) segs.push({ t: "(" + d.issue + ")" });
        if (pages) segs.push({ t: ", pp. " + pages });
        segs.push({ t: ". " });
      } else {
        if (d.container) { segs.push({ t: d.container, i: true }); segs.push({ t: ". " }); }
        if (d.location) segs.push({ t: d.location + ": " });
        if (d.publisher && !samePubH) segs.push({ t: d.publisher + ". " });
      }
      if (doiUrl) segs.push({ t: "doi: " + d.doi + "." });
      else if (absUrl) {
        segs.push({ t: "Available at: " });
        segs.push({ t: absUrl, u: absUrl });
        if (acc.year) segs.push({ t: " (Accessed: " + fmtDateDmy(acc, MONTHS_HARV) + ")." });
      }
      return { segs: segs, plain: segText(segs).trim(), md: segMarkdown(segs).trim(), code: false };
    }

    if (fmt === "wikipedia") {
      var samePubW = !!(d.container && d.publisher && d.container.toLowerCase() === d.publisher.toLowerCase());
      var tpl = d.type === "book" ? "cite book" : d.type === "journal" ? "cite journal" : d.type === "news" ? "cite news" : "cite web";
      var fields = [];
      authors.forEach(function (p, i) {
        var idx = i === 0 ? "" : String(i + 1);
        if (p.literal || !p.given) fields.push("author" + idx + "=" + p.family);
        else { fields.push("last" + idx + "=" + p.family); fields.push("first" + idx + "=" + p.given); }
      });
      editors.forEach(function (p, i) {
        var idx = i === 0 ? "" : String(i + 1);
        if (p.literal || !p.given) fields.push("editor" + idx + "=" + p.family);
        else { fields.push("editor-last" + idx + "=" + p.family); fields.push("editor-first" + idx + "=" + p.given); }
      });
      if (d.title) fields.push("title=" + d.title);
      if (d.container) {
        fields.push((tpl === "cite journal" ? "journal=" : tpl === "cite news" ? "work=" : "website=") + d.container);
      }
      if (d.publisher && !samePubW) fields.push("publisher=" + d.publisher);
      if (d.location) fields.push("location=" + d.location);
      if (d.edition) fields.push("edition=" + d.edition);
      if (dp.year) fields.push("date=" + fmtDateIso(dp));
      if (d.volume) fields.push("volume=" + d.volume);
      if (d.issue) fields.push("issue=" + d.issue);
      if (pages) fields.push("pages=" + pages);
      if (d.isbn) fields.push("isbn=" + d.isbn);
      if (d.doi) fields.push("doi=" + d.doi);
      if (d.language && d.language.toLowerCase() !== "english" && d.language.toLowerCase() !== "en") fields.push("language=" + d.language);
      if (absUrl) fields.push("url=" + absUrl);
      if (d.archiveUrl) fields.push("archive-url=" + d.archiveUrl);
      if (d.archiveDate) fields.push("archive-date=" + d.archiveDate);
      if (absUrl && acc.year) fields.push("access-date=" + d.accessDate);
      // Escaped with hex escapes so Jekyll Liquid never evaluates double braces at build time
      var out = "\x7b\x7b" + tpl + " | " + fields.join(" | ") + "\x7d\x7d";
      return { segs: [{ t: out }], plain: out, md: "`" + out + "`", code: true };
    }

    if (fmt === "bibtex") {
      var samePubB = !!(d.container && d.publisher && d.container.toLowerCase() === d.publisher.toLowerCase());
      var bType = d.type === "book" ? "book" : d.type === "journal" ? "article" : d.type === "paper" ? "inproceedings" : d.type === "report" ? "techreport" : "misc";
      var keyWord = (d.title || "ref").toLowerCase().replace(/[^a-z0-9\s]/g, "").split(/\s+/).find(function (w) { return w.length > 2 && !/^(the|and|for|from|with|into|that|this)$/.test(w); }) || "item";
      var keyAuthor = authors.length ? authors[0].family.toLowerCase().replace(/[^a-z0-9]/g, "") : keyWord;
      var keyYear = dp.year || "nd";
      var key = keyAuthor + keyYear + (authors.length ? keyWord : "ref");
      function escBib(v) { return String(v).replace(/([&%$#_{}])/g, "\\$1"); }
      var bibFields = [];
      if (authors.length) bibFields.push("  author = {" + authors.map(function (p) { return escBib(p.literal || !p.given ? "{" + p.family + "}" : p.family + ", " + p.given); }).join(" and ") + "}");
      if (editors.length) bibFields.push("  editor = {" + editors.map(function (p) { return escBib(p.literal || !p.given ? "{" + p.family + "}" : p.family + ", " + p.given); }).join(" and ") + "}");
      if (d.title) bibFields.push("  title = {" + escBib(d.title) + "}");
      if (d.container) bibFields.push("  " + (bType === "article" ? "journal" : bType === "inproceedings" ? "booktitle" : "howpublished") + " = {" + escBib(d.container) + "}");
      if (d.publisher && !samePubB) bibFields.push("  publisher = {" + escBib(d.publisher) + "}");
      if (d.location) bibFields.push("  address = {" + escBib(d.location) + "}");
      if (dp.year) bibFields.push("  year = {" + dp.year + "}");
      if (dp.month) bibFields.push("  month = {" + MONTHS_SHORT[dp.month - 1].replace(".", "").toLowerCase() + "}");
      if (d.edition) bibFields.push("  edition = {" + escBib(d.edition) + "}");
      if (d.volume) bibFields.push("  volume = {" + escBib(d.volume) + "}");
      if (d.issue) bibFields.push("  number = {" + escBib(d.issue) + "}");
      if (pages) bibFields.push("  pages = {" + bibtexRange(d.pages) + "}");
      if (d.isbn) bibFields.push("  isbn = {" + escBib(d.isbn) + "}");
      if (d.doi) bibFields.push("  doi = {" + escBib(d.doi) + "}");
      if (absUrl) bibFields.push("  url = {" + absUrl + "}");
      if (absUrl && acc.year) bibFields.push("  urldate = {" + d.accessDate + "}");
      if (d.note || d.pageId) bibFields.push("  note = {" + escBib([d.pageId ? "TSAP Page ID: " + d.pageId : "", d.note].filter(Boolean).join(". ")) + "}");
      var bib = "@" + bType + "{" + key + (bibFields.length ? ",\n" + bibFields.join(",\n") + "\n" : "\n") + "}";
      return { segs: [{ t: bib }], plain: bib, md: "```bibtex\n" + bib + "\n```", code: true };
    }

    if (fmt === "ris") {
      var samePubR = !!(d.container && d.publisher && d.container.toLowerCase() === d.publisher.toLowerCase());
      var rType = d.type === "book" ? "BOOK" : d.type === "journal" ? "JOUR" : d.type === "news" ? "NEWS" : d.type === "report" ? "RPRT" : d.type === "paper" ? "CPAPER" : "ELEC";
      var rLines = ["TY  - " + rType];
      if (d.title) rLines.push("TI  - " + d.title);
      authors.forEach(function (p) { rLines.push("AU  - " + (p.literal || !p.given ? p.family : p.family + ", " + p.given)); });
      editors.forEach(function (p) { rLines.push("ED  - " + (p.literal || !p.given ? p.family : p.family + ", " + p.given)); });
      if (d.container) rLines.push((rType === "JOUR" ? "JO  - " : "T2  - ") + d.container);
      if (d.publisher && !samePubR) rLines.push("PB  - " + d.publisher);
      if (d.location) rLines.push("CY  - " + d.location);
      if (dp.year) rLines.push("PY  - " + dp.year);
      if (dp.year) rLines.push("DA  - " + dp.year + "/" + (dp.month ? String(dp.month).padStart(2, "0") : "") + "/" + (dp.day ? String(dp.day).padStart(2, "0") : ""));
      if (d.edition) rLines.push("ET  - " + d.edition);
      if (d.volume) rLines.push("VL  - " + d.volume);
      if (d.issue) rLines.push("IS  - " + d.issue);
      if (pages) {
        var pr = pages.split("–");
        rLines.push("SP  - " + pr[0]);
        if (pr[1]) rLines.push("EP  - " + pr[1]);
      }
      if (d.isbn) rLines.push("SN  - " + d.isbn);
      if (d.doi) rLines.push("DO  - " + d.doi);
      if (absUrl) rLines.push("UR  - " + absUrl);
      if (absUrl && acc.year) rLines.push("Y2  - " + d.accessDate.replace(/-/g, "/"));
      if (d.note || d.pageId) rLines.push("N1  - " + [d.pageId ? "TSAP Page ID: " + d.pageId : "", d.note].filter(Boolean).join(". "));
      rLines.push("ER  - ");
      var ris = rLines.join("\n");
      return { segs: [{ t: ris }], plain: ris, md: "```ris\n" + ris + "\n```", code: true };
    }

    // TSAP Markdown: root-relative links for internal pages per tsap/agents.md
    var mdLinkUrl = toRootRelativeIfTsap(d.url) || doiUrl;
    var mdSegs = [];
    if (authors.length) mdSegs.push({ t: joinNames(authors.map(function (p) { return p.full; }), ", ") + ". " });
    if (d.title) {
      if (mdLinkUrl) mdSegs.push({ t: d.title, u: mdLinkUrl });
      else mdSegs.push({ t: d.title, i: (d.type === "book") });
      mdSegs.push({ t: ". " });
    }
    if (d.container) { mdSegs.push({ t: d.container, i: true }); mdSegs.push({ t: ". " }); }
    if (d.publisher && d.publisher.toLowerCase() !== d.container.toLowerCase()) mdSegs.push({ t: d.publisher + ". " });
    if (dp.year) mdSegs.push({ t: fmtDateDmy(dp, MONTHS_LONG) + ". " });
    if (pages) mdSegs.push({ t: "pp. " + pages + ". " });
    if (d.isbn) mdSegs.push({ t: "ISBN " + d.isbn + ". " });
    if (d.doi) mdSegs.push({ t: "DOI: " + d.doi + ". " });
    if (d.pageId) mdSegs.push({ t: "Page ID: " + d.pageId + ". " });
    if (d.archiveUrl) mdSegs.push({ t: "[Archived copy" + (ap.year ? ", " + fmtDateDmy(ap, MONTHS_LONG) : "") + "](" + d.archiveUrl + "). " });
    if (d.note) mdSegs.push({ t: ensurePeriod(d.note) });
    var mdOut = segMarkdown(mdSegs).trim();
    return { segs: [{ t: mdOut }], plain: mdOut, md: mdOut, code: true };
  }

  function renderHints(d) {
    var box = byId("cite-hints");
    if (!d.title && !d.authorsRaw && !d.url && !d.doi && !d.isbn) { box.hidden = true; box.replaceChildren(); return; }
    var notes = [];
    if (!d.authorsRaw && !d.editorsRaw) notes.push("No author or editor entered—verify whether one should be credited.");
    if (!d.date) notes.push("No date entered—styles will show \"n.d.\" or omit the year.");
    if (d.type === "book" && !d.publisher) notes.push("Publisher is blank for a book citation.");
    if (d.type === "journal" && (!d.container || !d.volume)) notes.push("Journal name or volume is blank.");
    if (d.url && /^https?:\/\//i.test(d.url) && !/^https?:\/\/(www\.)?sunilabraham\.in/i.test(d.url) && !d.archiveUrl) {
      notes.push("External URL has no archive snapshot recorded yet (optional: add a Wayback Machine URL under Web archiving).");
    }
    if (!notes.length) { box.hidden = true; box.replaceChildren(); return; }
    box.hidden = false;
    box.replaceChildren();
    box.appendChild(make("strong", "", "Completeness check: "));
    box.appendChild(document.createTextNode(notes.join(" ")));
  }

  function renderAll() {
    var d = readForm();
    var res = buildCitation(d, state.activeFormat);
    byId("cite-preview-label").textContent = FORMAT_LABELS[state.activeFormat];
    var box = byId("cite-preview-box");
    box.replaceChildren();
    if (res.code) {
      var pre = make("pre", "cite-code");
      pre.appendChild(make("code", "", res.plain));
      box.appendChild(pre);
    } else {
      appendSegs(box, res.segs);
    }
    var dlBtn = byId("cite-download-single-btn");
    if (state.activeFormat === "bibtex" || state.activeFormat === "ris") {
      dlBtn.hidden = false;
      dlBtn.textContent = state.activeFormat === "bibtex" ? "Download .bib" : "Download .ris";
    } else {
      dlBtn.hidden = true;
    }

    var intextRow = byId("cite-intext-row");
    var intextText = buildInText(d, state.activeFormat);
    if (intextText) {
      intextRow.hidden = false;
      byId("cite-intext-val").textContent = intextText;
    } else {
      intextRow.hidden = true;
      byId("cite-intext-val").textContent = "";
    }

    renderHints(d);

    if (byId("cite-all-disclosure").open) renderAllFormats(d);
  }

  function buildInText(d, fmt) {
    if (!d.title && !d.authorsRaw) return "";
    if (fmt === "bibtex" || fmt === "ris" || fmt === "wikipedia" || fmt === "markdown") return "";
    var authors = parsePeopleList(d.authorsRaw);
    var dp = parseDateParts(d.date);
    var yr = dp.year || "n.d.";
    var pages = normaliseRange(d.pages);
    var lead = "";
    if (authors.length === 1) lead = authors[0].family;
    else if (authors.length === 2) lead = authors[0].family + (fmt === "apa" ? " & " : " and ") + authors[1].family;
    else if (authors.length >= 3) lead = authors[0].family + " et al.";
    else {
      lead = '"' + d.title + '"';
    }
    if (fmt === "mla") return "(" + lead + (pages ? " " + pages : "") + ")";
    if (fmt === "chicago") return "(" + lead + " " + yr + (pages ? ", " + pages : "") + ")";
    return "(" + lead + ", " + yr + (pages ? ", " + (fmt === "harvard" ? "p. " : "pp. ") + pages : "") + ")";
  }

  function buildCslJson(d) {
    var authors = parsePeopleList(d.authorsRaw);
    var editors = parsePeopleList(d.editorsRaw);
    var dp = parseDateParts(d.date);
    var cslType = d.type === "book" ? "book" : d.type === "journal" ? "article-journal" : d.type === "news" ? "article-newspaper" : d.type === "report" ? "report" : d.type === "paper" ? "paper-conference" : "webpage";
    var obj = { type: cslType };
    if (d.title) obj.title = d.title;
    if (authors.length) obj.author = authors.map(function (p) { return p.literal || !p.given ? { literal: p.family } : { family: p.family, given: p.given }; });
    if (editors.length) obj.editor = editors.map(function (p) { return p.literal || !p.given ? { literal: p.family } : { family: p.family, given: p.given }; });
    if (d.container) obj["container-title"] = d.container;
    if (d.publisher) obj.publisher = d.publisher;
    if (d.location) obj["publisher-place"] = d.location;
    if (dp.year) obj.issued = { "date-parts": [[Number(dp.year)].concat(dp.month ? [dp.month] : []).concat(dp.day ? [dp.day] : [])] };
    if (d.edition) obj.edition = d.edition;
    if (d.volume) obj.volume = d.volume;
    if (d.issue) obj.issue = d.issue;
    if (d.pages) obj.page = normaliseRange(d.pages);
    if (d.isbn) obj.ISBN = d.isbn;
    if (d.doi) obj.DOI = d.doi;
    if (d.url) obj.URL = toAbsoluteUrl(d.url);
    if (d.note || d.pageId) obj.note = [d.pageId ? "TSAP Page ID: " + d.pageId : "", d.note].filter(Boolean).join(". ");
    return obj;
  }

  function renderAllFormats(d) {
    var wrap = byId("cite-all-formats");
    wrap.replaceChildren();
    if (!d.title && !d.authorsRaw && !d.url && !d.doi && !d.isbn) {
      wrap.appendChild(make("p", "cite-help", "All 8 formats (APA 7th, MLA 9th, Chicago 17th, Harvard, Wikipedia, BibTeX, RIS, and TSAP Markdown) will appear here once you select a TSAP page, look up an ISBN/DOI, or enter source details above."));
      return;
    }
    Object.keys(FORMAT_LABELS).forEach(function (fmt) {
      var res = buildCitation(d, fmt);
      var card = make("div", "cite-mini-card");
      var head = make("div", "cite-mini-head");
      head.appendChild(make("strong", "", FORMAT_LABELS[fmt]));
      var btn = make("button", "cite-btn cite-btn--small", "Copy");
      btn.type = "button";
      btn.addEventListener("click", function () { copyText(res.plain, FORMAT_LABELS[fmt] + " copied."); });
      head.appendChild(btn);
      card.appendChild(head);
      if (res.code) {
        var pre = make("pre", "cite-code");
        pre.appendChild(make("code", "", res.plain));
        card.appendChild(pre);
      } else {
        var p = make("p", "cite-mini-body");
        appendSegs(p, res.segs);
        card.appendChild(p);
      }
      var it = buildInText(d, fmt);
      if (it) {
        var itLine = make("p", "cite-mini-intext");
        itLine.appendChild(make("span", "cite-intext-label", "In-text: "));
        itLine.appendChild(make("code", "cite-intext-val", it));
        card.appendChild(itLine);
      }
      wrap.appendChild(card);
    });
  }

  function flashStatus(msg) {
    var el = byId("cite-action-status");
    el.textContent = msg;
    window.clearTimeout(flashStatus._t);
    flashStatus._t = window.setTimeout(function () { el.textContent = ""; }, 3500);
  }

  async function copyText(text, successMsg) {
    if (!text) { flashStatus("Nothing to copy yet."); return; }
    try {
      await navigator.clipboard.writeText(text);
      flashStatus(successMsg || "Copied to clipboard.");
    } catch (err) {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand("copy"); flashStatus(successMsg || "Copied to clipboard."); }
      catch (e) { flashStatus("Copy failed—please select the text manually."); }
      document.body.removeChild(ta);
    }
  }

  function downloadFile(content, filename, mime) {
    var blob = new Blob([content], { type: mime || "text/plain;charset=utf-8" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  }

  // Reference List (localStorage)
  function loadRefList() {
    try {
      var raw = window.localStorage.getItem(STORAGE_KEY);
      if (raw) {
        var parsed = JSON.parse(raw);
        if (Array.isArray(parsed)) state.refList = parsed;
      }
    } catch (err) { state.refList = []; }
    renderRefList();
  }

  function saveRefList() {
    try { window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state.refList)); }
    catch (err) { flashStatus("Could not save to local storage."); }
  }

  function sortKey(d) {
    var people = parsePeopleList(d.authorsRaw);
    if (people.length) return people[0].family.toLowerCase();
    return String(d.title || "").toLowerCase().replace(/^(a|an|the)\s+/, "");
  }

  function renderRefList() {
    var fmt = byId("cite-list-format").value || "apa";
    var previewFmt = fmt === "csljson" ? "apa" : fmt;
    var listEl = byId("cite-list-items");
    var emptyEl = byId("cite-list-empty");
    byId("cite-list-count").textContent = String(state.refList.length);
    listEl.replaceChildren();
    if (!state.refList.length) { emptyEl.hidden = false; return; }
    emptyEl.hidden = true;
    var sorted = state.refList.map(function (item, idx) { return { item: item, idx: idx }; })
      .sort(function (a, b) { return sortKey(a.item).localeCompare(sortKey(b.item)); });
    sorted.forEach(function (entry) {
      var li = make("li", "cite-list-item");
      var body = make("div", "cite-list-body");
      var res = buildCitation(entry.item, previewFmt);
      if (res.code) {
        var pre = make("pre", "cite-code");
        pre.appendChild(make("code", "", res.plain));
        body.appendChild(pre);
      } else {
        appendSegs(body, res.segs);
      }
      var controls = make("div", "cite-list-controls");
      var loadBtn = make("button", "cite-btn cite-btn--small", "Edit");
      loadBtn.type = "button";
      loadBtn.addEventListener("click", function () { writeForm(entry.item); flashStatus("Loaded into editor."); });
      var rmBtn = make("button", "cite-btn cite-btn--small cite-btn--danger", "Remove");
      rmBtn.type = "button";
      rmBtn.addEventListener("click", function () {
        state.refList.splice(entry.idx, 1);
        saveRefList();
        renderRefList();
      });
      controls.appendChild(loadBtn);
      controls.appendChild(rmBtn);
      li.appendChild(body);
      li.appendChild(controls);
      listEl.appendChild(li);
    });
  }

  // TSAP pages.json loader & search
  function ensurePagesLoaded() {
    if (state.pages) return Promise.resolve(state.pages);
    if (state.pagesPromise) return state.pagesPromise;
    var status = byId("cite-tsap-status");
    status.textContent = "Loading pages.json...";
    state.pagesPromise = fetch("/pages.json")
      .then(function (resp) {
        if (!resp.ok) throw new Error("HTTP " + resp.status);
        return resp.json();
      })
      .then(function (data) {
        if (!Array.isArray(data)) throw new Error("Unexpected index format");
        state.pages = data;
        var cats = {};
        data.forEach(function (p) {
          if (Array.isArray(p.categories)) p.categories.forEach(function (c) { if (c) cats[c] = true; });
        });
        var sel = byId("cite-tsap-category");
        Object.keys(cats).sort().forEach(function (c) {
          var opt = make("option", "", c);
          opt.value = c;
          sel.appendChild(opt);
        });
        status.textContent = "Loaded " + data.length + " indexed pages. Start typing to search.";
        renderTsapSearch();
        return data;
      })
      .catch(function (err) {
        state.pagesPromise = null;
        status.textContent = "Could not load pages.json (" + (err.message || "error") + "). You can still use ISBN/DOI lookup or manual entry.";
        return null;
      });
    return state.pagesPromise;
  }

  function inferTsapType(page) {
    var cats = Array.isArray(page.categories) ? page.categories.join(" ").toLowerCase() : "";
    var path = String(page.source_path || "").toLowerCase();
    if (/books?\b/.test(cats) || /publications\/books/.test(path)) return "book";
    if (/report|policy|white paper/.test(cats)) return "report";
    return "web";
  }

  function applyTsapPage(page) {
    var authors = "";
    if (Array.isArray(page.authors)) authors = page.authors.join("\n");
    else if (typeof page.authors === "string") authors = page.authors;
    var chosenDate = page.date || page.created || "";
    writeForm({
      type: inferTsapType(page),
      title: page.title || "",
      authorsRaw: authors,
      editorsRaw: "",
      container: SITE_NAME,
      publisher: SITE_NAME,
      location: "",
      date: chosenDate,
      accessDate: todayIso(),
      edition: "",
      language: "",
      volume: "",
      issue: "",
      pages: "",
      pageId: page.page_id || "",
      url: page.permalink || "",
      doi: "",
      isbn: "",
      archiveUrl: "",
      archiveDate: "",
      note: page.source ? "Original source: " + page.source : ""
    });
    var note = "Loaded \"" + (page.title || "page") + "\"";
    if (!page.date && page.created) note += " (used page creation date " + page.created + ")";
    if (!authors) note += " — author missing in index, add if known.";
    byId("cite-tsap-status").textContent = note;
    byId("cite-editor").scrollIntoView({ behavior: "smooth", block: "nearest" });
  }

  function renderTsapSearch() {
    var list = byId("cite-tsap-results");
    var status = byId("cite-tsap-status");
    list.replaceChildren();
    if (!state.pages) return;
    var q = byId("cite-tsap-search").value.trim().toLowerCase();
    var cat = byId("cite-tsap-category").value;
    if (!q && !cat) {
      status.textContent = state.pages.length + " pages indexed. Type a keyword or pick a category.";
      return;
    }
    var matches = state.pages.filter(function (p) {
      if (cat && !(Array.isArray(p.categories) && p.categories.indexOf(cat) !== -1)) return false;
      if (!q) return true;
      var hay = [
        p.title,
        p.description,
        Array.isArray(p.authors) ? p.authors.join(" ") : p.authors,
        p.source,
        Array.isArray(p.categories) ? p.categories.join(" ") : "",
        p.source_path
      ].filter(Boolean).join(" ").toLowerCase();
      return hay.indexOf(q) !== -1;
    });
    status.textContent = matches.length + " matching page" + (matches.length === 1 ? "" : "s") + (matches.length > 20 ? " (showing first 20)." : ".");
    matches.slice(0, 20).forEach(function (p) {
      var li = make("li", "cite-result-item");
      var btn = make("button", "cite-result-btn");
      btn.type = "button";
      btn.appendChild(make("span", "cite-result-title", p.title || p.source_path));
      var meta = [p.date || p.created || "", p.source_path || ""].filter(Boolean).join(" · ");
      if (meta) btn.appendChild(make("span", "cite-result-meta", meta));
      btn.addEventListener("click", function () { applyTsapPage(p); });
      li.appendChild(btn);
      list.appendChild(li);
    });
  }

  // ISBN (Open Library) & DOI (Crossref) lookup
  async function lookupByIsbn(isbn) {
    var status = byId("cite-lookup-status");
    status.textContent = "Looking up ISBN " + isbn + " on Open Library...";
    var resp = await fetch("https://openlibrary.org/api/books?bibkeys=" + encodeURIComponent("ISBN:" + isbn) + "&format=json&jscmd=data");
    if (!resp.ok) throw new Error("Open Library returned HTTP " + resp.status);
    var data = await resp.json();
    var rec = data["ISBN:" + isbn];
    if (!rec) { status.textContent = "No matching record found on Open Library for ISBN " + isbn + "."; return; }
    var authors = Array.isArray(rec.authors) ? rec.authors.map(function (a) { return a.name || ""; }).filter(Boolean).join("\n") : "";
    var pub = Array.isArray(rec.publishers) && rec.publishers.length ? rec.publishers.map(function (p) { return typeof p === "string" ? p : p.name; }).filter(Boolean).join("; ") : "";
    var loc = Array.isArray(rec.publish_places) && rec.publish_places.length ? (typeof rec.publish_places[0] === "string" ? rec.publish_places[0] : rec.publish_places[0].name || "") : "";
    writeForm({
      type: "book",
      title: rec.title ? (rec.subtitle ? rec.title + ": " + rec.subtitle : rec.title) : "",
      authorsRaw: authors,
      editorsRaw: "",
      container: "",
      publisher: pub,
      location: loc,
      date: rec.publish_date || "",
      accessDate: todayIso(),
      edition: rec.edition_name || "",
      language: "",
      volume: "",
      issue: "",
      pages: "",
      pageId: "",
      url: rec.url || "",
      doi: "",
      isbn: isbn,
      archiveUrl: "",
      archiveDate: "",
      note: rec.number_of_pages ? String(rec.number_of_pages) + " pp." : ""
    });
    status.textContent = "Loaded book metadata from Open Library. Review and adjust any fields below.";
  }

  async function lookupByDoi(doi) {
    var status = byId("cite-lookup-status");
    status.textContent = "Looking up DOI " + doi + " on Crossref...";
    var resp = await fetch("https://api.crossref.org/works/" + encodeURIComponent(doi));
    if (resp.status === 404) { status.textContent = "No Crossref record found for DOI " + doi + "."; return; }
    if (!resp.ok) throw new Error("Crossref returned HTTP " + resp.status);
    var json = await resp.json();
    var m = json.message || {};
    var authors = Array.isArray(m.author) ? m.author.map(function (a) {
      if (a.name) return a.name;
      return [a.family, a.given].filter(Boolean).join(", ");
    }).filter(Boolean).join("\n") : "";
    var editors = Array.isArray(m.editor) ? m.editor.map(function (a) {
      if (a.name) return a.name;
      return [a.family, a.given].filter(Boolean).join(", ");
    }).filter(Boolean).join("\n") : "";
    var dpArr = (m.published && m.published["date-parts"] && m.published["date-parts"][0]) ||
                (m["published-print"] && m["published-print"]["date-parts"] && m["published-print"]["date-parts"][0]) ||
                (m["published-online"] && m["published-online"]["date-parts"] && m["published-online"]["date-parts"][0]) ||
                (m.issued && m.issued["date-parts"] && m.issued["date-parts"][0]) || [];
    var dateStr = dpArr.length ? dpArr.map(function (n, idx) { return idx === 0 ? String(n) : String(n).padStart(2, "0"); }).join("-") : "";
    var cType = m.type === "book" || m.type === "monograph" || m.type === "edited-book" ? "book"
      : m.type === "journal-article" ? "journal"
      : m.type === "proceedings-article" ? "paper"
      : m.type === "report" ? "report"
      : "web";
    writeForm({
      type: cType,
      title: Array.isArray(m.title) ? m.title[0] || "" : (m.title || ""),
      authorsRaw: authors,
      editorsRaw: editors,
      container: Array.isArray(m["container-title"]) ? m["container-title"][0] || "" : "",
      publisher: m.publisher || "",
      location: m["publisher-location"] || "",
      date: dateStr,
      accessDate: todayIso(),
      edition: "",
      language: m.language || "",
      volume: m.volume || "",
      issue: m.issue || "",
      pages: m.page || "",
      pageId: "",
      url: m.URL || "",
      doi: m.DOI || doi,
      isbn: Array.isArray(m.ISBN) && m.ISBN.length ? m.ISBN[0] : "",
      archiveUrl: "",
      archiveDate: "",
      note: ""
    });
    status.textContent = "Loaded metadata from Crossref. Check authors, title capitalisation, and pages before publishing.";
  }

  // Tabs helper
  function switchTab(name) {
    document.querySelectorAll(".cite-tab").forEach(function (t) {
      var active = t.getAttribute("data-tab") === name;
      t.classList.toggle("is-active", active);
      t.setAttribute("aria-selected", active ? "true" : "false");
      t.setAttribute("tabindex", active ? "0" : "-1");
    });
    ["tsap", "lookup", "manual"].forEach(function (p) {
      byId("cite-panel-" + p).hidden = (p !== name);
    });
    if (name === "tsap") ensurePagesLoaded();
  }

  // Wire events
  document.querySelectorAll(".cite-tab").forEach(function (tab, index, all) {
    tab.addEventListener("click", function () { switchTab(tab.getAttribute("data-tab")); });
    tab.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
        var next = all[(index + (e.key === "ArrowRight" ? 1 : all.length - 1)) % all.length];
        next.focus();
        switchTab(next.getAttribute("data-tab"));
      }
    });
  });

  document.querySelectorAll(".cite-pill").forEach(function (pill) {
    pill.addEventListener("click", function () {
      state.activeFormat = pill.getAttribute("data-fmt");
      document.querySelectorAll(".cite-pill").forEach(function (p) {
        var active = p === pill;
        p.classList.toggle("is-active", active);
        p.setAttribute("aria-selected", active ? "true" : "false");
      });
      renderAll();
    });
  });

  var searchTimer;
  byId("cite-tsap-search").addEventListener("input", function () {
    window.clearTimeout(searchTimer);
    searchTimer = window.setTimeout(renderTsapSearch, 120);
  });
  byId("cite-tsap-category").addEventListener("change", renderTsapSearch);

  byId("cite-lookup-form").addEventListener("submit", async function (e) {
    e.preventDefault();
    var raw = byId("cite-lookup-input").value.trim();
    var status = byId("cite-lookup-status");
    var btn = byId("cite-lookup-submit");
    if (!raw) { status.textContent = "Please enter an ISBN or DOI."; byId("cite-lookup-input").focus(); return; }
    btn.disabled = true;
    btn.textContent = "Looking up...";
    try {
      var isbnCandidate = cleanIsbn(raw);
      if (validIsbn10(isbnCandidate) || validIsbn13(isbnCandidate)) {
        await lookupByIsbn(isbnCandidate);
      } else if (/10\.\d{4,9}\/\S+/i.test(raw)) {
        await lookupByDoi(cleanDoi(raw));
      } else {
        status.textContent = "Not recognised as a valid ISBN-10, ISBN-13, or DOI (DOIs start with 10.).";
      }
    } catch (err) {
      status.textContent = "Lookup failed: " + (err.message || "please try again later.");
    } finally {
      btn.disabled = false;
      btn.textContent = "Look up";
    }
  });

  byId("cite-editor").addEventListener("input", renderAll);
  byId("cite-editor").addEventListener("change", renderAll);
  byId("cite-all-disclosure").addEventListener("toggle", function () {
    if (this.open) renderAllFormats(readForm());
  });

  byId("cite-copy-plain-btn").addEventListener("click", function () {
    copyText(buildCitation(readForm(), state.activeFormat).plain, FORMAT_LABELS[state.activeFormat] + " citation copied.");
  });
  byId("cite-copy-md-btn").addEventListener("click", function () {
    copyText(buildCitation(readForm(), state.activeFormat).md, "Markdown citation copied.");
  });
  byId("cite-copy-intext-btn").addEventListener("click", function () {
    copyText(byId("cite-intext-val").textContent, "In-text citation copied.");
  });
  byId("cite-download-single-btn").addEventListener("click", function () {
    var d = readForm();
    var out = buildCitation(d, state.activeFormat).plain;
    if (!out) return;
    var ext = state.activeFormat === "bibtex" ? "bib" : "ris";
    downloadFile(out + "\n", "citation." + ext, "text/plain;charset=utf-8");
    flashStatus("Downloaded citation." + ext);
  });

  byId("cite-reset-btn").addEventListener("click", function () {
    writeForm({ type: "web", accessDate: todayIso() });
    flashStatus("Cleared source details.");
  });

  byId("cite-copy-link-btn").addEventListener("click", function () {
    var d = readForm();
    var params = new URLSearchParams();
    if (d.doi) params.set("doi", d.doi);
    else if (d.isbn) params.set("isbn", cleanIsbn(d.isbn));
    else if (d.url && toRootRelativeIfTsap(d.url).indexOf("/") === 0) params.set("page", toRootRelativeIfTsap(d.url));
    else {
      if (d.type) params.set("type", d.type);
      if (d.title) params.set("title", d.title);
      if (d.authorsRaw) params.set("authors", d.authorsRaw);
      if (d.container) params.set("container", d.container);
      if (d.date) params.set("date", d.date);
      if (d.url) params.set("url", d.url);
    }
    var shareUrl = window.location.origin + window.location.pathname + "?" + params.toString();
    copyText(shareUrl, "Shareable link copied.");
  });

  byId("cite-add-list-btn").addEventListener("click", function () {
    var d = readForm();
    if (!d.title && !d.authorsRaw && !d.url && !d.doi && !d.isbn) {
      flashStatus("Enter source details before adding to the reference list.");
      return;
    }
    state.refList.push(d);
    saveRefList();
    renderRefList();
    flashStatus("Added to reference list.");
  });

  byId("cite-list-format").addEventListener("change", renderRefList);
  function serializeRefList(fmt) {
    var sorted = state.refList.slice().sort(function (a, b) { return sortKey(a).localeCompare(sortKey(b)); });
    if (fmt === "csljson") return JSON.stringify(sorted.map(buildCslJson), null, 2);
    var sep = (fmt === "bibtex" || fmt === "ris") ? "\n\n" : "\n";
    return sorted.map(function (item) { return buildCitation(item, fmt).plain; }).join(sep);
  }
  byId("cite-list-copy-btn").addEventListener("click", function () {
    if (!state.refList.length) { flashStatus("Reference list is empty."); return; }
    var fmt = byId("cite-list-format").value || "apa";
    copyText(serializeRefList(fmt), "Copied " + state.refList.length + " references.");
  });
  byId("cite-list-export-btn").addEventListener("click", function () {
    if (!state.refList.length) { flashStatus("Reference list is empty."); return; }
    var fmt = byId("cite-list-format").value || "apa";
    var text = serializeRefList(fmt) + "\n";
    var ext = fmt === "bibtex" ? "bib" : fmt === "ris" ? "ris" : fmt === "csljson" ? "json" : fmt === "markdown" ? "md" : "txt";
    var mime = fmt === "csljson" ? "application/json;charset=utf-8" : "text/plain;charset=utf-8";
    downloadFile(text, "tsap-references." + ext, mime);
    flashStatus("Exported tsap-references." + ext);
  });
  byId("cite-list-clear-btn").addEventListener("click", function () {
    if (!state.refList.length) return;
    if (!window.confirm("Remove all saved references from this browser?")) return;
    state.refList = [];
    saveRefList();
    renderRefList();
    flashStatus("Reference list cleared.");
  });

  // Init
  byId("f-access-date").value = todayIso();
  loadRefList();
  ensurePagesLoaded();
  renderAll();

  // Support shareable query params (?page=, ?isbn=, ?doi=, or manual fields)
  var params = new URLSearchParams(window.location.search);
  var qDoi = params.get("doi");
  var qIsbn = params.get("isbn");
  var qPage = params.get("page");
  if (qDoi) {
    switchTab("lookup");
    byId("cite-lookup-input").value = qDoi;
    byId("cite-lookup-form").dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
  } else if (qIsbn) {
    switchTab("lookup");
    byId("cite-lookup-input").value = qIsbn;
    byId("cite-lookup-form").dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
  } else if (qPage) {
    ensurePagesLoaded().then(function () {
      if (!state.pages) return;
      var target = toRootRelativeIfTsap(qPage).toLowerCase();
      var found = state.pages.find(function (p) {
        return toRootRelativeIfTsap(p.permalink).toLowerCase() === target;
      });
      if (found) applyTsapPage(found);
    });
  } else if (params.get("title") || params.get("url") || params.get("authors")) {
    switchTab("manual");
    writeForm({
      type: params.get("type") || "web",
      title: params.get("title") || "",
      authorsRaw: params.get("authors") || "",
      container: params.get("container") || "",
      date: params.get("date") || "",
      url: params.get("url") || "",
      accessDate: todayIso()
    });
  }
})();
</script>

<style>
  .cite-sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    border: 0;
  }

  .cite-sr-only a {
    display: none;
  }

  .cite-tool [hidden] {
    display: none !important;
  }

  .cite-tool {
    margin: 1.5rem 0 2rem;
    padding: 1rem;
    border: 1px solid var(--border-sub, #d8dee4);
    border-radius: 12px;
    background: var(--bg-surface, #ffffff);
    color: var(--text-main, #1a1a1a);
  }

  .cite-tabs {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 0.45rem;
    margin-bottom: 1rem;
    padding: 0.3rem;
    border-radius: 10px;
    background: #eef3f8;
  }

  .cite-tab {
    appearance: none;
    border: 0;
    border-radius: 8px;
    padding: 0.6rem 0.5rem;
    background: transparent;
    color: #1f3b5c;
    font: inherit;
    font-size: 0.92rem;
    font-weight: 600;
    cursor: pointer;
    transition: background-color 0.15s ease, color 0.15s ease;
  }

  .cite-tab.is-active {
    background: #0a2e57;
    color: #ffffff;
  }

  .cite-panel {
    margin-bottom: 1.25rem;
    padding-bottom: 1.25rem;
    border-bottom: 1px solid var(--border-main, #eaecef);
  }

  .cite-help {
    margin: 0 0 0.75rem;
    font-size: 0.92rem;
    color: var(--text-muted, #555555);
  }

  .cite-search-row,
  .cite-input-row {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 0.75rem;
    align-items: end;
  }

  .cite-field {
    min-width: 0;
    display: flex;
    flex-direction: column;
    gap: 0.3rem;
  }

  .cite-field label {
    font-size: 0.88rem;
    font-weight: 650;
    color: var(--text-heading, #0a2e57);
  }

  .cite-label-hint {
    font-weight: 400;
    color: var(--text-muted, #555555);
    font-size: 0.8rem;
  }

  .cite-field input,
  .cite-field select,
  .cite-field textarea,
  .cite-list-select {
    width: 100%;
    box-sizing: border-box;
    padding: 0.62rem 0.72rem;
    border: 1px solid #9aa5b1;
    border-radius: 8px;
    font: inherit;
    font-size: 0.95rem;
    background: #ffffff;
    color: #1a1a1a;
  }

  .cite-field textarea {
    resize: vertical;
  }

  .cite-list-select {
    width: auto;
    padding: 0.45rem 0.6rem;
    font-size: 0.88rem;
  }

  .cite-status {
    margin-top: 0.65rem;
    font-size: 0.9rem;
    font-weight: 600;
    color: var(--text-muted, #555555);
  }

  .cite-results {
    list-style: none;
    margin: 0.65rem 0 0;
    padding: 0;
    max-height: 290px;
    overflow-y: auto;
    border: 1px solid var(--border-main, #eaecef);
    border-radius: 8px;
  }

  .cite-results:empty {
    display: none;
  }

  .cite-result-item + .cite-result-item {
    border-top: 1px solid var(--border-main, #eaecef);
  }

  .cite-result-btn {
    width: 100%;
    text-align: left;
    padding: 0.65rem 0.8rem;
    border: 0;
    background: transparent;
    color: inherit;
    font: inherit;
    cursor: pointer;
    display: flex;
    flex-direction: column;
    gap: 0.15rem;
  }

  .cite-result-btn:hover {
    background: #eef4fb;
  }

  .cite-result-title {
    font-weight: 650;
    color: #0a2e57;
  }

  .cite-result-meta {
    font-size: 0.82rem;
    color: var(--text-muted, #555555);
    overflow-wrap: anywhere;
  }

  .cite-editor {
    margin-bottom: 1.25rem;
  }

  .cite-editor-head,
  .cite-outputs-head {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.65rem;
    margin-bottom: 0.85rem;
  }

  .cite-editor-head h3,
  .cite-outputs-head h3 {
    margin: 0;
    font-size: 1.15rem;
    color: var(--text-heading, #0a2e57);
  }

  .cite-editor-actions,
  .cite-outputs-actions,
  .cite-preview-buttons,
  .cite-list-controls {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    align-items: center;
  }

  .cite-grid {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 0.75rem;
    margin-bottom: 0.75rem;
  }

  .cite-btn {
    appearance: none;
    border: 1px solid transparent;
    border-radius: 8px;
    padding: 0.55rem 0.95rem;
    font: inherit;
    font-size: 0.9rem;
    font-weight: 600;
    cursor: pointer;
    transition: background-color 0.15s ease, border-color 0.15s ease;
  }

  .cite-btn--primary {
    background: #0a2e57;
    color: #ffffff;
  }

  .cite-btn--primary:hover {
    background: #14487f;
  }

  .cite-btn--primary:disabled {
    opacity: 0.7;
    cursor: wait;
  }

  .cite-btn--ghost {
    background: transparent;
    border-color: #9aa5b1;
    color: #0a2e57;
  }

  .cite-btn--ghost:hover {
    background: #eef4fb;
  }

  .cite-btn--danger {
    background: transparent;
    border-color: #b42318;
    color: #912018;
  }

  .cite-btn--danger:hover {
    background: #fff1f0;
  }

  .cite-btn--small {
    padding: 0.3rem 0.65rem;
    font-size: 0.82rem;
    border-color: #9aa5b1;
    background: transparent;
    color: #0a2e57;
  }

  .cite-btn--small.cite-btn--danger {
    border-color: #b42318;
    color: #912018;
  }

  .cite-disclosure {
    margin: 0.75rem 0 0;
    border: 1px solid var(--border-main, #eaecef);
    border-radius: 8px;
    padding: 0.55rem 0.8rem;
  }

  .cite-disclosure summary {
    cursor: pointer;
    font-weight: 650;
    font-size: 0.92rem;
    color: var(--text-heading, #0a2e57);
  }

  .cite-disclosure-body {
    margin-top: 0.75rem;
  }

  .cite-hints {
    margin: 0.5rem 0 1.25rem;
    padding: 0.7rem 0.9rem;
    border-left: 4px solid #b45309;
    border-radius: 0 8px 8px 0;
    background: #fffbeb;
    color: #78350f;
    font-size: 0.9rem;
  }

  .cite-outputs {
    padding-top: 1rem;
    border-top: 1px solid var(--border-main, #eaecef);
    margin-bottom: 1.5rem;
  }

  .cite-format-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
    margin-bottom: 0.85rem;
  }

  .cite-pill {
    appearance: none;
    border: 1px solid #cbd5e1;
    border-radius: 999px;
    padding: 0.4rem 0.8rem;
    background: #f8fafc;
    color: #1f3b5c;
    font: inherit;
    font-size: 0.85rem;
    font-weight: 600;
    cursor: pointer;
  }

  .cite-pill.is-active {
    background: #0a2e57;
    border-color: #0a2e57;
    color: #ffffff;
  }

  .cite-preview-card {
    padding: 1rem;
    border: 1px solid var(--border-sub, #d8dee4);
    border-left: 4px solid #0a2e57;
    border-radius: 10px;
    background: #f8fafc;
  }

  .cite-preview-meta {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.55rem;
  }

  .cite-preview-label {
    font-size: 0.82rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: #0a2e57;
  }

  .cite-action-status {
    font-size: 0.84rem;
    font-weight: 600;
    color: #17603c;
  }

  .cite-preview-box {
    margin-bottom: 0.75rem;
    line-height: 1.65;
    overflow-wrap: anywhere;
  }

  .cite-intext-row {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.85rem;
    padding-top: 0.65rem;
    border-top: 1px dashed #cbd5e1;
  }

  .cite-intext-label {
    font-size: 0.84rem;
    font-weight: 650;
    color: var(--text-muted, #555555);
  }

  .cite-intext-val {
    padding: 0.2rem 0.5rem;
    border-radius: 6px;
    background: #eef2f6;
    color: #111827;
    font-size: 0.88rem;
  }

  .cite-code {
    margin: 0;
    padding: 0.75rem;
    border-radius: 8px;
    background: #eef2f6;
    color: #111827;
    font-size: 0.86rem;
    overflow-x: auto;
    white-space: pre-wrap;
    word-break: break-word;
  }

  .cite-all-formats {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 0.7rem;
    margin-top: 0.75rem;
  }

  .cite-mini-card {
    padding: 0.75rem;
    border: 1px solid var(--border-main, #eaecef);
    border-radius: 8px;
    background: #ffffff;
  }

  .cite-mini-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.35rem;
  }

  .cite-mini-body {
    margin: 0;
    font-size: 0.92rem;
    line-height: 1.55;
    overflow-wrap: anywhere;
  }

  .cite-mini-intext {
    margin: 0.45rem 0 0;
    font-size: 0.85rem;
    overflow-wrap: anywhere;
  }

  .cite-list-section {
    padding-top: 1rem;
    border-top: 1px solid var(--border-main, #eaecef);
  }

  .cite-empty {
    padding: 0.9rem;
    border: 1px dashed #cbd5e1;
    border-radius: 8px;
    font-size: 0.92rem;
    color: var(--text-muted, #555555);
  }

  .cite-list-items {
    margin: 0.5rem 0 0;
    padding-left: 1.3rem;
  }

  .cite-list-item {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: flex-start;
    gap: 0.65rem;
    padding: 0.7rem 0;
    border-bottom: 1px solid var(--border-main, #eaecef);
  }

  .cite-list-body {
    flex: 1 1 280px;
    min-width: 0;
    line-height: 1.55;
    overflow-wrap: anywhere;
  }

  .cite-tool a:focus-visible,
  .cite-tool button:focus-visible,
  .cite-tool input:focus-visible,
  .cite-tool select:focus-visible,
  .cite-tool textarea:focus-visible,
  .cite-tool summary:focus-visible,
  .cite-preview-box:focus-visible {
    outline: 3px solid #e0a800;
    outline-offset: 2px;
  }

  @media (min-width: 640px) {
    .cite-tool {
      padding: 1.35rem;
    }

    .cite-search-row {
      grid-template-columns: minmax(0, 1fr) 210px;
    }

    .cite-input-row {
      grid-template-columns: minmax(0, 1fr) auto;
    }

    .cite-grid--2 {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .cite-grid--3 {
      grid-template-columns: repeat(3, minmax(0, 1fr));
    }

    .cite-grid--4 {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }

  @media (min-width: 900px) {
    .cite-grid--4 {
      grid-template-columns: repeat(4, minmax(0, 1fr));
    }
  }

  @media (prefers-reduced-motion: reduce) {
    .cite-tab,
    .cite-btn {
      transition: none;
    }
  }

  /* Dark mode (scoped per assets/css/dark-mode.css policy) */
  body.tsap-dark-mode .cite-tool {
    background: #1f2937;
    color: #e5e7eb;
    border-color: #4b5563;
  }

  body.tsap-dark-mode .cite-tabs {
    background: #111827;
  }

  body.tsap-dark-mode .cite-tab {
    color: #cbd5e1;
  }

  body.tsap-dark-mode .cite-tab.is-active {
    background: #2563eb;
    color: #ffffff;
  }

  body.tsap-dark-mode .cite-field input,
  body.tsap-dark-mode .cite-field select,
  body.tsap-dark-mode .cite-field textarea,
  body.tsap-dark-mode .cite-list-select {
    background: #111827 !important;
    color: #f9fafb !important;
    border-color: #64748b !important;
  }

  body.tsap-dark-mode .cite-result-title,
  body.tsap-dark-mode .cite-preview-label {
    color: #93c5fd;
  }

  body.tsap-dark-mode .cite-result-btn:hover {
    background: #283548;
  }

  body.tsap-dark-mode .cite-btn--primary {
    background: #2563eb;
    color: #ffffff;
  }

  body.tsap-dark-mode .cite-btn--primary:hover {
    background: #1d4ed8;
  }

  body.tsap-dark-mode .cite-btn--ghost,
  body.tsap-dark-mode .cite-btn--small {
    border-color: #64748b;
    color: #e5e7eb;
  }

  body.tsap-dark-mode .cite-btn--ghost:hover,
  body.tsap-dark-mode .cite-btn--small:hover {
    background: #334155;
  }

  body.tsap-dark-mode .cite-btn--danger,
  body.tsap-dark-mode .cite-btn--small.cite-btn--danger {
    border-color: #f87171;
    color: #fecaca;
  }

  body.tsap-dark-mode .cite-btn--danger:hover {
    background: #451a1a;
  }

  body.tsap-dark-mode .cite-hints {
    background: #3b2608;
    border-left-color: #f59e0b;
    color: #fde68a;
  }

  body.tsap-dark-mode .cite-pill {
    background: #111827;
    border-color: #4b5563;
    color: #e5e7eb;
  }

  body.tsap-dark-mode .cite-pill.is-active {
    background: #2563eb;
    border-color: #2563eb;
    color: #ffffff;
  }

  body.tsap-dark-mode .cite-preview-card {
    background: #111827;
    border-color: #4b5563;
    border-left-color: #60a5fa;
  }

  body.tsap-dark-mode .cite-action-status {
    color: #6ee7b7;
  }

  body.tsap-dark-mode .cite-code,
  body.tsap-dark-mode .cite-intext-val {
    background: #0f172a;
    color: #e2e8f0;
  }

  body.tsap-dark-mode .cite-intext-row {
    border-top-color: #374151;
  }

  body.tsap-dark-mode .cite-mini-card {
    background: #111827;
    border-color: #374151;
  }

  body.tsap-dark-mode .cite-empty {
    border-color: #4b5563;
  }
</style>
