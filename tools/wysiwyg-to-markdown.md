---
layout: default
title: "WYSIWYG to Markdown Converter"
description: "Write or paste formatted text from Google Docs, Word, or web pages and convert it instantly into clean Markdown—privately in your browser."
permalink: /tools/wysiwyg-to-markdown/
categories: [Tools]
created: 2027-01-02
---

Write using the rich-text editor or paste formatted text directly from Google Docs, LibreOffice Writer, Microsoft Word, or any web page to generate clean Markdown instantly. Everything runs locally in your browser—no text is uploaded to any server.

Because pasted documents often contain complex styling or layout markup, review headings, tables, links, and nested lists in the generated Markdown before publishing.

<section class="w2m-tool" id="w2m-root" aria-labelledby="w2m-heading">
  <h2 id="w2m-heading" class="w2m-sr-only">WYSIWYG to Markdown converter</h2>

  <!-- Options Bar -->
  <div class="w2m-options" role="group" aria-label="Conversion options">
    <label class="w2m-check"><input type="checkbox" id="opt-compact-ol" checked> Compact numbered lists</label>
    <label class="w2m-check"><input type="checkbox" id="opt-straight-quotes"> Straight quotes</label>
    <label class="w2m-check"><input type="checkbox" id="opt-en-dash"> En dash for numeric ranges</label>
    <label class="w2m-check"><input type="checkbox" id="opt-root-relative"> Root-relative TSAP links</label>
    <div class="w2m-select-wrap">
      <label for="opt-bullet">Bullet:</label>
      <select id="opt-bullet">
        <option value="-">- (hyphen)</option>
        <option value="*">* (asterisk)</option>
      </select>
    </div>
  </div>

  <!-- Split Workspace -->
  <div class="w2m-split">
    <!-- Left: Rich Text (WYSIWYG) -->
    <div class="w2m-pane">
      <div class="w2m-pane-head">
        <span class="w2m-pane-title">Rich text editor (WYSIWYG)</span>
        <div class="w2m-pane-actions">
          <button type="button" id="w2m-html-toggle" class="w2m-btn w2m-btn--small" aria-pressed="false">Paste HTML</button>
          <button type="button" id="w2m-clear-btn" class="w2m-btn w2m-btn--small">Clear</button>
        </div>
      </div>

      <div class="w2m-toolbar" role="toolbar" aria-label="Formatting toolbar">
        <button type="button" class="w2m-tb" data-cmd="formatBlock" data-val="H2" title="Heading 2">H2</button>
        <button type="button" class="w2m-tb" data-cmd="formatBlock" data-val="H3" title="Heading 3">H3</button>
        <button type="button" class="w2m-tb" data-cmd="formatBlock" data-val="H4" title="Heading 4">H4</button>
        <button type="button" class="w2m-tb" data-cmd="formatBlock" data-val="P" title="Paragraph">P</button>
        <span class="w2m-sep" aria-hidden="true"></span>
        <button type="button" class="w2m-tb" data-cmd="bold" title="Bold (Ctrl+B)"><strong>B</strong></button>
        <button type="button" class="w2m-tb" data-cmd="italic" title="Italic (Ctrl+I)"><em>I</em></button>
        <button type="button" class="w2m-tb" data-cmd="strikeThrough" title="Strikethrough"><s>S</s></button>
        <button type="button" class="w2m-tb" id="w2m-code-btn" title="Inline code">&lt;/&gt;</button>
        <span class="w2m-sep" aria-hidden="true"></span>
        <button type="button" class="w2m-tb" data-cmd="insertUnorderedList" title="Bullet list">&bull; List</button>
        <button type="button" class="w2m-tb" data-cmd="insertOrderedList" title="Numbered list">1. List</button>
        <button type="button" class="w2m-tb" data-cmd="formatBlock" data-val="BLOCKQUOTE" title="Blockquote">&ldquo; Quote</button>
        <button type="button" class="w2m-tb" data-cmd="insertHorizontalRule" title="Horizontal rule">&mdash;</button>
        <span class="w2m-sep" aria-hidden="true"></span>
        <button type="button" class="w2m-tb" id="w2m-link-btn" title="Insert link">Link</button>
        <button type="button" class="w2m-tb" id="w2m-img-btn" title="Insert image">Image</button>
        <button type="button" class="w2m-tb" id="w2m-table-btn" title="Insert 3x2 table">Table</button>
        <button type="button" class="w2m-tb" id="w2m-pre-btn" title="Insert code block">Code block</button>
        <span class="w2m-sep" aria-hidden="true"></span>
        <button type="button" class="w2m-tb" data-cmd="undo" title="Undo (Ctrl+Z)">Undo</button>
        <button type="button" class="w2m-tb" data-cmd="redo" title="Redo (Ctrl+Y)">Redo</button>
        <button type="button" class="w2m-tb" data-cmd="removeFormat" title="Clear formatting">Clean</button>
      </div>

      <div id="w2m-editor" class="w2m-editor" contenteditable="true" role="textbox" aria-multiline="true" aria-label="Rich text editor" data-placeholder="Type here or paste formatted content from Word, Google Docs, or a web page..."></div>
      <textarea id="w2m-html-input" class="w2m-html-input" placeholder="Paste raw HTML here to convert it directly to Markdown..." hidden></textarea>
    </div>

    <!-- Right: Markdown Output -->
    <div class="w2m-pane">
      <div class="w2m-pane-head">
        <span class="w2m-pane-title">Markdown output</span>
        <div class="w2m-pane-actions">
          <button type="button" id="w2m-copy-btn" class="w2m-btn w2m-btn--primary w2m-btn--small">Copy</button>
          <button type="button" id="w2m-download-btn" class="w2m-btn w2m-btn--small">Download .md</button>
        </div>
      </div>
      <textarea id="w2m-output" class="w2m-output" readonly spellcheck="false" aria-label="Generated Markdown output" placeholder="Your converted Markdown will appear here automatically..."></textarea>
      <div class="w2m-stats">
        <span id="w2m-counts">0 words · 0 characters</span>
        <span id="w2m-status" class="w2m-status" role="status" aria-live="polite"></span>
      </div>
    </div>
  </div>
</section>

<h2>About this tool</h2>
<p>This converter parses your formatted text (or pasted HTML) directly inside your browser into clean, readable Markdown. No external library or backend server is used, and your content never leaves your device.</p>
<p><strong>Supported elements:</strong> headings (H1–H6), paragraphs, bold, italic, bold italic, strikethrough, inline code, fenced code blocks, blockquotes, nested bullet and numbered lists, links, images, horizontal rules, and GitHub-style tables.</p>
<p>The optional formatting switches at the top help match the conventions documented in the project's <a href="/tsap/agents/">AI Agent Instructions</a>—including compact numbered lists, straight quotation marks, en dashes (–) for numeric ranges, and root-relative links for internal pages on this site.</p>

<script>
(function () {
  "use strict";

  var htmlMode = false;

  function byId(id) { return document.getElementById(id); }

  function getOpts() {
    return {
      compactOl: byId("opt-compact-ol").checked,
      straightQuotes: byId("opt-straight-quotes").checked,
      enDash: byId("opt-en-dash").checked,
      rootRelative: byId("opt-root-relative").checked,
      bullet: byId("opt-bullet").value || "-"
    };
  }

  function applyTypography(text, opts) {
    var s = text;
    if (opts.straightQuotes) {
      s = s.replace(/[\u201c\u201d]/g, '"').replace(/[\u2018\u2019]/g, "'");
    }
    if (opts.enDash) {
      s = s.replace(/\b(\d{1,4})\s*-\s*(\d{1,4})\b/g, "$1\u2013$2");
    }
    return s;
  }

  function normaliseUrl(url, opts) {
    var u = String(url || "").trim();
    if (!u) return "";
    if (/^(javascript|vbscript|data):/i.test(u)) return "";
    if (opts.rootRelative && /^https?:\/\/(www\.)?sunilabraham\.in(\/|$)/i.test(u)) {
      u = u.replace(/^https?:\/\/(www\.)?sunilabraham\.in/i, "") || "/";
    }
    return u;
  }

  function isCodeNode(node) {
    var p = node;
    while (p) {
      if (p.nodeType === 1 && (p.tagName === "PRE" || p.tagName === "CODE")) return true;
      p = p.parentNode;
    }
    return false;
  }

  function escapeTableCell(text) {
    return String(text || "").replace(/\|/g, "\\|").replace(/\n+/g, " ").trim();
  }

  function wrapInline(marker, inner) {
    if (!inner || !inner.trim()) return inner || "";
    var lead = inner.match(/^\s*/)[0];
    var trail = inner.match(/\s*$/)[0];
    var core = inner.trim();
    return lead + marker + core + marker + trail;
  }

  function convertTable(table, opts) {
    var rows = Array.from(table.querySelectorAll("tr"));
    if (!rows.length) return "";
    var matrix = rows.map(function (tr) {
      return Array.from(tr.children)
        .filter(function (c) { return c.tagName === "TH" || c.tagName === "TD"; })
        .map(function (cell) {
          return escapeTableCell(convertChildren(cell, opts, { inTable: true }));
        });
    }).filter(function (r) { return r.length > 0; });
    if (!matrix.length) return "";
    var cols = matrix.reduce(function (m, r) { return Math.max(m, r.length); }, 0);
    matrix = matrix.map(function (r) {
      while (r.length < cols) r.push("");
      return r;
    });
    var header = "| " + matrix[0].join(" | ") + " |";
    var sep = "| " + matrix[0].map(function () { return "---"; }).join(" | ") + " |";
    var body = matrix.slice(1).map(function (r) { return "| " + r.join(" | ") + " |"; });
    return "\n\n" + [header, sep].concat(body).join("\n") + "\n\n";
  }

  function convertList(listEl, opts, ctx) {
    var ordered = listEl.tagName === "OL";
    var depth = (ctx && ctx.listDepth) || 0;
    var indent = "  ".repeat(depth);
    var startNum = ordered ? (parseInt(listEl.getAttribute("start") || "1", 10) || 1) : 1;
    var items = Array.from(listEl.children).filter(function (el) { return el.tagName === "LI"; });
    var lines = [];

    items.forEach(function (li, idx) {
      var prefix = ordered ? (startNum + idx) + ". " : opts.bullet + " ";
      var nestedParts = [];
      var inlineParts = [];

      Array.from(li.childNodes).forEach(function (child) {
        if (child.nodeType === 1 && (child.tagName === "UL" || child.tagName === "OL")) {
          nestedParts.push(convertList(child, opts, { listDepth: depth + 1 }));
        } else {
          inlineParts.push(convertNode(child, opts, { listDepth: depth + 1, inList: true }));
        }
      });

      var itemText = inlineParts.join("").replace(/[ \t]+\n/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
      var contIndent = indent + " ".repeat(prefix.length);
      itemText = itemText.replace(/\n/g, "\n" + contIndent);

      var line = indent + prefix + itemText;
      if (nestedParts.length) {
        line += "\n" + nestedParts.join("\n");
      }
      lines.push(line);
    });

    var joiner = (ordered && opts.compactOl) ? "\n" : (!ordered ? "\n" : "\n\n");
    var result = lines.join(joiner);
    return depth === 0 ? "\n\n" + result + "\n\n" : result;
  }

  function convertChildren(node, opts, ctx) {
    var out = "";
    Array.from(node.childNodes).forEach(function (child) {
      out += convertNode(child, opts, ctx);
    });
    return out;
  }

  function convertNode(node, opts, ctx) {
    ctx = ctx || {};
    if (node.nodeType === 3) {
      var raw = node.nodeValue || "";
      if (ctx.inPre) return raw;
      raw = raw.replace(/\u00a0/g, " ").replace(/[ \t\r\n]+/g, " ");
      return applyTypography(raw, opts);
    }
    if (node.nodeType !== 1) return "";

    var tag = node.tagName.toUpperCase();
    if (tag === "SCRIPT" || tag === "STYLE" || tag === "META" || tag === "LINK" || tag === "NOSCRIPT") return "";

    if (tag === "BR") return ctx.inTable ? " " : "  \n";
    if (tag === "HR") return "\n\n---\n\n";

    if (/^H[1-6]$/.test(tag)) {
      var lvl = Number(tag.charAt(1));
      var hText = convertChildren(node, opts, ctx).trim().replace(/\n+/g, " ");
      return hText ? "\n\n" + "#".repeat(lvl) + " " + hText + "\n\n" : "";
    }

    if (tag === "PRE") {
      var codeChild = node.querySelector("code");
      var lang = "";
      if (codeChild && codeChild.className) {
        var lm = codeChild.className.match(/language-([a-z0-9_-]+)/i);
        if (lm) lang = lm[1];
      }
      var codeText = (codeChild ? codeChild.textContent : node.textContent).replace(/\n+$/, "");
      return "\n\n```" + lang + "\n" + codeText + "\n```\n\n";
    }

    if (tag === "CODE") {
      var cText = node.textContent || "";
      var fence = cText.indexOf("`") !== -1 ? "``" : "`";
      return fence + cText + fence;
    }

    if (tag === "STRONG" || tag === "B") {
      return wrapInline("**", convertChildren(node, opts, ctx));
    }
    if (tag === "EM" || tag === "I") {
      return wrapInline("*", convertChildren(node, opts, ctx));
    }
    if (tag === "DEL" || tag === "S" || tag === "STRIKE") {
      return wrapInline("~~", convertChildren(node, opts, ctx));
    }

    // Handle Google Docs bold/italic spans cleanly
    if (tag === "SPAN" && node.getAttribute("style")) {
      var st = node.getAttribute("style").toLowerCase();
      var inner = convertChildren(node, opts, ctx);
      if (/font-weight\s*:\s*(bold|[6-9]00)/.test(st)) inner = wrapInline("**", inner);
      if (/font-style\s*:\s*italic/.test(st)) inner = wrapInline("*", inner);
      if (/text-decoration[^;]*line-through/.test(st)) inner = wrapInline("~~", inner);
      return inner;
    }

    if (tag === "A") {
      var href = normaliseUrl(node.getAttribute("href"), opts);
      var label = convertChildren(node, opts, ctx).trim();
      if (!href) return label;
      if (!label) label = href;
      return "[" + label + "](" + href + ")";
    }

    if (tag === "IMG") {
      var src = normaliseUrl(node.getAttribute("src"), opts);
      if (!src) return "";
      var alt = (node.getAttribute("alt") || "").replace(/\]/g, "\\]");
      return "![" + alt + "](" + src + ")";
    }

    if (tag === "BLOCKQUOTE") {
      var bq = convertChildren(node, opts, ctx).trim();
      if (!bq) return "";
      var quoted = bq.split("\n").map(function (l) { return l.trim() ? "> " + l : ">"; }).join("\n");
      return "\n\n" + quoted + "\n\n";
    }

    if (tag === "UL" || tag === "OL") {
      return convertList(node, opts, ctx);
    }

    if (tag === "TABLE") {
      return convertTable(node, opts);
    }

    if (tag === "P" || tag === "DIV" || tag === "SECTION" || tag === "ARTICLE" || tag === "HEADER" || tag === "FOOTER") {
      var content = convertChildren(node, opts, ctx).trim();
      if (!content) return "";
      return ctx.inList ? content + "\n" : "\n\n" + content + "\n\n";
    }

    return convertChildren(node, opts, ctx);
  }

  function htmlToMarkdown(rootEl, opts) {
    var raw = convertChildren(rootEl, opts, {});
    return raw
      .replace(/[ \t]+\n/g, "\n")
      .replace(/\n{3,}/g, "\n\n")
      .trim();
  }

  function updateOutput() {
    var opts = getOpts();
    var md = "";
    if (htmlMode) {
      var doc = new DOMParser().parseFromString(byId("w2m-html-input").value, "text/html");
      md = htmlToMarkdown(doc.body, opts);
    } else {
      md = htmlToMarkdown(byId("w2m-editor"), opts);
    }
    byId("w2m-output").value = md;
    var words = md ? md.trim().split(/\s+/).filter(Boolean).length : 0;
    byId("w2m-counts").textContent = words.toLocaleString() + " word" + (words === 1 ? "" : "s") + " · " + md.length.toLocaleString() + " characters";
  }

  function flash(msg) {
    var el = byId("w2m-status");
    el.textContent = msg;
    window.clearTimeout(flash._t);
    flash._t = window.setTimeout(function () { el.textContent = ""; }, 3000);
  }

  function execCmd(cmd, val) {
    byId("w2m-editor").focus();
    document.execCommand(cmd, false, val || null);
    updateOutput();
  }

  // Toolbar bindings
  document.querySelectorAll(".w2m-tb[data-cmd]").forEach(function (btn) {
    btn.addEventListener("mousedown", function (e) { e.preventDefault(); });
    btn.addEventListener("click", function () {
      execCmd(btn.getAttribute("data-cmd"), btn.getAttribute("data-val"));
    });
  });

  byId("w2m-code-btn").addEventListener("click", function () {
    var sel = window.getSelection();
    var text = sel && sel.toString();
    if (!text) { flash("Select text first to wrap as inline code."); return; }
    var code = document.createElement("code");
    code.textContent = text;
    var range = sel.getRangeAt(0);
    range.deleteContents();
    range.insertNode(code);
    range.setStartAfter(code);
    range.collapse(true);
    sel.removeAllRanges();
    sel.addRange(range);
    updateOutput();
  });

  byId("w2m-link-btn").addEventListener("click", function () {
    var url = window.prompt("Enter link URL (https://... or /path/):");
    if (!url) return;
    execCmd("createLink", url.trim());
  });

  byId("w2m-img-btn").addEventListener("click", function () {
    var src = window.prompt("Enter image URL:");
    if (!src) return;
    var alt = window.prompt("Enter alt text (optional):", "") || "";
    byId("w2m-editor").focus();
    var img = document.createElement("img");
    img.src = src.trim();
    img.alt = alt;
    var sel = window.getSelection();
    if (sel && sel.rangeCount) {
      var range = sel.getRangeAt(0);
      range.deleteContents();
      range.insertNode(img);
    } else {
      byId("w2m-editor").appendChild(img);
    }
    updateOutput();
  });

  byId("w2m-table-btn").addEventListener("click", function () {
    var table = document.createElement("table");
    var thead = document.createElement("thead");
    var hr = document.createElement("tr");
    ["Column 1", "Column 2", "Column 3"].forEach(function (h) {
      var th = document.createElement("th");
      th.textContent = h;
      hr.appendChild(th);
    });
    thead.appendChild(hr);
    table.appendChild(thead);
    var tbody = document.createElement("tbody");
    for (var r = 0; r < 2; r++) {
      var tr = document.createElement("tr");
      for (var c = 0; c < 3; c++) {
        var td = document.createElement("td");
        td.textContent = "Cell";
        tr.appendChild(td);
      }
      tbody.appendChild(tr);
    }
    table.appendChild(tbody);
    var ed = byId("w2m-editor");
    ed.appendChild(table);
    ed.appendChild(document.createElement("p"));
    updateOutput();
  });

  byId("w2m-pre-btn").addEventListener("click", function () {
    var sel = window.getSelection();
    var text = (sel && sel.toString()) || "code here";
    var pre = document.createElement("pre");
    var code = document.createElement("code");
    code.textContent = text;
    pre.appendChild(code);
    var ed = byId("w2m-editor");
    if (sel && sel.rangeCount && ed.contains(sel.anchorNode)) {
      var range = sel.getRangeAt(0);
      range.deleteContents();
      range.insertNode(pre);
    } else {
      ed.appendChild(pre);
    }
    ed.appendChild(document.createElement("p"));
    updateOutput();
  });

  // Safe HTML paste sanitiser
  byId("w2m-editor").addEventListener("paste", function (e) {
    var html = e.clipboardData && e.clipboardData.getData("text/html");
    if (!html) return;
    e.preventDefault();
    var doc = new DOMParser().parseFromString(html, "text/html");
    doc.querySelectorAll("script, style, meta, link, title, iframe, object, embed, noscript").forEach(function (n) { n.remove(); });
    // Strip inline event handlers and unsafe href/src
    doc.querySelectorAll("*").forEach(function (el) {
      Array.from(el.attributes).forEach(function (attr) {
        var n = attr.name.toLowerCase();
        if (n.indexOf("on") === 0) el.removeAttribute(attr.name);
        if ((n === "href" || n === "src") && /^\s*(javascript|vbscript|data):/i.test(attr.value)) el.removeAttribute(attr.name);
        if (n === "class" || n === "id" || n === "data-start" || n === "data-end") el.removeAttribute(attr.name);
      });
    });
    document.execCommand("insertHTML", false, doc.body.innerHTML);
    updateOutput();
  });

  byId("w2m-editor").addEventListener("input", updateOutput);
  byId("w2m-html-input").addEventListener("input", updateOutput);
  ["opt-compact-ol", "opt-straight-quotes", "opt-en-dash", "opt-root-relative", "opt-bullet"].forEach(function (id) {
    byId(id).addEventListener("change", updateOutput);
  });

  byId("w2m-html-toggle").addEventListener("click", function () {
    htmlMode = !htmlMode;
    this.setAttribute("aria-pressed", String(htmlMode));
    this.textContent = htmlMode ? "Rich text mode" : "Paste HTML";
    byId("w2m-editor").hidden = htmlMode;
    document.querySelector(".w2m-toolbar").hidden = htmlMode;
    byId("w2m-html-input").hidden = !htmlMode;
    if (htmlMode && !byId("w2m-html-input").value) {
      byId("w2m-html-input").value = byId("w2m-editor").innerHTML;
    }
    updateOutput();
  });

  byId("w2m-clear-btn").addEventListener("click", function () {
    byId("w2m-editor").replaceChildren();
    byId("w2m-html-input").value = "";
    updateOutput();
    flash("Cleared.");
  });

  byId("w2m-copy-btn").addEventListener("click", async function () {
    var md = byId("w2m-output").value;
    if (!md) { flash("Nothing to copy yet."); return; }
    try {
      await navigator.clipboard.writeText(md);
      flash("Markdown copied.");
    } catch (err) {
      byId("w2m-output").select();
      try { document.execCommand("copy"); flash("Markdown copied."); }
      catch (e) { flash("Copy failed—select and copy manually."); }
    }
  });

  byId("w2m-download-btn").addEventListener("click", function () {
    var md = byId("w2m-output").value;
    if (!md) { flash("Nothing to download yet."); return; }
    var blob = new Blob([md + "\n"], { type: "text/markdown;charset=utf-8" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = "converted.md";
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    flash("Downloaded converted.md.");
  });

  updateOutput();
})();
</script>

<style>
  .w2m-sr-only {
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
  .w2m-sr-only a { display: none; }
  .w2m-tool [hidden] { display: none !important; }

  .w2m-tool {
    margin: 1.5rem 0 2rem;
    padding: 1rem;
    border: 1px solid var(--border-sub, #d8dee4);
    border-radius: 12px;
    background: var(--bg-surface, #ffffff);
    color: var(--text-main, #1a1a1a);
  }

  .w2m-options {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.65rem 1.1rem;
    margin-bottom: 1rem;
    padding: 0.7rem 0.85rem;
    border-radius: 10px;
    background: #f4f7fb;
    border: 1px solid var(--border-main, #eaecef);
  }

  .w2m-check {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    font-size: 0.86rem;
    font-weight: 600;
    cursor: pointer;
  }

  .w2m-check input { width: auto; }

  .w2m-select-wrap {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    font-size: 0.86rem;
    font-weight: 600;
  }

  .w2m-select-wrap select {
    padding: 0.25rem 0.45rem;
    border: 1px solid #9aa5b1;
    border-radius: 6px;
    font: inherit;
    font-size: 0.84rem;
    background: #ffffff;
    color: #1a1a1a;
  }

  .w2m-split {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 1rem;
  }

  .w2m-pane {
    min-width: 0;
    display: flex;
    flex-direction: column;
    border: 1px solid var(--border-sub, #d8dee4);
    border-radius: 10px;
    overflow: hidden;
    background: #ffffff;
  }

  .w2m-pane-head {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
    padding: 0.6rem 0.8rem;
    background: #eef3f8;
    border-bottom: 1px solid var(--border-main, #eaecef);
  }

  .w2m-pane-title {
    font-size: 0.88rem;
    font-weight: 700;
    color: #0a2e57;
  }

  .w2m-pane-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
  }

  .w2m-toolbar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.28rem;
    padding: 0.45rem 0.6rem;
    background: #f8fafc;
    border-bottom: 1px solid var(--border-main, #eaecef);
  }

  .w2m-tb {
    appearance: none;
    border: 1px solid transparent;
    border-radius: 6px;
    padding: 0.3rem 0.52rem;
    background: transparent;
    color: #1f3b5c;
    font: inherit;
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
    min-height: 2rem;
  }

  .w2m-tb:hover {
    background: #e2eaf5;
    border-color: #cbd5e1;
  }

  .w2m-sep {
    width: 1px;
    height: 1.25rem;
    background: #cbd5e1;
    margin: 0 0.2rem;
  }

  .w2m-editor {
    min-height: 320px;
    max-height: 540px;
    overflow-y: auto;
    padding: 0.9rem 1rem;
    outline: none;
    line-height: 1.65;
    overflow-wrap: anywhere;
  }

  .w2m-editor:empty::before {
    content: attr(data-placeholder);
    color: #6b7280;
    pointer-events: none;
  }

  .w2m-editor blockquote {
    margin: 0.5rem 0;
    padding: 0.35rem 0.85rem;
    border-left: 3px solid #0a2e57;
    color: #475569;
  }

  .w2m-editor table {
    border-collapse: collapse;
    margin: 0.75rem 0;
    width: 100%;
  }

  .w2m-editor th,
  .w2m-editor td {
    border: 1px solid #cbd5e1;
    padding: 0.35rem 0.55rem;
    text-align: left;
  }

  .w2m-editor code {
    padding: 0.1rem 0.3rem;
    border-radius: 4px;
    background: #eef2f6;
    font-size: 0.9em;
  }

  .w2m-html-input,
  .w2m-output {
    width: 100%;
    box-sizing: border-box;
    min-height: 350px;
    flex: 1 1 auto;
    padding: 0.9rem 1rem;
    border: 0;
    resize: vertical;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.88rem;
    line-height: 1.6;
    background: #fafbfc;
    color: #111827;
  }

  .w2m-stats {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
    padding: 0.5rem 0.8rem;
    border-top: 1px solid var(--border-main, #eaecef);
    font-size: 0.8rem;
    color: var(--text-muted, #555555);
    background: #f8fafc;
  }

  .w2m-status {
    font-weight: 600;
    color: #17603c;
  }

  .w2m-btn {
    appearance: none;
    border: 1px solid #9aa5b1;
    border-radius: 7px;
    padding: 0.35rem 0.72rem;
    background: transparent;
    color: #0a2e57;
    font: inherit;
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
  }

  .w2m-btn:hover { background: #dce7f5; }

  .w2m-btn--primary {
    background: #0a2e57;
    border-color: #0a2e57;
    color: #ffffff;
  }

  .w2m-btn--primary:hover { background: #14487f; }

  .w2m-tool button:focus-visible,
  .w2m-tool select:focus-visible,
  .w2m-tool textarea:focus-visible,
  .w2m-editor:focus-visible {
    outline: 3px solid #e0a800;
    outline-offset: -2px;
  }

  @media (min-width: 860px) {
    .w2m-tool { padding: 1.25rem; }
    .w2m-split { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  }

  /* Dark mode (scoped per assets/css/dark-mode.css policy) */
  body.tsap-dark-mode .w2m-tool { background: #1f2937; color: #e5e7eb; border-color: #4b5563; }
  body.tsap-dark-mode .w2m-options { background: #111827; border-color: #374151; }
  body.tsap-dark-mode .w2m-select-wrap select { background: #1f2937 !important; color: #f9fafb !important; border-color: #64748b !important; }
  body.tsap-dark-mode .w2m-pane { background: #111827; border-color: #4b5563; }
  body.tsap-dark-mode .w2m-pane-head { background: #182230; border-bottom-color: #374151; }
  body.tsap-dark-mode .w2m-pane-title { color: #93c5fd; }
  body.tsap-dark-mode .w2m-toolbar { background: #1e293b; border-bottom-color: #374151; }
  body.tsap-dark-mode .w2m-tb { color: #e2e8f0; }
  body.tsap-dark-mode .w2m-tb:hover { background: #334155; border-color: #475569; }
  body.tsap-dark-mode .w2m-sep { background: #475569; }
  body.tsap-dark-mode .w2m-editor { background: #111827; color: #f3f4f6; }
  body.tsap-dark-mode .w2m-editor:empty::before { color: #9ca3af; }
  body.tsap-dark-mode .w2m-editor blockquote { border-left-color: #60a5fa; color: #cbd5e1; }
  body.tsap-dark-mode .w2m-editor th,
  body.tsap-dark-mode .w2m-editor td { border-color: #475569; }
  body.tsap-dark-mode .w2m-editor code { background: #1e293b; color: #e2e8f0; }
  body.tsap-dark-mode .w2m-html-input,
  body.tsap-dark-mode .w2m-output { background: #0f172a; color: #e2e8f0; }
  body.tsap-dark-mode .w2m-stats { background: #182230; border-top-color: #374151; color: #cbd5e1; }
  body.tsap-dark-mode .w2m-status { color: #6ee7b7; }
  body.tsap-dark-mode .w2m-btn { color: #e5e7eb; border-color: #64748b; }
  body.tsap-dark-mode .w2m-btn:hover { background: #334155; }
  body.tsap-dark-mode .w2m-btn--primary { background: #2563eb; border-color: #2563eb; color: #ffffff; }
  body.tsap-dark-mode .w2m-btn--primary:hover { background: #1d4ed8; }
</style>
