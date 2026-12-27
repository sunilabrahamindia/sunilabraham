---
layout: default
title: "AI Agent Instructions"
description: "Working instructions and repository conventions for AI assistants and coding agents contributing to The Sunil Abraham Project (TSAP)."
categories: [TSAP Documentation]
permalink: /tsap/agents/
created: 2026-12-28
---

{% include documentation-notice.html %}

This document records essential instructions and working principles for artificial intelligence (AI) assistants involved in The Sunil Abraham Project (TSAP). Its purpose is to help AI assistants understand the project's established practices, repository conventions, and expectations when assisting with research, writing, development, and maintenance. The instructions are intended to reduce avoidable errors, preserve consistency, and ensure that AI-assisted work respects the project's existing documentation and decisions. This document will evolve as new requirements and practical experience identify additional guidance that needs to be recorded.

The idea for this document came from a [YouTube Short](https://youtube.com/shorts/gjHUk5sJZJc) recommending concise, repository-level instructions for AI coding assistants. It highlights practical details such as build and test commands, folder structure, and clear instructions about what an assistant must never do. This document adapts that idea to TSAP and remains tool-independent.

## Practices and Conventions {#practices}

1. **Use lowercase URLs.** All URLs must be lowercase. No part of a URL should contain uppercase letters.
2. **Use British or Indian English.** Use British or Indian English in project text, except in direct quotations and when reproducing a complete text.
3. **Use straight quotation marks.** Use straight single quotation marks (') and double quotation marks (") rather than curly quotation marks.
4. **Do not add page IDs to YAML front matter.** As of 28 December 2026, a Python script adds page IDs when it is run manually. AI agents must therefore leave the `page_id` field out of YAML front matter.
5. **Do not leave blank lines between numbered list entries.** Consecutive entries in a numbered list must appear on adjacent lines, without empty lines between them.
6. **Use en dashes and em dashes correctly.** Follow standard English typographical conventions. Use en dashes (–) for ranges, including numbered and year ranges, and em dashes (—) for parenthetical breaks or interruptions in a sentence. Do not replace either with a hyphen.
7. **Use root-relative links for internal pages.** Do not use the full domain name in links to pages within the TSAP website. Use paths such as `/example-page.md` instead of `https://sunilabraham.in/example-page.md`. This helps links work across mirror sites and if the domain changes
8. **Never invent or fabricate information.** AI agents and large language models must not make up facts, sources, quotations, references, citations, figures, technical details or other information, or present invented material as factual.
9. **Design for mobile devices first.** The website is mobile-first. Every new or modified style, layout, component or page design must work properly on mobile screens as well as larger screens. Check the responsive CSS in [assets/css/style.css](https://github.com/sunilabrahamindia/sunilabraham/blob/main/assets/css/style.css) when implementing or reviewing responsive behaviour. Do not assume a layout will work on mobile without checking it.
10. **Ensure dark-mode compatibility.** All new or modified content, styles, layouts and components must remain readable and usable when the website's dark mode is enabled. Check [assets/css/style.css](https://github.com/sunilabrahamindia/sunilabraham/blob/main/assets/css/style.css) and [assets/css/dark-mode.css](https://github.com/sunilabrahamindia/sunilabraham/blob/main/assets/css/dark-mode.css) before implementing or reviewing styling. Do not introduce colours, backgrounds, borders or other visual treatments that become difficult to see in dark mode.
11. **Ask when uncertain.** If an AI agent does not know something, cannot verify a detail, or is unsure how to proceed, it must tell the user what is uncertain and ask for clarification or the necessary information. It must not guess or silently fill gaps.
12. **Treat supplied source materials as authoritative.** When working from books, PDFs, manuscripts, transcripts or other materials supplied by the user, base the work on what those materials actually contain. Preserve their content, terminology, organisation and meaning. Do not silently add, omit, correct, reconcile or replace source material using general knowledge. If external research or interpretation is requested, clearly distinguish it from information taken from the supplied sources.
13. **Provide both repository and live website links after editing a page.** When an AI agent creates or modifies a page in the TSAP repository, its response in the chat must include two clickable Markdown links: the direct GitHub repository file link, so the user can inspect the committed changes immediately, and the corresponding live website page link, so the user can view the published page after GitHub Pages has finished deploying the changes. Do not provide only one of these links.
14. **Use the correct project repository.** The main website repository is [sunilabrahamindia/sunilabraham](https://github.com/sunilabrahamindia/sunilabraham). The companion media repository is [sunilabrahamindia/sunilabrahammedia](https://github.com/sunilabrahamindia/sunilabrahammedia), which stores photographs and documents referenced by the main website. AI agents must identify which repository a requested change belongs to and use the appropriate repository.

## See also

- [Andrej Karpathy-inspired Claude Code Guidelines](https://github.com/multica-ai/andrej-karpathy-skills) – A collection of practical guidelines for reducing common mistakes made by AI coding assistants.

{% include navbox-tsap.html %}
