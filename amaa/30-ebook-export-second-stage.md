---
layout: default
title: "E-book Export: Second Stage"
permalink: /amaa/30-ebook-export-second-stage/
categories: [A. M. A. Ayrookuzhiel, 30th Death Anniversary Commemoration]
description: "Second-stage planning and audit record for the EPUB edition of Essays on Dalits, Religion and Liberation II."
created: 2026-11-22
---

# E-book Export: Second Stage

This document continues the work recorded in [E-book Export: A. M. A. Ayrookuzhiel](/amaa/30-ebook-export/). It records the next stage of planning and production for the EPUB edition of *Essays on Dalits, Religion and Liberation II* (EDRL II).

The purpose of this stage is to establish the EPUB's structure, reading experience, technical organisation and quality-control process before making further changes to the production files. It is a working record. A proposal recorded here is not evidence that the corresponding source change, build or verification has already taken place.

The existing paperback production process remains separately documented in [Print Book Production](/amaa/30-print-book-production/). The EPUB must be designed and tested as an electronic publication, not treated as a screen version of the print PDF.

## 1. Relationship with the first-stage export

The first-stage document records the original export plan, the selected nine essays, the existing production files, metadata, front matter, foreword, workflow and the subject-index requirement. This second-stage record continues from that work rather than replacing it.

The original essay Markdown files remain the source of truth. The EPUB production process must extract and assemble their content without modifying those source articles merely to accommodate the e-book layout.

The editorial-source audits for the essays remain relevant to the text used in the EPUB. Any new correction to an essay must follow the documented editorial process and must not be introduced silently by the EPUB builder.

## 2. EPUB and print PDF: separate reading experiences

The EPUB and paperback PDF are two different editions of the same book. They may share approved wording, editorial decisions, bibliographic information and source material, but their presentation and production rules must remain distinct.

### EPUB

The EPUB is a reflowable electronic publication. Its layout must adapt to the reader's device, screen dimensions and reading preferences.

- Do not use fixed page dimensions, fixed page numbers, running heads or print folios.
- Do not insert artificial blank pages to imitate the paperback. In particular, the blank verso used after the half-title in the print PDF must not be forced into the EPUB.
- Allow readers to adjust font size, typeface, line spacing, margins and colour scheme where their reading application supports those controls. Avoid CSS that unnecessarily overrides reader preferences.
- Use semantic heading levels and a meaningful EPUB navigation document.
- Make contents entries, footnote references, note return links and other internal navigation functional.
- Use responsive images and tables that remain usable on narrow screens.
- Keep hyperlinks identifiable and accessible. Useful links may remain active in the EPUB even where the print edition uses plain text.
- Do not rely on page numbers for the subject index. Use internal links to stable locations in the text.
- Do not add a separate back-cover page. The front-cover image is the EPUB cover; the publication description and bibliographic information belong in the appropriate metadata or front matter.

### Paperback print PDF

The print PDF is a fixed-layout production file. Its design must meet the requirements of a physical book and retain consistent page composition.

- Use the approved page size, margins, fixed typography and paragraph layout.
- Apply print-specific page breaks, article openings, running heads and folios where appropriate.
- Use a blank verso only where the print book's page sequence requires it.
- Design the front and back cover as part of the print cover production, including the spine and printer requirements where applicable.
- Use the approved print subject index with printed page references.
- Apply print-specific treatments for signatures, credits, notes and other page elements.

A print layout decision must not automatically be copied into the EPUB stylesheet or builder. Equally, an EPUB interaction or reflow rule must not be imposed on the fixed-layout print PDF.

## 3. Proposed EPUB book sequence

The EPUB should have a clear and conventional book structure, adapted for electronic reading. The working sequence is:

1. Front cover image, embedded as the EPUB cover.
2. Half-title page, showing the book title only.
3. Full title page, showing the title, author and publisher/imprint.
4. Publication information, including confirmed bibliographic details and the EPUB ISBN.
5. Foreword by Y. T. Vinayaraj.
6. Editor's Note, once its wording has been approved for this edition.
7. Book-level contents, with working internal navigation.
8. The nine essays in the approved reading order.
9. Subject index, using clickable internal links rather than printed page numbers.
10. Any other end matter only where its inclusion and wording have been confirmed.

There will be no dedication page and no separate back-cover page in the EPUB. Do not add empty or placeholder sections to the exported reading edition. The optional About the Author material should be considered separately and included only after its wording and purpose have been confirmed.

The final sequence must be checked against the actual generated EPUB, including the reading order and the navigation panel provided by EPUB reading applications.

## 4. Front cover, title pages and publication information

The front cover should be embedded as the EPUB cover and remain legible when displayed as a small thumbnail in a reading application. The EPUB does not need a second, separate back-cover design.

The half-title should remain restrained and show the title alone. The full title page should present the book title, author and The Sunil Abraham Project imprint in a clear hierarchy. The publication-information section should contain only confirmed details.

The current publication record identifies the title as *Essays on Dalits, Religion and Liberation II*, the author as A. M. Abraham Ayrookuzhiel, the publisher/imprint as The Sunil Abraham Project, the editor as Tito Dutta, the language as English, the planned publication date as 29 November 2026 and the EPUB ISBN as 978-93-345-1180-2. The paperback ISBN must not be substituted for the EPUB ISBN.

The current front matter is an editorial preview. Final copyright and rights wording, and any outstanding publication credits, must be confirmed before a distribution edition is prepared.

## 5. Foreword, Editor's Note and shared material

The foreword is stored in the shared source file `ebook/edrl-ii/foreword.md`. The EPUB and print builders can use this shared text while applying their own presentation rules. The wording must not be duplicated unnecessarily or altered merely to achieve a different layout.

The Editor's Note exists as draft material in the print production source, while the EPUB front matter currently contains placeholder wording. The approved text must be transferred into the EPUB front matter as text, not copied with print-specific Typst markup or layout instructions. It must not be treated as approved until the editorial decision has been made.

The print builder also contains About the Author material. Its presence in the print source does not mean it is already part of the EPUB. Its inclusion in the EPUB remains a separate decision.

## 6. Subject index for the EPUB

The EPUB subject index will reuse the approved editorial selection from the paperback index. Subject headings, subentries and cross-references should not be selected afresh if the paperback index has already been reviewed and approved.

The EPUB cannot use the paperback's fixed page references. Instead, the index should link to relevant passages in the EPUB manuscript.

The intended technical approach is to add stable internal anchor destinations at the relevant passages and clickable links from the index entries to those destinations. The passage text should remain visually unchanged: the anchor is a navigation target, not a visible hyperlink applied to the words in the essay. The clickable links belong in the index.

The build process must distinguish exact text matching from editorial relevance. A matching word may occur in an incidental context, and an automated match does not by itself establish that the passage belongs in the index. The matching process and any exclusions or manually selected locations must therefore be reviewed before the index is considered complete.

Every index link must be tested in the generated EPUB. The index should use linked locations, not fixed page numbers.

## 7. EPUB production directory and build-script organisation

The current EDRL II production directory contains EPUB-related files directly under `ebook/edrl-ii/`, while the paperback production files are organised in the separate `ebook/edrl-ii/print/` directory.

The next-stage proposal is to create a corresponding `ebook/edrl-ii/epub/` directory and place the EPUB-specific build script there. The intended location for the EPUB builder is:

`ebook/edrl-ii/epub/build.py`

This will make the separation between EPUB and print production clearer and give each format a dedicated production area. The exact relocation of supporting files and any shared files must be mapped before changes are made. Shared sources, such as the foreword and the original essay Markdown files, should not be duplicated simply to create parallel directories.

The existing root-level `ebook/edrl-ii/build.py` currently assembles the manuscript and generates both an EPUB and a Pandoc PDF preview. That PDF preview is not the same production process as the paperback PDF generated by `ebook/edrl-ii/print/build.py`. This distinction must be resolved during the reorganisation: the EPUB-specific builder should have a clearly defined output scope, and the print builder must remain independent.

Before moving or renaming the script:

- Map every path used by the current builder, including the repository root, manifest, front matter, metadata, stylesheet, foreword, cover and output directory.
- Identify which configuration and source files are EPUB-specific and which are shared.
- Update the local launcher and GitHub Actions workflow to call the new path.
- Check that the print builder's paths and workflow are not changed accidentally.
- Confirm that generated files remain in the intended output directory and are not committed unintentionally.
- Run the new EPUB build and inspect the resulting file before considering the relocation complete.

No file move, rename or build-script change is recorded as completed by this document.

## 8. EPUB quality assurance

A successful automated build is only a technical milestone. It does not establish that the EPUB is complete, accessible or ready for distribution.

The review must include:

- Confirmation that all nine essays appear in the correct order and that no substantive text is missing or duplicated.
- Comparison of extracted text, quotations, references, notes, tables, images and captions against the approved source material.
- Verification of the foreword and approved Editor's Note.
- Inspection of the cover, half-title, title page and publication information.
- Testing of the EPUB navigation document and the visible contents links.
- Testing of footnote links and return links.
- Testing of the subject-index links after the index has been prepared.
- Inspection in more than one EPUB reading application and at different font sizes and screen widths.
- Review of reflow, image and table behaviour, contrast, link identification and accessibility.
- Validation with EPUBCheck, followed by review and resolution of reported errors and relevant warnings.

The generated EPUB must be inspected as an actual reading file. The build log and automated checks alone are not sufficient evidence.

## 9. Staged work plan

The second-stage work will proceed in recorded steps. Each step should identify the files examined, the issue or decision, the approved action, and the verification performed.

1. **Production inventory:** Confirm the current directory structure, file responsibilities, workflow triggers and dependencies between EPUB and print.
2. **EPUB design specification:** Confirm the book sequence, cover treatment, title pages, publication information, navigation and end matter.
3. **Format separation:** Establish the precise distinction between reflowable EPUB behaviour and fixed-layout print PDF behaviour.
4. **Builder reorganisation:** Move the EPUB-specific builder into the proposed `epub/` directory, update paths and workflow references, and preserve the independent print builder.
5. **Front-matter and content review:** Resolve the Editor's Note, optional biographical material and any remaining content decisions.
6. **Subject index implementation:** Reuse the approved paperback index, add EPUB anchor destinations and clickable index links, and review their relevance.
7. **Build and technical validation:** Generate a fresh EPUB, run automated checks and EPUBCheck, and record the results.
8. **Reader testing:** Inspect the actual EPUB in reading applications, test reflow and navigation, and record defects.
9. **Final review:** Resolve outstanding issues and determine whether the EPUB is an editorial preview or an approved distribution edition.

A step must not be marked complete merely because a file was edited or a workflow succeeded. Completion requires the relevant output to be checked.

## 10. Working principles

- Preserve the author's wording and meaning. Do not introduce unapproved editorial changes through the export process.
- Keep original essay Markdown files as the source of truth.
- Keep EPUB and paperback production rules separate.
- Do not reproduce print pagination, blank pages, folios or fixed page geometry in the reflowable EPUB.
- Do not create a separate EPUB back-cover page.
- Prefer reader-controlled typography and responsive layout.
- Preserve accessible navigation and meaningful internal links.
- Record proposals, changes, test results and unresolved questions distinctly.
- Do not describe the EPUB as publication-ready until the content, technical validation and reader testing have been completed.

## 11. Current status and resumption point

This document establishes the second-stage plan. The current repository files have not been reorganised or modified as part of creating this record.

The immediate next task is the production inventory: inspect the current EPUB and print directories, identify shared and format-specific files, and map all dependencies before moving `build.py`. The EPUB/print distinction and the proposed `epub/` directory should be confirmed against that inventory before implementation.

## See also

- [E-book Export: A. M. A. Ayrookuzhiel](/amaa/30-ebook-export/) - first-stage export plan and production history.
- [Print Book Production: Essays on Dalits, Religion and Liberation II](/amaa/30-print-book-production/) - separate paperback production documentation.
- [Editorial Source Audit](/amaa/30-editorial-source-audit/) - first-stage editorial source audit.
- [Editorial Source Audit: Second Stage](/amaa/30-editorial-source-audit-second-stage/) - second-stage source comparison record.

{% include navbox-amaa.html %}
