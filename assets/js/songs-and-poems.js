/* Search, filter and browse the Songs and Poems collection.
   The Markdown entries remain the authoritative text; this script only
   indexes and filters those existing entries using structured metadata. */
(function () {
  "use strict";

  function initialiseSongsAndPoems() {
    const dataNode = document.getElementById("songs-poems-index");
    const searchInput = document.getElementById("song-search-input");
    const authorFilter = document.getElementById("song-filter-author");
    const languageFilter = document.getElementById("song-filter-language");
    const formFilter = document.getElementById("song-filter-form");
    const bookFilter = document.getElementById("song-filter-book");
    const essayFilter = document.getElementById("song-filter-essay");
    const groupSelect = document.getElementById("song-group-by");
    const clearButton = document.getElementById("song-filter-clear");
    const status = document.getElementById("song-search-status");
    const results = document.getElementById("song-search-results");

    if (!dataNode || !searchInput || !authorFilter || !languageFilter ||
        !formFilter || !bookFilter || !essayFilter || !groupSelect ||
        !clearButton || !status || !results) return;

    let records;
    try {
      records = JSON.parse(dataNode.textContent);
    } catch (error) {
      status.textContent = "The collection index could not be loaded. The poems remain available below.";
      return;
    }

    const entries = new Map();

    // Wrap each existing entry without changing its heading or poem content.
    records.forEach(function (record) {
      const heading = document.getElementById(record.id);
      if (!heading || !heading.parentNode) return;

      const wrapper = document.createElement("section");
      wrapper.className = "song-entry";
      wrapper.dataset.songId = record.id;
      heading.parentNode.insertBefore(wrapper, heading);

      let node = heading;
      while (node) {
        if (node !== heading && node.nodeType === 1 && node.matches("h3[id]")) break;
        if (node.nodeType === 8 && node.textContent.indexOf("ALL ENTRIES") !== -1) break;
        const next = node.nextSibling;
        wrapper.appendChild(node);
        node = next;
      }

      record._element = wrapper;
      record._searchText = [
        record.title,
        record.author || "",
        record.original_language || "",
        record.form || "",
        record.source_book || "",
        record.attribution_status || "",
        record.language_status || "",
        (record.source_essays || []).map(function (essay) { return essay.title; }).join(" "),
        (record.translators || []).join(" "),
        wrapper.textContent
      ].join(" ").toLocaleLowerCase();
      entries.set(record.id, wrapper);
    });

    function uniqueValues(key, transform) {
      const values = new Set();
      records.forEach(function (record) {
        const raw = transform ? transform(record) : record[key];
        (Array.isArray(raw) ? raw : [raw]).forEach(function (value) {
          values.add(value || "Not established");
        });
      });
      return Array.from(values).sort(function (a, b) {
        return a.localeCompare(b, undefined, { sensitivity: "base" });
      });
    }

    function populate(select, values, placeholder) {
      values.forEach(function (value) {
        const option = document.createElement("option");
        option.value = value;
        option.textContent = value;
        select.appendChild(option);
      });
      select.setAttribute("aria-label", placeholder);
    }

    populate(authorFilter, uniqueValues("author"), "Filter by author");
    populate(languageFilter, uniqueValues("original_language"), "Filter by original language");
    populate(formFilter, uniqueValues("form"), "Filter by form");
    populate(bookFilter, uniqueValues("source_book"), "Filter by source book");
    populate(essayFilter, uniqueValues("source_essays", function (record) {
      return (record.source_essays || []).map(function (essay) { return essay.title; });
    }), "Filter by source essay");

    function valueOrFallback(value) {
      return value || "Not established";
    }

    function matches(record, query) {
      if (query && record._searchText.indexOf(query) === -1) return false;
      if (authorFilter.value && valueOrFallback(record.author) !== authorFilter.value) return false;
      if (languageFilter.value && valueOrFallback(record.original_language) !== languageFilter.value) return false;
      if (formFilter.value && valueOrFallback(record.form) !== formFilter.value) return false;
      if (bookFilter.value && valueOrFallback(record.source_book) !== bookFilter.value) return false;
      if (essayFilter.value && !(record.source_essays || []).some(function (essay) {
        return essay.title === essayFilter.value;
      })) return false;
      return true;
    }

    function groupLabels(record) {
      const selected = groupSelect.value;
      if (!selected) return ["All matching compositions"];
      if (selected === "author") return [valueOrFallback(record.author)];
      if (selected === "original_language") return [valueOrFallback(record.original_language)];
      if (selected === "form") return [valueOrFallback(record.form)];
      if (selected === "source_book") return [valueOrFallback(record.source_book)];
      if (selected === "source_essay") {
        return (record.source_essays || []).map(function (essay) { return essay.title; });
      }
      return ["All matching compositions"];
    }

    function render() {
      const query = searchInput.value.trim().toLocaleLowerCase();
      const active = Boolean(query || authorFilter.value || languageFilter.value ||
        formFilter.value || bookFilter.value || essayFilter.value || groupSelect.value);
      const matching = records.filter(function (record) {
        return entries.has(record.id) && matches(record, query);
      });

      records.forEach(function (record) {
        const element = entries.get(record.id);
        if (element) element.hidden = !matching.includes(record);
      });

      status.textContent = active
        ? matching.length + (matching.length === 1 ? " composition found." : " compositions found.")
        : records.length + " compositions in the collection. Search or use the filters to narrow the list.";

      results.replaceChildren();
      if (!active) return;

      const groups = new Map();
      matching.forEach(function (record) {
        groupLabels(record).forEach(function (label) {
          if (!groups.has(label)) groups.set(label, []);
          groups.get(label).push(record);
        });
      });

      Array.from(groups.keys()).sort(function (a, b) {
        return a.localeCompare(b, undefined, { sensitivity: "base" });
      }).forEach(function (label) {
        const group = document.createElement("div");
        group.className = "song-search-group";
        if (groupSelect.value) {
          const heading = document.createElement("h4");
          heading.textContent = label;
          group.appendChild(heading);
        }

        const list = document.createElement("ul");
        groups.get(label).forEach(function (record) {
          const item = document.createElement("li");
          const link = document.createElement("a");
          link.href = "#" + record.id;
          link.textContent = record.title;
          item.appendChild(link);
          list.appendChild(item);
        });
        group.appendChild(list);
        results.appendChild(group);
      });
    }

    [searchInput, authorFilter, languageFilter, formFilter, bookFilter, essayFilter, groupSelect]
      .forEach(function (control) {
        control.addEventListener(control === searchInput ? "input" : "change", render);
      });

    clearButton.addEventListener("click", function () {
      searchInput.value = "";
      [authorFilter, languageFilter, formFilter, bookFilter, essayFilter, groupSelect]
        .forEach(function (control) { control.value = ""; });
      render();
      searchInput.focus();
    });

    render();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initialiseSongsAndPoems);
  } else {
    initialiseSongsAndPoems();
  }
}());
