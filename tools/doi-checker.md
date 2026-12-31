---
layout: default
title: "DOI Checker & Research Lookup"
description: "Validate DOI syntax and look up scholarly works through Crossref and OpenAlex. Search by DOI or publication title and share results using a URL."
permalink: /tools/doi-checker/
categories: [Tools]
created: 2026-12-31
---

Look up a scholarly publication using its DOI or title. The tool checks DOI syntax locally and retrieves available bibliographic metadata independently from Crossref and OpenAlex. The records may differ or be incomplete; each result is labelled with its source.

<section class="doi-tool" aria-labelledby="doi-tool-heading">
  <h2 id="doi-tool-heading">Look up a publication</h2>
  <form id="doi-form" novalidate>
    <div class="doi-input-row">
      <div class="doi-field">
        <label for="doi-input">DOI or publication title</label>
        <input id="doi-input" name="q" type="text" inputmode="url" autocomplete="off" spellcheck="false" placeholder="e.g. 10.1038/s41586-020-2649-2 or a paper title" aria-describedby="doi-help doi-status" required>
        <p class="doi-help" id="doi-help">Enter a DOI, a doi.org URL, or a publication title.</p>
      </div>
      <button class="doi-button" type="submit" id="doi-submit">Check and look up</button>
    </div>
  </form>
  <div id="doi-status" class="doi-status" role="status" aria-live="polite">Enter a DOI or title to begin.</div>
  <div id="doi-validation" class="doi-validation" hidden></div>
  <div id="doi-results" class="doi-results" hidden>
    <h2>Publication records</h2>
    <p class="doi-source-note">Each catalogue is queried independently. A DOI can be valid even when a catalogue has no record, and catalogue metadata is not necessarily complete or authoritative.</p>
    <div id="doi-records" class="doi-records"></div>
  </div>
</section>

<h2>About the lookup</h2>
<p>For a DOI, the tool checks the identifier's syntax and requests its metadata from <a href="https://www.crossref.org/documentation/retrieve-metadata/rest-api">Crossref</a> and <a href="https://help.openalex.org/api/">OpenAlex</a>. For a title, it searches both catalogues and displays a small set of likely matches. Crossref records are deposited by publishers and other registration members; OpenAlex provides a separate scholarly works index.</p>
<p>The tool does not guarantee that a DOI has been formally registered merely because its syntax looks correct. Some DOIs are registered with agencies other than Crossref, and some publications are absent from one or both catalogues. Check the DOI landing page or publisher's record when accuracy is important.</p>

<script>
(function () {
  "use strict";

  var form = document.getElementById("doi-form");
  var input = document.getElementById("doi-input");
  var submit = document.getElementById("doi-submit");
  var status = document.getElementById("doi-status");
  var validation = document.getElementById("doi-validation");
  var results = document.getElementById("doi-results");
  var records = document.getElementById("doi-records");
  var cache = Object.create(null);

  function normaliseDoi(value) {
    return String(value || "").trim()
      .replace(/^doi\s*:\s*/i, "")
      .replace(/^https?:\/\/(dx\.)?doi\.org\//i, "")
      .replace(/[\s]+/g, "");
  }

  function looksLikeDoi(value) {
    return /^10\.\d{4,9}\/\S+$/i.test(value);
  }

  function updateLookupURL(key, value) {
    var params = new URLSearchParams(window.location.search);
    params.delete("doi");
    params.delete("q");
    params.set(key, value);
    var query = params.toString();
    var newURL = window.location.pathname + (query ? "?" + query : "") + window.location.hash;
    window.history.replaceState(null, "", newURL);
  }

  function make(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null && text !== "") node.textContent = String(text);
    return node;
  }

  function addField(list, label, value) {
    if (value === undefined || value === null || value === "") return;
    if (Array.isArray(value)) {
      value = value.map(function (item) {
        if (item && typeof item === "object") {
          return item.name || item.display_name || [item.given, item.family].filter(Boolean).join(" ") || "";
        }
        return item;
      }).filter(Boolean).join("; ");
    } else if (typeof value === "object") {
      value = value.name || value.display_name || "";
    }
    if (!value) return;
    var row = make("div", "doi-detail");
    row.appendChild(make("dt", "", label));
    row.appendChild(make("dd", "", value));
    list.appendChild(row);
  }

  function safeLink(url, label) {
    if (!url || !/^https:\/\//i.test(url)) return null;
    var link = make("a", "", label);
    link.href = url;
    link.rel = "noopener noreferrer";
    return link;
  }

  function crossrefAuthors(authors) {
    return (authors || []).map(function (author) {
      return [author.given, author.family].filter(Boolean).join(" ") || author.name || "";
    }).filter(Boolean);
  }

  function openAlexAuthors(authorships) {
    return (authorships || []).map(function (item) {
      return item.author && item.author.display_name || "";
    }).filter(Boolean);
  }

  function crossrefDate(item) {
    var date = item && (item["published-print"] || item["published-online"] || item.created || item.issued);
    var parts = date && date["date-parts"] && date["date-parts"][0];
    return parts ? parts.join("-") : "";
  }

  function renderRecord(source, data, kind) {
    var card = make("article", "doi-record");
    card.appendChild(make("h3", "", source));
    if (!data) {
      card.appendChild(make("p", "doi-no-record", "No matching record was found in this source."));
      return card;
    }

    var details = make("dl", "doi-details");
    var title = kind === "crossref" ? (data.title || [])[0] : data.title;
    var authors = kind === "crossref" ? crossrefAuthors(data.author) : openAlexAuthors(data.authorships);
    var publisher = kind === "crossref" ? data.publisher : data.primary_location && data.primary_location.source && data.primary_location.source.display_name;
    var published = kind === "crossref" ? crossrefDate(data) : data.publication_date || data.publication_year;
    var journal = kind === "crossref" ? (data["container-title"] || [])[0] : data.primary_location && data.primary_location.source && data.primary_location.source.display_name;
    var doi = kind === "crossref" ? data.DOI : data.doi;
    var url = kind === "crossref" ? data.URL : (data.id || (doi ? "https://doi.org/" + doi.replace(/^https?:\/\/(dx\.)?doi\.org\//i, "") : ""));
    addField(details, "Title", title);
    addField(details, "Authors", authors);
    addField(details, "Published", published);
    addField(details, "Journal / source", journal);
    if (kind === "crossref") {
      addField(details, "Publisher", publisher);
      addField(details, "Volume", data.volume);
      addField(details, "Issue", data.issue);
      addField(details, "Pages", data.page);
      addField(details, "Type", data.type);
      addField(details, "ISSN", data.ISSN);
      addField(details, "Abstract", data.abstract ? data.abstract.replace(/<[^>]*>/g, " ").replace(/\s+/g, " ").trim() : "");
    } else {
      addField(details, "Type", data.type);
      addField(details, "Publication year", data.publication_year);
      addField(details, "Cited by", data.cited_by_count);
      addField(details, "Open access", data.open_access && data.open_access.is_oa ? "Yes" : data.open_access ? "No" : "");
      addField(details, "Open access URL", data.open_access && data.open_access.oa_url);
    }
    addField(details, "DOI", doi);
    card.appendChild(details);
    var link = safeLink(url, "View source record");
    if (link) card.appendChild(link);
    if (kind === "openalex" && data.primary_location && data.primary_location.landing_page_url) {
      var landing = safeLink(data.primary_location.landing_page_url, "View publication landing page");
      if (landing) card.appendChild(landing);
    }
    return card;
  }

  function crossrefEndpoint(doi) {
    return "https://api.crossref.org/works/" + encodeURIComponent(doi);
  }

  async function fetchJson(url) {
    var response = await fetch(url, { headers: { "Accept": "application/json" } });
    if (response.status === 429) {
      var error = new Error("The source is temporarily rate-limiting requests (HTTP 429). Please try again later.");
      error.status = 429;
      throw error;
    }
    if (!response.ok) {
      var failure = new Error("The source returned HTTP " + response.status + ".");
      failure.status = response.status;
      throw failure;
    }
    return response.json();
  }

  async function lookupCrossrefDoi(doi) {
    var key = "crossref-doi:" + doi.toLowerCase();
    if (Object.prototype.hasOwnProperty.call(cache, key)) return cache[key];
    var json = await fetchJson(crossrefEndpoint(doi));
    cache[key] = json.message || null;
    return cache[key];
  }

  async function lookupOpenAlexDoi(doi) {
    var key = "openalex-doi:" + doi.toLowerCase();
    if (Object.prototype.hasOwnProperty.call(cache, key)) return cache[key];
    var params = new URLSearchParams();
    params.set("filter", "doi:https://doi.org/" + doi);
    params.set("per-page", "1");
    var json = await fetchJson("https://api.openalex.org/works?" + params.toString());
    cache[key] = json.results && json.results[0] || null;
    return cache[key];
  }

  async function lookupCrossrefTitle(query) {
    var key = "crossref-title:" + query.toLowerCase();
    if (Object.prototype.hasOwnProperty.call(cache, key)) return cache[key];
    var params = new URLSearchParams();
    params.set("query.bibliographic", query);
    params.set("rows", "5");
    var json = await fetchJson("https://api.crossref.org/works?" + params.toString());
    cache[key] = json.message && json.message.items || [];
    return cache[key];
  }

  async function lookupOpenAlexTitle(query) {
    var key = "openalex-title:" + query.toLowerCase();
    if (Object.prototype.hasOwnProperty.call(cache, key)) return cache[key];
    var params = new URLSearchParams();
    params.set("search", query);
    params.set("per-page", "5");
    var json = await fetchJson("https://api.openalex.org/works?" + params.toString());
    cache[key] = json.results || [];
    return cache[key];
  }

  function showError(source, error) {
    var card = make("article", "doi-record");
    card.appendChild(make("h3", "", source));
    card.appendChild(make("p", "doi-error", error && error.message || "The lookup could not be completed. Please try again later."));
    records.appendChild(card);
  }

  async function runLookup(rawValue, updateUrl) {
    var value = String(rawValue || "").trim();
    validation.hidden = true;
    results.hidden = true;
    records.replaceChildren();

    if (!value) {
      status.textContent = "Enter a DOI or publication title.";
      input.focus();
      return;
    }

    var doi = normaliseDoi(value);
    var isDoi = looksLikeDoi(doi);
    if (/^(doi\s*:|https?:\/\/([^/]+\.)?doi\.org\/)/i.test(value) && !isDoi) {
      status.textContent = "This does not look like a complete DOI. Check the identifier and try again.";
      validation.hidden = false;
      validation.className = "doi-validation doi-validation--error";
      validation.textContent = "A DOI normally begins with 10., followed by a registrant code, a slash and a suffix.";
      return;
    }

    if (updateUrl) updateLookupURL(isDoi ? "doi" : "q", isDoi ? doi : value);
    if (isDoi) {
      validation.hidden = false;
      validation.className = "doi-validation doi-validation--success";
      validation.textContent = "DOI syntax looks valid. This checks the format only; it does not confirm registration.";
    }

    status.textContent = "Looking up publication details…";
    submit.disabled = true;
    submit.textContent = "Looking up…";

    var sources = [
      { name: "Crossref", lookup: isDoi ? function () { return lookupCrossrefDoi(doi); } : function () { return lookupCrossrefTitle(value); }, kind: "crossref" },
      { name: "OpenAlex", lookup: isDoi ? function () { return lookupOpenAlexDoi(doi); } : function () { return lookupOpenAlexTitle(value); }, kind: "openalex" }
    ];

    for (var i = 0; i < sources.length; i++) {
      try {
        var data = await sources[i].lookup();
        if (Array.isArray(data)) {
          if (!data.length) {
            records.appendChild(renderRecord(sources[i].name, null, sources[i].kind));
          } else {
            data.forEach(function (item, index) {
              var card = renderRecord(sources[i].name + " – match " + (index + 1), item, sources[i].kind);
              records.appendChild(card);
            });
          }
        } else {
          records.appendChild(renderRecord(sources[i].name, data, sources[i].kind));
        }
      } catch (error) {
        showError(sources[i].name, error);
      }
    }

    results.hidden = false;
    status.textContent = "Lookup finished. Review the records and source messages below.";
    submit.disabled = false;
    submit.textContent = "Check and look up";
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    runLookup(input.value, true);
  });

  var params = new URLSearchParams(window.location.search);
  var sharedDoi = params.get("doi");
  var sharedQuery = params.get("q");
  if (sharedDoi || sharedQuery) {
    input.value = sharedDoi || sharedQuery;
    runLookup(input.value, false);
  }
})();
</script>

<style>
  .doi-tool {
    margin: 1.25rem 0 2rem;
    padding: 1.25rem;
    border: 1px solid var(--border-sub, #d8dee4);
    border-radius: 12px;
    background: var(--bg-surface, #fff);
    color: var(--text-main, #1a1a1a);
  }
  .doi-tool h2 { margin-top: 0; }
  .doi-input-row {
    display: grid;
    grid-template-columns: minmax(0, 1fr) auto;
    align-items: end;
    gap: 0.85rem;
  }
  .doi-field { min-width: 0; }
  .doi-field label { display: block; font-weight: 650; margin-bottom: 0.35rem; }
  .doi-field input {
    box-sizing: border-box;
    width: 100%;
    min-height: 2.9rem;
    padding: 0.65rem 0.75rem;
    border: 1px solid var(--border-hover, #b6c2d2);
    border-radius: 6px;
    background: var(--bg-surface, #fff);
    color: var(--text-main, #1a1a1a);
    font: inherit;
  }
  .doi-help, .doi-source-note { color: var(--text-muted, #444); font-size: 0.93rem; }
  .doi-help { margin: 0.3rem 0 0; }
  .doi-button {
    min-height: 2.9rem;
    padding: 0.65rem 1rem;
    border: 1px solid #184c99;
    border-radius: 6px;
    background: #1f5fbf;
    color: #fff;
    font: inherit;
    font-weight: 650;
    cursor: pointer;
  }
  .doi-button:hover { background: #184c99; }
  .doi-button:disabled { opacity: 0.65; cursor: wait; }
  .doi-status { margin-top: 1rem; font-weight: 600; }
  .doi-validation { margin-top: 0.8rem; padding: 0.85rem 1rem; border: 1px solid; border-radius: 8px; }
  .doi-validation--success { border-color: #26734d; background: #edf8f1; color: #174b32; }
  .doi-validation--error { border-color: #b42318; background: #fff1f0; color: #7a271a; }
  .doi-results { margin-top: 1.5rem; }
  .doi-records { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; }
  .doi-record { min-width: 0; padding: 1rem; border: 1px solid var(--border-sub, #d8dee4); border-radius: 8px; overflow-wrap: anywhere; }
  .doi-record h3 { margin: 0 0 0.75rem; }
  .doi-details { margin: 0; }
  .doi-detail { display: grid; grid-template-columns: minmax(6rem, 0.75fr) minmax(0, 1.5fr); gap: 0.5rem; padding: 0.35rem 0; border-bottom: 1px solid var(--border-main, #eaecef); }
  .doi-detail dt { font-weight: 650; }
  .doi-detail dd { margin: 0; }
  .doi-record a { display: inline-block; margin: 0.8rem 0.8rem 0 0; font-weight: 650; }
  .doi-no-record { margin-bottom: 0; }
  .doi-error { margin-bottom: 0; color: #a12622; }
  .doi-tool a:focus-visible, .doi-tool input:focus-visible, .doi-tool button:focus-visible { outline: 3px solid #e0a800; outline-offset: 3px; }
  body.tsap-dark-mode .doi-tool { background: #1f2937; color: #e5e7eb; border-color: #4b5563; }
  body.tsap-dark-mode .doi-field input { background: #111827; color: #f9fafb; border-color: #64748b; }
  body.tsap-dark-mode .doi-help, body.tsap-dark-mode .doi-source-note { color: #cbd5e1; }
  body.tsap-dark-mode .doi-validation--success { background: #123a2a; color: #d1fae5; border-color: #34845a; }
  body.tsap-dark-mode .doi-validation--error { background: #4a2024; color: #fecaca; border-color: #a34c54; }
  body.tsap-dark-mode .doi-detail { border-color: #374151; }
  body.tsap-dark-mode .doi-error { color: #fca5a5; }
  @media (max-width: 640px) {
    .doi-tool { padding: 1rem; }
    .doi-input-row, .doi-records { grid-template-columns: 1fr; }
    .doi-button { width: 100%; }
    .doi-detail { grid-template-columns: 1fr; gap: 0.1rem; }
  }
  @media (prefers-reduced-motion: reduce) {
    .doi-button { transition: none; }
  }
</style>

{% include navbox-tsap.html %}
