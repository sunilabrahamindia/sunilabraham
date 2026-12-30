---
layout: default
title: "ISBN Checker & Book Lookup"
description: "Check ISBN-10 and ISBN-13 numbers, convert between formats, and look up book details from Open Library and Google Books."
permalink: /tools/isbn-checker/
categories: [Tools]
created: 2026-12-30
---

Check an ISBN-10 or ISBN-13 number, verify its check digit, convert it to the other format where possible, and look up available book details from Open Library and Google Books. The lookup services are independent catalogues; their records may be incomplete or differ from one another.

<section class="isbn-tool" aria-labelledby="isbn-tool-heading">
  <h2 id="isbn-tool-heading">Check an ISBN</h2>
  <form id="isbn-form" novalidate>
    <div class="isbn-input-row">
      <div class="isbn-field">
        <label for="isbn-input">ISBN-10 or ISBN-13</label>
        <input id="isbn-input" name="isbn" type="text" inputmode="text" autocomplete="off" spellcheck="false" placeholder="e.g. 9780306406157" aria-describedby="isbn-help isbn-status" required>
        <p class="isbn-help" id="isbn-help">Enter the number with or without spaces or hyphens.</p>
      </div>
      <button class="isbn-button" type="submit" id="isbn-submit">Check and look up</button>
    </div>
  </form>

  <div id="isbn-status" class="isbn-status" role="status" aria-live="polite">Enter an ISBN to begin.</div>
  <div id="isbn-validation" class="isbn-validation" hidden></div>
  <div id="isbn-results" class="isbn-results" hidden>
    <h2>Book details</h2>
    <p class="isbn-source-note">Details below are retrieved from the catalogues shown. A valid ISBN check digit does not by itself confirm that an ISBN was officially allocated or that a catalogue record is authoritative.</p>
    <div id="isbn-records" class="isbn-records"></div>
  </div>
</section>

<h2>About the lookup</h2>
<p>The tool checks the ISBN format and checksum locally in your browser. It then queries <a href="https://openlibrary.org/dev/docs/api/books">Open Library</a> and the <a href="https://developers.google.com/books/docs/v1/using">Google Books API</a> for matching catalogue records. No account or API key is required for these basic lookups.</p>
<p>Not every book appears in both catalogues. If a record is missing, incomplete or inconsistent, check the book itself or the publisher's catalogue before relying on the details.</p>

<script>
(function () {
  "use strict";

  var form = document.getElementById("isbn-form");
  var input = document.getElementById("isbn-input");
  var submit = document.getElementById("isbn-submit");
  var status = document.getElementById("isbn-status");
  var validation = document.getElementById("isbn-validation");
  var results = document.getElementById("isbn-results");
  var records = document.getElementById("isbn-records");

  function cleanIsbn(value) {
    return String(value || "").replace(/[\s-]/g, "").toUpperCase();
  }

  function updateLookupURL(isbn) {
    var params = new URLSearchParams(window.location.search);
    params.set("isbn", isbn);
    var query = params.toString();
    var newURL = window.location.pathname + (query ? "?" + query : "") + window.location.hash;
    window.history.replaceState(null, "", newURL);
  }

  function isDigits(value) {
    return /^\d+$/.test(value);
  }

  function validIsbn10(value) {
    if (!/^\d{9}[\dX]$/.test(value)) return false;
    var sum = 0;
    for (var i = 0; i < 10; i++) {
      var digit = value.charAt(i) === "X" ? 10 : Number(value.charAt(i));
      sum += digit * (10 - i);
    }
    return sum % 11 === 0;
  }

  function validIsbn13(value) {
    if (!/^\d{13}$/.test(value)) return false;
    var sum = 0;
    for (var i = 0; i < 12; i++) {
      sum += Number(value.charAt(i)) * (i % 2 === 0 ? 1 : 3);
    }
    return (10 - (sum % 10)) % 10 === Number(value.charAt(12));
  }

  function toIsbn13(value) {
    var base = "978" + value.slice(0, 9);
    var sum = 0;
    for (var i = 0; i < 12; i++) {
      sum += Number(base.charAt(i)) * (i % 2 === 0 ? 1 : 3);
    }
    return base + String((10 - (sum % 10)) % 10);
  }

  function toIsbn10(value) {
    if (value.slice(0, 3) !== "978") return null;
    var base = value.slice(3, 12);
    var sum = 0;
    for (var i = 0; i < 9; i++) sum += Number(base.charAt(i)) * (10 - i);
    var check = (11 - (sum % 11)) % 11;
    return base + (check === 10 ? "X" : String(check));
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
          return item.name || item.key || item.value || item.identifier || "";
        }
        return item;
      }).filter(Boolean).join("; ");
    } else if (typeof value === "object") {
      value = value.name || value.key || value.value || value.identifier || "";
    }
    if (value === "") return;
    var row = make("div", "isbn-detail");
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

  function renderRecord(source, data, linkUrl) {
    var card = make("article", "isbn-record");
    card.appendChild(make("h3", "", source));
    if (!data) {
      card.appendChild(make("p", "isbn-no-record", "No matching record was found."));
      return card;
    }

    var title = data.title || data.volumeInfo && data.volumeInfo.title || "";
    var info = data.volumeInfo || data;
    var details = make("dl", "isbn-details");
    addField(details, "Title", title);
    addField(details, "Authors", info.authors || data.authors);
    addField(details, "Publisher", info.publisher || data.publishers && data.publishers.map(function (p) { return typeof p === "string" ? p : p.name; }));
    addField(details, "Published", info.publishedDate || data.publish_date);
    addField(details, "Edition", data.edition_name || info.contentVersion);
    addField(details, "Language", info.language);
    addField(details, "Pages", info.pageCount || data.number_of_pages);
    var ids = info.industryIdentifiers || [];
    var isbn10 = ids.find(function (x) { return x.type === "ISBN_10"; });
    var isbn13 = ids.find(function (x) { return x.type === "ISBN_13"; });
    addField(details, "ISBN-10", isbn10 && isbn10.identifier || data.isbn_10);
    addField(details, "ISBN-13", isbn13 && isbn13.identifier || data.isbn_13);
    card.appendChild(details);

    var cover = info.imageLinks && (info.imageLinks.thumbnail || info.imageLinks.smallThumbnail) || data.cover && (data.cover.medium || data.cover.large || data.cover.small);
    if (cover && /^https:\/\//i.test(cover)) {
      var image = document.createElement("img");
      image.src = cover;
      image.alt = title ? "Cover of " + title : "Book cover";
      image.loading = "lazy";
      image.referrerPolicy = "no-referrer";
      image.className = "isbn-cover";
      card.insertBefore(image, details);
    }

    var link = safeLink(linkUrl, "View source record");
    if (link) card.appendChild(link);
    return card;
  }

  async function lookupOpenLibrary(isbn) {
    var response = await fetch("https://openlibrary.org/api/books?bibkeys=" + encodeURIComponent("ISBN:" + isbn) + "&format=json&jscmd=data");
    if (!response.ok) throw new Error("Open Library returned HTTP " + response.status);
    var data = await response.json();
    var record = data["ISBN:" + isbn];
    if (!record) return null;
    return { data: record, url: record.url || "https://openlibrary.org/" };
  }

  var googleBooksCache = {};

  function wait(milliseconds) {
    return new Promise(function (resolve) { window.setTimeout(resolve, milliseconds); });
  }

  async function lookupGoogleBooks(isbn) {
    if (googleBooksCache[isbn]) return googleBooksCache[isbn];

    var url = "https://www.googleapis.com/books/v1/volumes?q=" + encodeURIComponent("isbn:" + isbn);
    var response = await fetch(url);

    if (response.status === 429) {
      var retryAfter = response.headers.get("Retry-After");
      var delay = retryAfter && /^\d+$/.test(retryAfter)
        ? Number(retryAfter) * 1000
        : 1200;

      if (delay > 0 && delay <= 5000) {
        await wait(delay);
        response = await fetch(url);
      }
    }

    if (response.status === 429) {
      throw new Error("Google Books is temporarily rate-limiting requests (HTTP 429). Open Library results are still available; please try Google Books again later.");
    }
    if (!response.ok) throw new Error("Google Books returned HTTP " + response.status);

    var data = await response.json();
    if (!data.items || !data.items.length) {
      googleBooksCache[isbn] = null;
      return null;
    }
    var item = data.items[0];
    var result = { data: item, url: item.volumeInfo && item.volumeInfo.infoLink || "https://books.google.com/" };
    googleBooksCache[isbn] = result;
    return result;
  }

  form.addEventListener("submit", async function (event) {
    event.preventDefault();
    var isbn = cleanIsbn(input.value);
    validation.hidden = true;
    results.hidden = true;
    records.replaceChildren();

    if (!isbn) {
      status.textContent = "Enter an ISBN-10 or ISBN-13 number.";
      input.focus();
      return;
    }

    var type = isbn.length === 10 ? "ISBN-10" : isbn.length === 13 ? "ISBN-13" : "";
    var valid = type === "ISBN-10" ? validIsbn10(isbn) : type === "ISBN-13" ? validIsbn13(isbn) : false;
    if (!type || !valid) {
      status.textContent = "This is not a valid ISBN.";
      validation.hidden = false;
      validation.className = "isbn-validation isbn-validation--error";
      validation.textContent = type ? "The " + type + " check digit is incorrect. Please check the number and try again." : "An ISBN must contain 10 characters (ISBN-10) or 13 digits (ISBN-13). ISBN-10 may end in X.";
      return;
    }

    updateLookupURL(isbn);

    var isbn13 = type === "ISBN-10" ? toIsbn13(isbn) : isbn;
    var isbn10 = type === "ISBN-13" ? toIsbn10(isbn) : isbn;
    validation.hidden = false;
    validation.className = "isbn-validation isbn-validation--success";
    validation.replaceChildren();
    validation.appendChild(make("p", "", type + " checksum is valid."));
    var conversions = make("ul", "isbn-conversions");
    conversions.appendChild(make("li", "", "ISBN-10: " + (isbn10 || "Not available for this ISBN-13 prefix (979).")));
    conversions.appendChild(make("li", "", "ISBN-13: " + isbn13));
    validation.appendChild(conversions);

    status.textContent = "Looking up book details…";
    submit.disabled = true;
    submit.textContent = "Looking up…";

    var lookups = await Promise.allSettled([
      lookupOpenLibrary(isbn),
      lookupGoogleBooks(isbn)
    ]);

    var labels = ["Open Library", "Google Books"];
    var found = false;
    lookups.forEach(function (result, index) {
      if (result.status === "fulfilled") {
        var record = result.value;
        if (record) found = true;
        records.appendChild(renderRecord(labels[index], record && record.data, record && record.url));
      } else {
        var card = make("article", "isbn-record");
        card.appendChild(make("h3", "", labels[index]));
        card.appendChild(make("p", "isbn-error", result.reason.message || "The lookup could not be completed. Please try again later."));
        records.appendChild(card);
      }
    });

    results.hidden = false;
    status.textContent = found ? "Lookup completed. Review the source records below." : "No matching book record was found in the available catalogues.";
    submit.disabled = false;
    submit.textContent = "Check and look up";
  });

  // A shared URL containing ?isbn=... automatically runs that lookup.
  var sharedIsbn = new URLSearchParams(window.location.search).get("isbn");
  if (sharedIsbn) {
    input.value = sharedIsbn;
    form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
  }
})();
</script>

<style>
  .isbn-tool {
    margin: 1.25rem 0 2rem;
    padding: 1.25rem;
    border: 1px solid var(--border-sub, #d8dee4);
    border-radius: 12px;
    background: var(--bg-surface, #fff);
    color: var(--text-main, #1a1a1a);
  }
  .isbn-tool h2 { margin-top: 0; }
  .isbn-input-row {
    display: grid;
    grid-template-columns: minmax(0, 1fr) auto;
    align-items: end;
    gap: 0.85rem;
  }
  .isbn-field { min-width: 0; }
  .isbn-field label { display: block; font-weight: 650; margin-bottom: 0.35rem; }
  .isbn-field input {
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
  .isbn-help, .isbn-source-note { color: var(--text-muted, #444); font-size: 0.93rem; }
  .isbn-help { margin: 0.3rem 0 0; }
  .isbn-button {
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
  .isbn-button:hover { background: #184c99; }
  .isbn-button:disabled { opacity: 0.65; cursor: wait; }
  .isbn-status { margin-top: 1rem; font-weight: 600; }
  .isbn-validation { margin-top: 0.8rem; padding: 0.85rem 1rem; border: 1px solid; border-radius: 8px; }
  .isbn-validation p { margin: 0; font-weight: 650; }
  .isbn-validation--success { border-color: #26734d; background: #edf8f1; color: #174b32; }
  .isbn-validation--error { border-color: #b42318; background: #fff1f0; color: #7a271a; }
  .isbn-conversions { margin: 0.4rem 0 0; padding-left: 1.25rem; }
  .isbn-results { margin-top: 1.5rem; }
  .isbn-records { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; }
  .isbn-record { min-width: 0; padding: 1rem; border: 1px solid var(--border-sub, #d8dee4); border-radius: 8px; overflow-wrap: anywhere; }
  .isbn-record h3 { margin: 0 0 0.75rem; }
  .isbn-details { margin: 0; }
  .isbn-detail { display: grid; grid-template-columns: minmax(6rem, 0.75fr) minmax(0, 1.5fr); gap: 0.5rem; padding: 0.35rem 0; border-bottom: 1px solid var(--border-main, #eaecef); }
  .isbn-detail dt { font-weight: 650; }
  .isbn-detail dd { margin: 0; }
  .isbn-cover { display: block; max-width: 120px; max-height: 180px; object-fit: contain; margin: 0 0 0.85rem; }
  .isbn-record a { display: inline-block; margin-top: 0.8rem; font-weight: 650; }
  .isbn-no-record, .isbn-error { margin-bottom: 0; }
  .isbn-error { color: #a12622; }
  .isbn-tool a:focus-visible, .isbn-tool input:focus-visible, .isbn-tool button:focus-visible { outline: 3px solid #e0a800; outline-offset: 3px; }
  body.tsap-dark-mode .isbn-tool { background: #1f2937; color: #e5e7eb; border-color: #4b5563; }
  body.tsap-dark-mode .isbn-field input { background: #111827; color: #f9fafb; border-color: #64748b; }
  body.tsap-dark-mode .isbn-help, body.tsap-dark-mode .isbn-source-note { color: #cbd5e1; }
  body.tsap-dark-mode .isbn-validation--success { background: #123a2a; color: #d1fae5; border-color: #34845a; }
  body.tsap-dark-mode .isbn-validation--error { background: #4a2024; color: #fecaca; border-color: #a34c54; }
  body.tsap-dark-mode .isbn-detail { border-color: #374151; }
  body.tsap-dark-mode .isbn-error { color: #fca5a5; }
  @media (max-width: 640px) {
    .isbn-tool { padding: 1rem; }
    .isbn-input-row, .isbn-records { grid-template-columns: 1fr; }
    .isbn-button { width: 100%; }
    .isbn-detail { grid-template-columns: 1fr; gap: 0.1rem; }
  }
  @media (prefers-reduced-motion: reduce) {
    .isbn-button { transition: none; }
  }
</style>
