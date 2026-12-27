---
layout: default
title: "AI Agent Instructions"
description: "Working instructions and repository conventions for AI assistants and coding agents contributing to The Sunil Abraham Project (TSAP)."
categories: [TSAP Documentation]
permalink: /tsap/agents/
created: 2026-12-28
---

This document records essential instructions and working principles for artificial intelligence (AI) assistants involved in The Sunil Abraham Project (TSAP). Its purpose is to help AI assistants understand the project's established practices, repository conventions, and expectations when assisting with research, writing, development, and maintenance. The instructions are intended to reduce avoidable errors, preserve consistency, and ensure that AI-assisted work respects the project's existing documentation and decisions. This document will evolve as new requirements and practical experience identify additional guidance that needs to be recorded.

## Practices and Conventions {#practices}

1. **Use lowercase URLs.** All URLs must be lowercase. No part of a URL should contain uppercase letters.
2. **Use British or Indian English.** Use British or Indian English in project text, except in direct quotations and when reproducing a complete text.
3. **Use straight quotation marks.** Use straight single quotation marks (') and double quotation marks (") rather than curly quotation marks.
4. **Do not add page IDs to YAML front matter.** As of 28 December 2026, a Python script adds page IDs when it is run manually. AI agents must therefore leave the `page_id` field out of YAML front matter.
5. **Do not leave blank lines between numbered list entries.** Consecutive entries in a numbered list must appear on adjacent lines, without empty lines between them.
6. **Use en dashes and em dashes correctly.** Follow standard English typographical conventions. Use en dashes (–) for ranges, including numbered and year ranges, and em dashes (—) for parenthetical breaks or interruptions in a sentence. Do not replace either with a hyphen.
7. **Use root-relative links for internal pages.** Do not use the full domain name in links to pages within the TSAP website. Use paths such as `/example-page.md` instead of `https://sunilabraham.in/example-page.md`. This helps links work across mirror sites and if the domain changes
8. **Do not guess or hallucinate.** AI agents and large language models must never invent facts, sources, references, technical details or other information. If something is unknown, uncertain or cannot be verified, they must clearly say so and ask the user for clarification rather than guess.
