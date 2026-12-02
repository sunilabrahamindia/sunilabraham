---
layout: default
title: "E-book Export: Second Stage"
permalink: /amaa/30-ebook-export-second-stage/
categories: [A. M. A. Ayrookuzhiel, 30th Death Anniversary Commemoration, "Documentation of Essays on Dalits, Religion and Liberation II"]
description: "Second-stage planning and audit record for the EPUB edition of Essays on Dalits, Religion and Liberation II."
page_id: TSAP-1391
created: 2026-11-22
---


**E-book Export: Second Stage** records the continuation of the work documented in [E-book Export: A. M. A. Ayrookuzhiel](/amaa/30-ebook-export/), covering the next stage of planning and production for the EPUB edition of *Essays on Dalits, Religion and Liberation II* (EDRL II).

The purpose of this stage is to establish the EPUB's structure, reading experience, technical organisation and quality-control process before making further changes to the production files. It is a working record. A proposal recorded here is not evidence that the corresponding source change, build or verification has already taken place.

The existing paperback production process remains separately documented in [Print Book Production](/amaa/30-print-book-production/). The EPUB must be designed and tested as an electronic publication, not treated as a screen version of the print PDF.

## Working files

The EPUB build is controlled by several different kinds of files. They do not all perform the same role: the Python script assembles and processes the book, the Markdown files supply its text and structure, the YAML files provide metadata and essay order, and the CSS file supplies the external presentation rules. The current stylesheet is deliberately minimal; it does **not** yet define all the typography and visual treatments discussed elsewhere in this document.

### Build and presentation files

1. [`build.py`](https://github.com/sunilabrahamindia/sunilabraham/blob/main/ebook/edrl-ii/epub/build.py) - **EPUB build engine.** This is the main production script. It reads the manifest and front matter, loads the Foreword and other book-local text, processes the nine essays, downloads the cover and author photograph, invokes Pandoc, supplies the metadata and CSS files, adjusts the EPUB navigation and package, and runs structural checks. It also generates HTML/XHTML markup and semantic classes for elements such as poems, signatures and endnotes. It therefore contributes to the generated structure and markup; it is not merely a neutral file assembler.
2. [`epub.css`](https://github.com/sunilabrahamindia/sunilabraham/blob/main/ebook/edrl-ii/epub/epub.css) - **External EPUB stylesheet.** This is the CSS file passed to Pandoc through the `--css` option. The current stylesheet contains page-break rules, heading break behaviour, responsive image sizing, rules to avoid splitting selected elements, and a table row-heading weight rule. It does **not** currently define the full typography system, ordinary paragraph spacing and indentation, poem alignment, blockquote presentation, or the complete appearance of signatures and other front-matter elements. Those visual rules are not yet centralised here.
3. [`build.sh`](https://github.com/sunilabrahamindia/sunilabraham/blob/main/ebook/edrl-ii/epub/build.sh) - **Local build launcher.** Changes to the repository root and runs `ebook/edrl-ii/epub/build.py`. It does not contain the book content or visual design rules.
4. [`front-matter.md`](https://github.com/sunilabrahamindia/sunilabraham/blob/main/ebook/edrl-ii/epub/front-matter.md) - **Front-matter structure and insertion points.** Defines the half-title, title page, Publication Information, Foreword, Editor's Note, Acknowledgement, About the Author and Contents sections. It also contains semantic classes and insertion markers used by the builder. The actual text for several sections is loaded from separate files in the content directory.
5. [`metadata.yml`](https://github.com/sunilabrahamindia/sunilabraham/blob/main/ebook/edrl-ii/epub/metadata.yml) - **EPUB package metadata.** Supplies the title, author, publisher, language, publication date, EPUB ISBN, rights statement and subject terms. The build script passes this file to Pandoc as its metadata source. It is not the source for the visible Publication Information page; that content is in `front-matter.md`.
6. [`manifest.yml`](https://github.com/sunilabrahamindia/sunilabraham/blob/main/ebook/edrl-ii/manifest.yml) - **Essay selection, source paths and order.** Lists the nine essays in publication order, with their titles, EPUB content-file paths, original publication dates and publication notes. The builder reads this manifest to decide which essays to include and in what order. It is located in `ebook/edrl-ii/`, one level above the `epub/` directory.

### Book text and essay sources

The active book-local text sources are in [`ebook/edrl-ii/epub/content/`](https://github.com/sunilabrahamindia/sunilabraham/tree/main/ebook/edrl-ii/epub/content):

- [`foreword.md`](https://github.com/sunilabrahamindia/sunilabraham/blob/main/ebook/edrl-ii/epub/content/foreword.md) - text of the Foreword. The builder processes its footnotes and signature and inserts the resulting content at the Foreword marker in `front-matter.md`.
- [`editor-note.md`](https://github.com/sunilabrahamindia/sunilabraham/blob/main/ebook/edrl-ii/epub/content/editor-note.md) - contains the Editor's Note followed by the separate Acknowledgement section, including the editor's sign-off. Both are inserted together at the Editor's Note marker in the front matter.
- [`about-the-author.md`](https://github.com/sunilabrahamindia/sunilabraham/blob/main/ebook/edrl-ii/epub/content/about-the-author.md) - author biography, inserted at its marker in the front matter.
- [`essays/essay-01.md` to `essays/essay-09.md`](https://github.com/sunilabrahamindia/sunilabraham/tree/main/ebook/edrl-ii/epub/content/essays) - the nine independent EPUB content copies selected by `manifest.yml`. The builder cleans and converts these copies for the EPUB; the original AMAA website articles are not directly used as the build inputs.

The builder also retrieves the cover image and author portrait from the separate media repository during the build. Their URLs and local build-output paths are configured in `build.py`.

### Important distinction about styling

The intended division of responsibility is that `epub.css` should hold the EPUB's visual presentation rules, `build.py` should generate the necessary semantic structure and markup, and the Markdown files should provide the book's text and semantic structure without embedding presentation styling. The current implementation has not fully reached that arrangement: the builder still generates presentation-oriented classes and markup, while the stylesheet does not yet provide all the corresponding visual rules. This distinction should be kept in mind when diagnosing or changing the EPUB's appearance.

The directory also contains some similarly named Markdown files directly under `ebook/edrl-ii/epub/`. The build script's active insertion paths point to the files under `ebook/edrl-ii/epub/content/`; the files listed above are the ones used for the corresponding book sections.

## Relationship with the first-stage export

The first-stage document records the original export plan, the selected nine essays, the existing production files, metadata, front matter, foreword, workflow and the subject-index requirement. This second-stage record continues from that work rather than replacing it.

The original essay Markdown files remain the source of truth. The EPUB production process must extract and assemble their content without modifying those source articles merely to accommodate the e-book layout.

The editorial-source audits for the essays remain relevant to the text used in the EPUB. Any new correction to an essay must follow the documented editorial process and must not be introduced silently by the EPUB builder.

## EPUB and print PDF: separate reading experiences

The EPUB and paperback PDF are two different editions of the same book. They may share approved wording, editorial decisions, bibliographic information and source material, but their presentation and production rules must remain distinct.

### EPUB

The EPUB (the standard name is written in uppercase) is a reflowable electronic publication. Its layout must adapt to the reader's device, screen dimensions and reading preferences.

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

## Proposed EPUB book sequence

The print-production source in `ebook/edrl-ii/print/build.py` was examined before setting out this sequence. It contains more than the nine essays: the half-title, full title page, publication information, author portrait, a Cittar Gnanakkovai quotation, Foreword, Editor's Note and acknowledgement, About the Author, contents and essays. The EPUB should retain the relevant editorial material while adapting its presentation to a reflowable publication. It must not reproduce print-only blank pages, fixed page breaks, folios or cover components.

The proposed EPUB reading order is:

1. **Front cover:** supplied as the EPUB cover image and displayed by the reading application; it is not a separate back-cover page.
2. **Half-title:** the book title only.
3. **Full title page:** title, author and The Sunil Abraham Project imprint.
4. **Publication information:** author, editor, publisher, website, language, publication date, EPUB ISBN and the approved rights/copyright wording. The current preview notice must remain until the final wording is approved.
5. **Author photograph and opening quotation:** retain the author portrait and the Cittar Gnanakkovai quotation present in the print-production source, adapting their presentation without forcing print page dimensions or artificial blank pages.
6. **Foreword:** the text by Dr. Y. T. Vinayaraj, using the shared `foreword.md` source.
7. **Editor's Note and acknowledgement:** use the approved text from the print-production source. The acknowledgement is part of this material and should not be lost or treated as a separate, unapproved essay.
8. **About the Author:** include the biographical text from the print-production source. The author portrait is already included earlier in the proposed sequence.
9. **Contents:** a navigable book-level contents section linking to the front matter and all nine essays. The EPUB navigation document must also be generated and tested.
10. **Nine essays:** in the chronological publication order already recorded in `manifest.yml`.
11. **Subject index:** an EPUB-specific index with links to relevant passages, not paperback page numbers.
12. **Colophon:** a short closing production/publication note, using confirmed information already recorded for the book. It should provide a considered ending after the index and final essay, rather than allowing the EPUB to stop abruptly. It is not a back cover.

The author photograph, quotation and biographical material are present in the print builder and therefore must be accounted for in the EPUB design; they must not be silently omitted merely because the current EPUB front matter does not yet contain them. Their exact presentation can be adapted for reflow.

There is no dedication page. There is no separate EPUB back-cover page. Do not reproduce the print builder's blank verso or its fixed page sequencing. The sequence above is the proposed content order; the final generated EPUB must be checked to confirm its actual reading order and navigation.

## Front cover, title pages and publication information

The front cover should be embedded as the EPUB cover and remain legible when displayed as a small thumbnail in a reading application. It is not followed by a separate back-cover page.

The half-title should remain restrained and show the title alone. The full title page should present the book title, author and The Sunil Abraham Project imprint in a clear hierarchy. The publication-information section should contain only confirmed details.

The current publication record identifies the title as *Essays on Dalits, Religion and Liberation II*, the author as A. M. Abraham Ayrookuzhiel, the publisher/imprint as The Sunil Abraham Project, the editor as Tito Dutta, the language as English, the planned publication date as 29 November 2026 and the EPUB ISBN as 978-93-345-1180-2. The paperback ISBN must not be substituted for the EPUB ISBN.

The current front matter is an editorial preview. Final copyright and rights wording, and any outstanding publication credits, must be confirmed before a distribution edition is prepared.

The print builder also contains the author photograph and the quotation from Cittar Gnanakkovai, as well as the About the Author text. These are substantive book materials, not back-cover matter. The EPUB sequence should account for them, adapting their layout to the reader's screen rather than reproducing the print pages.

## Foreword, Editor's Note and shared material

The foreword is stored in the shared source file `ebook/edrl-ii/foreword.md`. The EPUB and print builders can use this shared text while applying their own presentation rules. The wording, poem and references must be preserved.

The print builder contains the Editor's Note and its acknowledgement section, while the EPUB front matter currently contains only placeholder wording. The approved text must be transferred into the EPUB front matter as text, not copied with print-specific Typst markup or layout instructions. The acknowledgement belongs with the Editor's Note as currently structured in the print source.

The print builder also contains an About the Author section and a separate author photograph. Both must be accounted for in the EPUB sequence. Their layout may be adapted, but the biographical content and photograph should not be omitted simply because they are not yet in the current EPUB front matter.

## Subject index for the EPUB

The subject index is an important part of the EPUB. It must be an EPUB-specific, navigable index, not a reproduction of the paperback index with page numbers left in place. The index should be based on the editorially selected subjects, main entries, subentries and cross-references developed for the book. It is not a word-frequency list and must not be generated by treating every occurrence of a word as an index reference.

### How the index will be prepared

The procedure should separate editorial selection from technical link generation.

1. **Prepare the index entries:** establish the preferred subject headings, subentries, alternative terms and "See" / "See also" cross-references. Each entry must represent a subject that is meaningfully discussed in the essays.
2. **Identify the relevant passages:** for each entry and subentry, identify the passage or passages that genuinely discuss that subject. A passing mention is not automatically index-worthy.
3. **Record matching information:** maintain the preferred display term separately from the text or phrases used to locate relevant passages. Record known spelling variants and alternate forms where they are genuinely relevant.
4. **Search the source text:** the build process searches the selected essay sources for the specified phrases. Exact matching can be the initial method, with explicitly recorded variants where required. The build must report terms or phrases that cannot be found.
5. **Review each occurrence:** automated matching only locates candidates. The surrounding passage must be checked to establish that it is relevant to the index entry. Repeated or ambiguous matches must be reviewed individually; the script must not assume that every match is valid.
6. **Create stable destinations:** for each approved occurrence, the builder inserts a stable internal anchor into the generated EPUB XHTML at the relevant passage. The anchor must not add visible words, alter the author's wording or make the essay text look like a hyperlink.
7. **Generate the linked index:** the index entries link to those internal destinations. Where an entry has several relevant passages, it may link to each approved location. "See" and "See also" references remain navigational links to the appropriate index entries.
8. **Validate the links:** check that every index link resolves to an existing destination, that no destination is orphaned, and that the links open at the intended passage in an EPUB reader.

### How locations will remain correct after edits

The index must not store page numbers, fixed character offsets or manually calculated positions. Those would become unreliable whenever an essay changes or the EPUB is rebuilt.

Instead, the builder should locate the approved text in the current source during each build and recreate the anchor at that location. When the essay is edited, the next build searches the updated text and places the link at the new position automatically. If a phrase has changed, disappeared or become ambiguous, the build should report the problem for editorial attention rather than silently dropping the reference or linking to an unrelated occurrence.

For repeated phrases, the index data must identify the intended occurrence using sufficient surrounding context or another unambiguous locator. Variants should be listed explicitly; the builder must not guess that a similar word or phrase is equivalent.

### Editorial and technical responsibilities

- Editorial judgement determines which subjects and passages belong in the index.
- The index data records the approved entries and the phrases/locations to be found.
- The Python builder performs repeatable searching, anchor insertion and link generation.
- The generated EPUB is checked to confirm that the links point to the intended passages and that the essay wording remains visually unchanged.

The current `ebook/edrl-ii/build.py` does not yet implement this subject-index procedure. It currently assembles the front matter and nine essays, checks source extraction and footnote counts, and creates the EPUB 3 package; it does not search for index terms, insert passage anchors or generate a subject index. These are therefore implementation tasks, not completed features.

The paperback's Cindex page references must not be copied into the EPUB. The EPUB index uses internal links, and those links must be regenerated from the current essay text on every build.

## Colophon

The EPUB should end with a brief colophon after the subject index. The term is **colophon**. It is a closing publication and production note, not a back cover and not a second title or copyright page.

The print-production source already records publication and production information, including the publisher, edition and publication date, editor, cover and typesetting credits, print coordination, source attribution, ISBN and production tools. The EPUB colophon should draw only on details that are confirmed and appropriate to the electronic edition. It may identify the e-book edition and ISBN and give concise publication, editorial and production credits. It should not reproduce print-only information such as the printer, printed price or paperback ISBN.

The wording has not yet been finalised. Do not invent credits or repeat the entire publication-information page. The purpose is to provide a short, deliberate closing to the EPUB after the final index entry. No separate back-cover page is required.

## EPUB production directory and build-script organisation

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

## EPUB quality assurance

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

## Staged work plan

The second-stage work will proceed in recorded steps. The immediate priority is to complete the production inventory and agree the actual reading sequence and index data before reorganising the builder. Each step should identify the files examined, the issue or decision, the approved action, and the verification performed.

1. **Production inventory:** Confirm the current directory structure, file responsibilities, workflow triggers and dependencies between EPUB and print.
2. **EPUB design specification:** Confirm the sequence against the print source, including the author photograph, opening quotation, Foreword, Editor's Note and acknowledgement, About the Author, contents, subject index and closing colophon; adapt presentation for reflow.
3. **Format separation:** Establish the precise distinction between reflowable EPUB behaviour and fixed-layout print PDF behaviour.
4. **Builder reorganisation:** Move the EPUB-specific builder into the proposed `epub/` directory, update paths and workflow references, and preserve the independent print builder.
5. **Front-matter and content review:** Resolve the Editor's Note, optional biographical material and any remaining content decisions.
6. **Subject index implementation:** Prepare and review the EPUB index entries and passage locators; implement source searching, stable anchor insertion, linked index generation, failure reporting and link validation.
7. **Build and technical validation:** Generate a fresh EPUB, run automated checks and EPUBCheck, and record the results.
8. **Reader testing:** Inspect the actual EPUB in reading applications, test reflow and navigation, and record defects.
9. **Final review:** Resolve outstanding issues and determine whether the EPUB is an editorial preview or an approved distribution edition.

A step must not be marked complete merely because a file was edited or a workflow succeeded. Completion requires the relevant output to be checked.

## Working principles

- Preserve the author's wording and meaning. Do not introduce unapproved editorial changes through the export process.
- Keep original essay Markdown files as the source of truth.
- Keep EPUB and paperback production rules separate.
- Do not reproduce print pagination, blank pages, folios or fixed page geometry in the reflowable EPUB.
- Do not create a separate EPUB back-cover page.
- Prefer reader-controlled typography and responsive layout.- Preserve accessible navigation and meaningful internal links.
- Record proposals, changes, test results and unresolved questions distinctly.
- Do not describe the EPUB as publication-ready until the content, technical validation and reader testing have been completed.

## Current status and resumption point

This document establishes the second-stage plan. The current repository files have not been reorganised or modified as part of creating this record.

The print builder and current EPUB builder have now been examined for this stage. The next tasks are to confirm the final reading sequence and colophon wording, prepare the editorial index data and implement its link-generation procedure, and then map the builder dependencies before moving `build.py` into the dedicated `epub/` directory.

## 23 November 2026

This entry records the work carried out on 23 November 2026, including the first independent EPUB 3 redesign, the workflow changes, the formatting problems found in the first preview, and the unexpected Cloudflare Pages preview deployments. It distinguishes what was directly checked from what was inferred from the notifications and deployment URLs.

### EPUB redesign merged through GitHub

The EPUB redesign was consolidated in [pull request #64](https://github.com/sunilabrahamindia/sunilabraham/pull/64), titled **Redesign EDRL II as an independent EPUB 3 edition**. It was merged into `main` at commit `97c8844e6f8a6a07f3311e5f87876f86cbc8e12d`.

The pull request recorded 24 commits and changes to 20 files. Its stated purpose was to make EDRL II a reflowable EPUB 3 edition, independent of the paperback layout. The work included a dedicated EPUB cover, a single title page, independent front matter, EPUB-specific styling and EPUB-only build output. The pull request description explicitly stated that the paperback print builder and print workflow were not being changed.

The EPUB content was organised as independent local copies under `ebook/edrl-ii/epub/content/`. The EPUB build therefore uses its own content copies rather than modifying the live article pages to accommodate the e-book. This is an important separation: editorial source material, EPUB presentation and paperback production are not the same thing.

The first generated EPUB was treated as a preliminary preview, not a finished edition. It established that the new build could produce an EPUB, but the output still had substantial formatting and presentation issues. The successful build must not be confused with a completed visual or editorial review.

### How the Cloudflare Pages preview deployments were triggered

During the work on pull request #64, Cloudflare Pages generated preview deployments for the pull request branch. This was unexpected because the task was to work on the EPUB, not to publish or preview a website deployment.

The sequence was:

1. The EPUB redesign was developed on the Git branch `edrl-ii-epub-redesign`.
2. Pull request #64 was opened against `main`, and the pull request was updated while the EPUB changes were being consolidated.
3. The repository already had a Cloudflare Pages Git integration. That integration responded to the GitHub pull request/branch activity and started Pages preview builds.
4. Cloudflare sent deployment notifications and provided preview addresses, including `https://00c141a2.sunilabraham.pages.dev` and `https://edrl-ii-epub-redesign.sunilabraham.pages.dev`.
5. These were Cloudflare Pages website previews associated with the GitHub pull request. They were not EPUB files, and they were not created by the EPUB build steps in GitHub Actions.

The important distinction is that two separate automation systems were involved:

- **GitHub Actions EPUB workflow:** checks out the repository, prepares Pandoc, runs the EPUB builder and uploads the resulting EPUB as a workflow artifact.
- **Cloudflare Pages Git integration:** reacts to repository activity and creates a website deployment/preview for a branch or pull request.

The Cloudflare previews were therefore an effect of the existing repository integration responding to the pull request, not a command in `build-edrl-ii.yml`. The EPUB workflow did not contain a Cloudflare deployment step.

The precise Cloudflare project configuration and its trigger settings were not inspected in the Cloudflare dashboard. The explanation above is based on the timing of the GitHub pull request activity, the Cloudflare deployment notifications and the preview URLs. No Cloudflare setting was changed as part of this work.

### What we checked after the Cloudflare previews appeared

The following checks and distinctions were made to understand the incident and prevent the EPUB work from being confused with the website deployment process:

- **The GitHub pull request:** inspected pull request #64, its title, branch, target branch, description, merge status and change summary. This established that the activity was a pull request from `edrl-ii-epub-redesign` into `main`.
- **The Cloudflare notifications:** noted that Cloudflare had issued preview deployment notifications and supplied the two `.pages.dev` addresses recorded above.
- **The type of output:** distinguished the Cloudflare Pages preview URLs from the EPUB artifact generated by GitHub Actions. A Pages preview is a website deployment; it is not the downloadable book.
- **The EPUB workflow:** inspected `.github/workflows/build-edrl-ii.yml` and confirmed that its job builds the EPUB and uploads an artifact. It does not call Cloudflare or contain a Pages deployment action.
- **The print workflow:** inspected `.github/workflows/build-edrl-ii-print.yml`. It remains a separate workflow, with its own manual trigger and print-specific path filters. The EPUB workflow changes were not a reason to modify the print workflow.
- **The print builder:** the redesign was intended to leave `ebook/edrl-ii/print/build.py` untouched. The print production process remains separate from the EPUB production process.
- **The scope of access:** no Cloudflare dashboard was opened, no Cloudflare configuration was changed, and no preview deployment was manually created, edited or deleted during this investigation.

The checks established the likely mechanism and separated the two automation systems. They did not amount to a direct audit of the Cloudflare project's dashboard configuration.

### Avoiding another unwanted Cloudflare build

For the later workflow-only change, the commit message was prefixed with `[CF-Pages-Skip]`:

`[CF-Pages-Skip] Rename and number EDRL II EPUB preview workflow`

This prefix was used as a Cloudflare Pages Git integration skip instruction for that commit. The intention was to make the GitHub workflow adjustment without asking Cloudflare Pages to build another website preview for it.

This is a commit-specific precaution. It should not be treated as a permanent change to the Cloudflare integration or as a guarantee that future commits will be skipped. If a future commit should not trigger Pages, the skip instruction must be considered for that commit as well. No global Cloudflare setting was changed.

### Renaming and numbering the EPUB workflow

After the redesign, the GitHub Actions workflow was given a clearer name:

- Previous name: `Build EDRL II editorial preview`
- New name: `Build EDRL II EPUB preview`

The workflow was also changed to include the GitHub Actions run number in both the uploaded artifact name and the EPUB filename inside it. For example, run 624 produces:

- Downloaded artifact ZIP: `edrl-ii-epub-preview-624.zip`
- EPUB inside the ZIP: `edrl-ii-preview-624.epub`

GitHub Actions creates the downloadable ZIP wrapper for the uploaded artifact. The workflow itself copies the built EPUB to the run-numbered filename and uploads that file.

These changes were made only in `.github/workflows/build-edrl-ii.yml`, in commit `0d3ae436e0e9e22ebbc6b1c681148ba970d9112a`. The existing invocation of `python3 ebook/edrl-ii/epub/build.py` was retained. The EPUB builder `ebook/edrl-ii/epub/build.py` was not edited for this workflow rename and numbering change.

The numbered copy is created only after the normal EPUB build step succeeds. The artifact upload then uses the numbered filename and retains the existing one-day artifact retention period.

### When the EPUB workflow runs

The workflow is not triggered by every arbitrary repository change. Its current triggers are:

- A push to `main` that changes a file matching the EPUB workflow's configured path filters.
- A pull request targeting `main` that changes a file matching the pull-request path filters.
- A manual run through GitHub Actions using `workflow_dispatch`.

The build-number copy and upload steps run after the EPUB builder succeeds. If the EPUB build fails, those later steps do not produce a numbered EPUB artifact.

This is separate from Cloudflare Pages. A matching GitHub Actions trigger does not itself mean that a Cloudflare preview will be created; the Pages preview behaviour comes from the repository's separate Cloudflare integration.

### Current outcome and remaining work

The EPUB workflow now has a descriptive name and run-numbered output. The EPUB build is operating as a separate GitHub Actions process, and the paperback print workflow remains separate.

The current EPUB is only a starting point. It has formatting issues that need to be reviewed in the actual reading file. The next stage is to record those defects, identify whether each one comes from source content, generated XHTML, EPUB CSS, images or reader behaviour, and correct them one at a time. A successful Actions run is not evidence that the EPUB is visually correct or ready for distribution.

The immediate resumption point is therefore the formatting review of the generated EPUB. The Cloudflare incident is recorded here as a separate automation issue; no further Cloudflare action is authorised or implied by this record.

## 23 November 2026 - continued: EPUB preview audit and corrective work

After the first redesign preview described above, we downloaded and examined the generated EPUB and began correcting defects found in the actual file. This was a second, corrective pass; it did not constitute final approval of the EPUB.

### Defects identified in the first preview

The inspection identified the following issues:

- The EPUB contained generic Pandoc styling rather than the project's dedicated `epub.css`.
- The generic stylesheet applied a page break before every level-one heading. This risked creating unnecessary blank pages and was not appropriate as a blanket rule for a reflowable EPUB.
- The cover and title-page structure needed correction. The half-title and full title page were not represented as intended in the book structure and navigation.
- The cover, half-title and full title page needed to be represented properly in the EPUB's navigation/Contents structure.
- Website introductory material and redundant article-level Contents lists appeared in the text of Essays 1 and 6. These were not part of the intended reading experience.
- The internal article Contents lists in Essays 1 and 6 contained 13 broken fragment links.
- Some legacy entries in the EPUB 2 NCX navigation file pointed to the wrong notes locations, including entries for essays whose notes were being directed into Essay 2.

These findings came from inspection of the generated EPUB. They were not all fixed merely by rebuilding the file.

### Corrective changes made

The following repository changes were committed to `main`:

1. **Commit `a2aa56f`:** updated `ebook/edrl-ii/epub/build.py` to apply the dedicated EPUB stylesheet, remove unwanted introductory/Contents material from the affected essay output, and rebuild the EPUB navigation, including title-page and cover entries.
2. **Commit `7220809`:** corrected regular-expression escaping in the builder so the source-cleaning logic could work as intended.
3. **Commit `97bf168`:** updated `ebook/edrl-ii/epub/front-matter.md` to distinguish the half-title from the full title page.
4. **Commit `eac4f07`:** updated `ebook/edrl-ii/epub/epub.css` with styling for the half-title and a visually-hidden helper class.
5. **Commit `f550e19`:** further updated `ebook/edrl-ii/epub/build.py` to correct the cover heading identifier and add a repair step for legacy NCX Notes destinations.

The changes were limited to the EPUB builder, EPUB stylesheet and EPUB front matter. The paperback print builder and print workflow were not edited as part of this corrective pass. No Cloudflare dashboard or configuration was accessed or changed.

### Build verification

GitHub Actions run **631**, named **Build EDRL II EPUB preview**, completed successfully against commit `f550e19518fade419959a60299ea296833661d67`. It produced the run-numbered preview artifact `edrl-ii-epub-preview-631`, containing the EPUB file `edrl-ii-preview-631.epub`.

This confirms that the workflow completed and produced an artifact. It does not establish that every defect has been resolved. The latest artifact still requires inspection in an EPUB reader, and the remaining issues must be recorded and addressed individually.

### Outstanding review

The corrective pass has begun, but the EPUB is not yet considered finished. In particular:

- The actual output must be checked to confirm that the custom stylesheet is present and applied.
- The cover, half-title and full title page must be inspected for their actual reading order and navigation behaviour.
- The removal of website introductions and article-level Contents material from Essays 1 and 6 must be checked against the intended essay text.
- The 13 broken fragment links in the original article Contents lists need to be verified as resolved or otherwise dealt with; rebuilding the book-level navigation alone does not prove that these internal links work.
- The NCX Notes destinations need to be tested in the generated EPUB, not assumed correct because the repair code ran.
- The book should be checked for unintended blank pages, missing or duplicated text, and other visual or navigation defects.

The user has begun reviewing the latest run 631 artifact. Further corrections will be made step by step, based on the defects found in that file. Run 631 is a corrective preview, not a final or distribution-ready EPUB.

### 23 November 2026 - consolidated EPUB corrections and validation

A further review of the generated EPUB was carried out against the screenshots and the actual XHTML, CSS, EPUB navigation and NCX files. The corrections below were implemented together rather than leaving the issues as separate future tasks.

#### Front matter and Contents

- The visible navigation now labels the cover as **Front Cover**, followed by **Half Title Page** and **Full Title Page**.
- Removed Pandoc's automatically generated duplicate in-body book-title heading. The title remains in the EPUB package metadata; the authored half-title and full title pages remain in the reading sequence.
- Changed front-matter headings to remain together in one XHTML document rather than splitting every front-matter heading into a separate document.
- Kept the half-title and full title leaves distinct with page-break hints, without imposing print recto/verso rules.
- Added EPUB rendition metadata declaring a reflowable layout and no synthetic two-page spread. This is intended to prevent Foliate and other supporting readers from inserting facing-page blanks merely to imitate print pagination.
- Retained a visible Contents section and rebuilt its entries from the actual document headings.

#### Publication Information and attribution

- Grouped publication metadata in a dedicated, responsive information panel.
- Adjusted the author portrait and caption for a reflowable reading layout.
- Right-aligned the Cittar Gnanakkovai attribution.
- Right-aligned the Foreword sign-off by Y.T. Vinayaraj.

#### Foreword and essay notes

- Added a visible **Notes** heading to the Foreword's generated footnote section.
- Preserved the Foreword's two footnotes and wrapped their references in semantic superscript markup.
- Added EPUB noteref and backlink semantics to the essay footnote references and return links, so reading systems can recognise them as footnote navigation.
- Added Notes headings to essay note sections and included them in the book navigation.
- Rebuilt the legacy EPUB 2 NCX directly from the final EPUB 3 navigation document. This corrected the earlier problem in which Notes entries could point into the wrong essay.

#### Internal links and package validation

The final run 642 artifact was downloaded and inspected as an EPUB ZIP package. Checks confirmed:

- The first three Contents entries are exactly Front Cover, Half Title Page and Full Title Page; there is no additional duplicate book-title entry.
- The EPUB 3 navigation and legacy NCX contain matching labels and destinations.
- Notes destinations point to the corresponding Foreword or essay document.
- 98 semantic footnote references and 92 backlinks were found in the generated XHTML.
- No broken internal XHTML file or fragment links were found.
- The EPUB ZIP archive passed its integrity test.
- The custom epub.css is included, and the package declares rendition:layout as reflowable and rendition:spread as none.

#### Repository changes and build

The consolidated changes were made in:

- ebook/edrl-ii/epub/build.py
- ebook/edrl-ii/epub/front-matter.md
- ebook/edrl-ii/epub/epub.css

The latest relevant commits are a44ce4e (NCX synchronisation), a1bdeeb (Notes hierarchy and footnote semantics), e3dd9c1 (Contents insertion point), ba83f3d (preserve front matter while removing the generated title), 129bc64 (separate title leaves), d438e59 (remove the redundant generated title heading), f8b96f2 (front-matter styling), and 714a6a0 (keep front matter in one reflowable section).

GitHub Actions run **642**, **Build EDRL II EPUB preview**, completed successfully. Its artifact is edrl-ii-epub-preview-642, containing edrl-ii-preview-642.epub.

The print builder and print workflow were not changed. No Cloudflare dashboard, configuration or deployment was accessed or changed.
#### Remaining reader-level check

The EPUB package, navigation, footnote links and internal anchors have been checked programmatically. The final visual behaviour of the no-spread and page-break settings still needs confirmation in Foliate itself, because reading systems can interpret pagination hints differently. Run 642 is therefore the current corrected review proof, not a final publication-approved edition.

### 23 November 2026 - review hand-off for EPUB preview 642

The corrective work was carried through a series of GitHub Actions builds, from the initial corrective preview at run 631 to the consolidated preview at run 642. The successive builds were used to catch and correct problems in the builder and generated EPUB; they were not eleven separate features or eleven independent rounds of editorial review. Some intermediate builds exposed defects in the correction code itself, which were fixed before the final run.

The final consolidated pass brought together the following work:

- Applied the dedicated EPUB stylesheet and removed the generic Pandoc heading page-break rule.
- Corrected the front-matter structure, keeping the half-title and full title page distinct while avoiding unnecessary XHTML splitting and a duplicate generated title.
- Rebuilt the visible Contents and EPUB 3 navigation, including Front Cover, Half Title Page and Full Title Page, and set the start-of-content landmark at the first essay.
- Added reflowable/no-spread rendition metadata and title-page break hints, without copying paperback recto/verso pagination into the EPUB.
- Removed unwanted website introductory copy and redundant article-level Contents material from Essays 1 and 6, and repaired internal fragment-link handling.
- Improved the Publication Information panel, author portrait presentation, Cittar Gnanakkovai attribution and Foreword sign-off.
- Added and organised Notes headings, retained the Foreword notes, and applied semantic superscript, footnote-reference and backlink markup.
- Rebuilt the legacy EPUB 2 NCX from the final EPUB 3 navigation so that its labels and destinations agree.
- Checked the generated package for internal file and fragment links, navigation destinations and ZIP integrity.

Run 642 completed successfully and produced the review artifact `edrl-ii-epub-preview-642`, containing `edrl-ii-preview-642.epub`. This is the file now being handed over for the user's reading and visual review. No further build should be started merely to continue polishing speculatively; the next changes should be based on issues actually found while reviewing this artifact.

The work was confined to the EPUB builder, front matter, EPUB stylesheet and the documentation record. The paperback print builder and print workflow were left untouched. No Cloudflare dashboard or configuration was accessed or changed.

### 23 November 2026 - Foreword notes, navigation labels and reading styles

A further review of the EPUB preview identified three issues: the Foreword displayed an empty Notes heading instead of its two notes; the Contents/navigation label for the essay section "Sony!" included its footnote number; and the reading styles needed to be checked against the print design without importing print-only layout rules.

The following EPUB-only changes were made:

- Removed the manually authored Notes heading from the Foreword source while retaining both footnote definitions. The EPUB builder now converts those two definitions into an explicit, semantic endnotes section, with numbered references and return links.
- Added a build check that stops the EPUB build unless both Foreword notes are present in the generated EPUB.
- Corrected navigation text extraction so a linked superscript footnote marker is excluded from a heading label. The section remains "Sony!" in the Contents; its footnote number is not part of the label.
- Updated the EPUB stylesheet to justify ordinary body paragraphs, add paragraph separation, retain centred poem blocks and their line spacing, and increase the inset for block quotations. These are reflowable EPUB styles, not fixed print-page settings.
- Extended the Notes heading styling to cover both H2 and H3 headings.

No font family or font-size system was changed. No print builder, print source, essay source, Cloudflare configuration or deployment was changed.

The changes were made in `ebook/edrl-ii/epub/build.py`, `ebook/edrl-ii/epub/epub.css` and `ebook/edrl-ii/epub/content/foreword.md`. The Foreword text and both footnote definitions remain in the EPUB-specific source.

GitHub Actions run **657**, **Build EDRL II EPUB preview**, completed successfully. Its artifact is `edrl-ii-epub-preview-657`. The build log confirms that both Foreword notes were rendered, EPUB navigation was rebuilt with 96 entries, and the EPUB package checks passed. Runs 655 and 656 did not pass; the validation and note-generation issues exposed by those attempts were corrected before run 657.

The current review file is therefore run 657, not run 642. Visual appearance still needs to be checked in the reading application. In particular, paragraph justification and poem alignment can be affected by reader-specific stylesheet handling, and the acknowledgement alignment issue seen in the screenshots has not been declared resolved by the package checks.

### 23 November 2026 - alignment corrections and signature-classification fix

The subsequent visual review of EPUB preview 658 showed that the Acknowledgement paragraph mentioning Dr. Y. T. Vinayaraj was still being right-aligned. Inspection of the EPUB builder identified the cause: the signature-detection code searched all front-matter paragraphs for the name and treated any paragraph containing it as the Foreword sign-off. The Acknowledgement therefore received the signature CSS class by mistake.

The following additional corrections were made:

- **Body alignment:** changed the EPUB's default body text alignment from justified to left-aligned. This applies to ordinary prose, including the Editor's Note and Acknowledgement. The change follows the accessibility-first reading approach selected for this reflowable EPUB; it does not alter the paperback print layout.
- **Poem alignment:** added an explicit `text-align: center` rule to individual paragraphs inside `.poem`, in addition to centring the poem container. This ensures that each poem line is centred rather than relying only on the wrapper's alignment.
- **Foreword signature detection:** narrowed the builder's signature detection to paragraphs inside the Foreword section. Acknowledgement paragraphs that mention Dr. Vinayaraj are no longer classified as signatures and should follow the ordinary left-aligned body style.
- **Preserved existing settings:** no font family, font size, source wording, poem line spacing, stanza spacing, front-matter hierarchy or unrelated EPUB styling was changed in this correction.

The changes were made in two EPUB files:

- `ebook/edrl-ii/epub/epub.css` - left-aligned body text and explicit centring of poem paragraphs.
- `ebook/edrl-ii/epub/build.py` - restrict Foreword signature classification to the Foreword section.

#### Build verification

- GitHub Actions run **658** completed successfully after the stylesheet alignment changes. Its artifact is `edrl-ii-epub-preview-658`.
- The screenshot review of run 658 then exposed the Acknowledgement alignment defect described above.
- The builder's signature-classification scope was corrected in commit `fdebca59`.
- GitHub Actions run **659**, **Build EDRL II EPUB preview**, completed successfully after that correction.

Run 659 is the latest generated EPUB preview. The build success confirms that the EPUB workflow completed; it does not by itself prove the final visual alignment in every reading application. The specific intended presentation is: ordinary prose left-aligned, poem lines centred, and only the actual Foreword sign-off right-aligned. No further screenshot should be needed to identify the cause of the Acknowledgement issue; any remaining verification should be performed against the generated EPUB itself.

No print builder, print source, print workflow, essay source, Cloudflare configuration or deployment was changed.

### 23 November 2026 - poem line spacing and relative spacing review

A further review considered whether the EPUB should use print-style point measurements or relative CSS units, and whether poem line spacing should match ordinary prose. The decision was to use relative `em` measurements for spacing and retain unitless line-height values, which scale with the active font size. No point (`pt`) measurements were introduced.

The following EPUB-only stylesheet change was made:

- **Poem line spacing:** changed from `1.45` to `1.55`, matching the ordinary body line-height.
- **Stanza separation:** retained at `1.1em`. This remains clearly greater than the ordinary paragraph gap of `0.65em`; it was not reduced.
- **Space around poems:** retained at `1.35em` above and below.
- **Ordinary prose:** retained at `1.55` line-height, `0.65em` paragraph separation and `1.15em` first-line indentation.
- **Block quotations:** inspected and left unchanged. The outer quotation retains `1em` vertical and `2em` horizontal margins. Paragraphs inside it retain `0.55em` bottom spacing, with no extra bottom margin on the final paragraph. The quotation's existing structural and alignment behaviour was not altered.
- **Other typography and layout:** no font family, font-size system, heading spacing, table styling, title-page styling, signature handling, page-break rules or other unrelated CSS was changed.

The change was limited to the `line-height` declaration for `.poem p` in `ebook/edrl-ii/epub/epub.css`. The print builder, print stylesheet and print workflow were not touched. No Cloudflare configuration or deployment was accessed or changed.

Commit `695218b` records the stylesheet update. No EPUB build was triggered; the change is recorded as a source-level correction, not as a newly generated or visually verified preview.

### 23 November 2026 - publication information, portrait and epigraph refinements

The EPUB was reviewed again in Foliate using the generated preview. The review focused on the Publication Information page, the author's archival portrait and the Cittar Gnanakkovai epigraph. The EPUB workflow was also narrowed so that edits to the original AMAA source pages do not trigger unnecessary builds.

#### EPUB workflow trigger scope

- Updated `.github/workflows/build-edrl-ii.yml` so automatic builds are triggered by changes under `ebook/edrl-ii/epub/`, changes to `ebook/edrl-ii/manifest.yml`, or changes to the EPUB workflow itself.
- Removed the nine AMAA source pages and the shared `ebook/edrl-ii/foreword.md` from the trigger list. Editing those source pages alone no longer starts an EPUB build.
- Retained manual workflow dispatch.
- The workflow change was committed separately as part of the EPUB-only workflow adjustment. The subsequent EPUB-specific changes triggered the preview build as intended.

#### Publication Information

The Publication Information section was expanded using relevant publication data and credits from the paperback production source, without importing its print layout or print-only details. The existing EPUB fields were retained, and the following information was added:

- Contact: publications@sunilabraham.in
- Cover illustration concept: Ezme Davis
- Cover design: Herbert Paul
- Typesetting: Tito Dutta
- Publication occasion: the thirtieth death anniversary of A. M. Abraham Ayrookuzhiel
- Source attribution explaining that the essays first appeared in various journals and other publications, with original publication details on each essay's opening page
- A digital production note recording the use of Python, Pandoc and EPUB 3, with source files and production code managed on GitHub and automated builds run through GitHub Actions

Print-only information was excluded: the printer, paperback ISBN, printed price and print coordination credit. The paperback layout and print builder were not copied or changed.

#### Author portrait and epigraph presentation

The author portrait and the Cittar Gnanakkovai epigraph were given distinct presentation in the reflowable EPUB:

- The author's portrait now starts on a separate reader page, with its caption below the image.
- The epigraph starts on its own separate reader page rather than appearing at the top of the Publication Information page or sharing a page with the Foreword.
- The epigraph is marked as both a poem and an epigraph. Its individual verse paragraphs are centred.
- The attribution remains right-aligned beneath the poem.
- Added responsive top spacing of `16vh` to give the poem breathing room and position it lower on the epigraph page.
- The Foreword continues to start on a fresh reader page.

These are EPUB page-break and spacing hints, not fixed paperback page dimensions or recto/verso instructions. Reading applications may interpret pagination hints differently, and the final appearance remains subject to reader-level review.

#### Files changed and build verification

The publication-information and epigraph-markup changes were made in:

- `ebook/edrl-ii/epub/front-matter.md`
- `ebook/edrl-ii/epub/build.py`
- `ebook/edrl-ii/epub/epub.css`

The separate-page portrait and epigraph presentation was then implemented in `ebook/edrl-ii/epub/epub.css`.

GitHub Actions **run 668**, **Build EDRL II EPUB preview**, completed successfully and produced the next EPUB preview. The successful build confirms that the workflow completed; the portrait placement, vertical epigraph position and alignment should still be judged in the reading application.

The work was confined to EPUB production files and its workflow/documentation. No essay source, paperback print builder, print workflow or Cloudflare configuration was changed.

### 23 November 2026 - centralised EPUB styling and final EPUB build

A further source-level audit was carried out after the latest visual review. The aim was to keep presentation rules in the dedicated EPUB stylesheet rather than scattering them across the Python builder and individual essay files. This makes the EPUB easier to maintain and ensures that visual corrections can be made centrally without changing the essay wording.

#### Styling and source clean-up

- Removed presentation-related inline style attributes from `ebook/edrl-ii/epub/build.py`, including the Foreword sign-off and generated endnotes. Their presentation is now controlled through the EPUB stylesheet.
- Removed embedded `<style>` blocks from Essays 4, 5, 8 and 9 in the EPUB-specific content copies.
- Removed inline font-weight styling from table header cells in Essay 6.
- Added a central stylesheet rule in `epub.css` for row-heading table cells, preserving their normal font weight without inline markup.
- Kept the existing EPUB page-break rules and the established reflowable reading structure.
- Left the original AMAA article pages and the paperback print builder and print stylesheet untouched.

The changes were confined to the EPUB production files and their book-local essay copies. The purpose was to separate content and semantic markup from presentation: the Markdown and builder supply the structure, while `epub.css` controls the visual treatment.

#### Final build and hand-off

GitHub Actions run **717**, **Build EDRL II EPUB preview**, completed successfully against the final commit `9daf6a7`. The generated EPUB was retrieved from the workflow artifact and extracted as an individual `.epub` file for direct reading on mobile; the user was given the EPUB itself, not the ZIP archive.

This is the generated EPUB from the latest successful build. Build completion confirms that the workflow succeeded; it does not replace the remaining reader-level visual review or constitute final publication approval.

The work did not change the paperback print builder, print workflow, original AMAA essay pages, Cloudflare configuration or deployment.

### 25 November 2026 - EPUB accessibility and final alignment decisions

The EPUB reading styles were reviewed against accessibility guidance and the distinction between reflowable electronic publishing and fixed-layout print production. The purpose was to settle the remaining alignment decisions and avoid carrying print conventions into the EPUB without considering their effect on readers.

#### Alignment decisions

- **Ordinary EPUB prose:** left-aligned by default, rather than fully justified. This applies to the Foreword, Editor's Note, Acknowledgement, essays and other ordinary paragraphs.
- **Poems:** centred, with individual poem paragraphs explicitly centred rather than relying only on the alignment of the outer poem container. Existing poem line spacing and stanza spacing are retained.
- **Signatures and attributions:** right-aligned only where they are genuine sign-offs or attributions. The Foreword signature detector must be scoped to the Foreword and must not classify an Acknowledgement paragraph merely because it mentions Dr. Y. T. Vinayaraj.
- **Block quotations and headings:** retain their own structural styling; they are not to inherit signature alignment.
- **Reader control:** avoid forcing a typeface, font size, colours or other presentation choices that should remain adjustable in the reading application.

The decision for the EPUB is therefore left-aligned prose, centred poems and right-aligned genuine signatures. The paperback print edition remains a separate production format; its justified typography is not changed by this EPUB decision.

#### Accessibility guidance considered

The discussion considered WCAG 2.2 Success Criterion 1.4.8 (Visual Presentation), which is a Level AAA criterion. It includes a requirement for a mechanism to present text without full justification, alongside other presentation conditions such as line spacing, paragraph spacing, line width and text resizing. This criterion does not mean that every EPUB must universally default to left alignment; it does support providing a non-justified presentation. Left alignment was selected as the default for this project because it is a straightforward, reader-friendly choice for a reflowable edition.

The EPUB Accessibility 1.1 specification and DAISY accessible-publishing guidance were also considered. The practical production principle is to use semantic structure, preserve reader overrides, and validate both the EPUB package and its actual reading behaviour. A successful build alone does not establish visual or accessibility conformance.

#### Production and quality-control decisions

The following process was agreed for remaining EPUB corrections:

1. Inspect the actual generated EPUB, including its XHTML, CSS, navigation and package metadata, before changing source files.
2. Make only changes that are necessary for the identified EPUB defect and supported by the source inspection.
3. Do not copy print-only controls such as fixed page geometry, recto/verso rules, print folios or Typst page-composition settings into the reflowable EPUB.
4. Validate the builder and generated output before triggering a GitHub Actions build. Do not use repeated production builds as the debugging process.
5. After a consolidated correction, run one final EPUB build and inspect the resulting artifact. Use EPUBCheck and Ace by DAISY as appropriate, followed by a reader-level review.
6. Do not ask the user to repeatedly upload the same screenshots when the relevant source and generated EPUB can be inspected directly.

#### Current implementation status

The code corrections already recorded in the 23 November entry remain the implementation baseline:

- `ebook/edrl-ii/epub/epub.css` sets ordinary body text to left alignment and explicitly centres individual poem paragraphs.
- `ebook/edrl-ii/epub/build.py` limits Foreword signature classification to the Foreword section, preventing the Acknowledgement paragraph mentioning Dr. Vinayaraj from receiving the signature class.
- GitHub Actions run **659** completed successfully and produced the latest preview at the time of this record.

No additional source or build change was made as part of this standards discussion. No font family or font-size change was authorised. The paperback print builder, print workflow and Cloudflare configuration remain untouched. Run 659's successful completion is not, by itself, a claim that every visual and accessibility check has passed.


### 23 November 2026 - acknowledgement consolidation and EPUB build verification

The Editor's Note and Acknowledgement were reorganised to match the intended book sequence and the existing print source, while keeping the EPUB implementation independent of the print production files.

- Consolidated the Editor's Note and Acknowledgement in `ebook/edrl-ii/epub/content/editor-note.md`.
- Kept **Acknowledgement** as a separate second-level section (`## Acknowledgement`), following the Editor's Note, rather than treating it as a subsection of the Editor's Note.
- Placed the editor's signature at the end of the Acknowledgement, after its text.
- Removed the separate acknowledgement insertion marker from `front-matter.md`. The builder now inserts the combined source at the Editor's Note marker.
- Removed the builder logic that separately loaded `acknowledgement.md`, and deleted that now-redundant file.
- Updated this production record to reflect the consolidated source arrangement.

A harmless comment-only change was then made to `ebook/edrl-ii/epub/build.py` to trigger the existing EPUB GitHub Actions workflow. It did not change the builder's behaviour.

GitHub Actions run **729**, **Build EDRL II EPUB preview**, completed successfully. This confirms that the EPUB build and validation workflow ran successfully and produced its numbered preview artifact. The artifact has not yet been downloaded or visually reviewed; no claim is being made here about the final appearance of the generated EPUB.

All changes in this step were confined to the EPUB sources, EPUB builder, and this documentation record. The paperback print builder, print stylesheet and print workflow were not changed.

## Third-stage plan: Digital PDF production

The EPUB work is being paused at this point. It is not being abandoned or declared complete; it will be resumed later, after the digital PDF work has progressed. The successful EPUB workflow run **729** provides a working build checkpoint, but its artifact has not yet undergone the next visual review.

The immediate focus is a separate **digital PDF** edition. It will be developed by cloning the existing Typst-based print production files and then adapting that copy for digital reading. The existing paperback print production process must remain independent and unchanged.

### Agreed production sequence

1. **Update the covers.** First replace or revise the front and back covers using the versions prepared before the book was submitted to the press.
2. **Verify the print edition.** Run the existing print build and inspect the resulting PDF to confirm that the revised covers appear correctly. This establishes the current press-ready PDF as the reference output. The existing print workflow configuration will not be edited.
3. **Create an independent digital PDF folder.** Copy the required Typst source, templates, assets and build script into a new folder under `ebook/edrl-ii/`. The copied files will form the basis of the digital edition.
4. **Test the untouched copy.** Run the copied build before making any digital-specific changes. Compare its output with the existing print PDF to establish that the copied pipeline reproduces the same print file. This is an essential checkpoint: do not proceed to adaptation until the clone is confirmed to work independently.
5. **Adapt the digital copy.** Make the agreed digital-specific changes only in the new folder. These include removing print-only blank pages, replacing paperback publication information with the digital PDF details, removing the binding gutter by using equal left and right margins, and retaining the established typography, running headers, contents, footnotes, tables and poems wherever appropriate.
6. **Add a separate GitHub Actions workflow.** Create a new workflow for the digital PDF preview, provisionally named **Build EDRL II digital PDF preview**. It will build from the new digital folder and produce its own preview artifact.

### Intended separation of production files

The proposed folder arrangement is:

```text
ebook/edrl-ii/
├── print/
│   ├── build.py
│   └── existing print sources, templates and assets
│
└── digital-pdf/
    ├── build.py
    ├── templates/
    ├── assets/
    └── digital-specific sources and configuration
```

The exact files and dependencies to copy will be confirmed by inspecting the existing print build before creating the folder. The diagram records the intended separation, not a claim that the new folder already exists.

### Protection of the existing workflows

- The existing **Build EDRL II print preview** workflow and its configuration will not be modified.
- The print builder and its source files will only receive the cover updates that are verified through the existing print build; digital-specific changes will not be made there.
- The new digital PDF build will use the independent copy.
- The existing EPUB workflow will remain separate. EPUB work is paused, not removed, and can resume later.

The key validation rule is to prove that the untouched copy reproduces the existing print PDF before changing its layout or publication details. This makes it possible to distinguish copying problems from digital-format changes and protects the working print production pipeline.

No digital PDF folder, digital-specific source changes or new PDF workflow are claimed to have been created yet. This section records the agreed plan for the third stage.

## See also

- [E-book Export: A. M. A. Ayrookuzhiel](/amaa/30-ebook-export/) - first-stage export plan and production history.
- [Print Book Production: Essays on Dalits, Religion and Liberation II](/amaa/30-print-book-production/) - separate paperback production documentation.
- [Editorial Source Audit](/amaa/30-editorial-source-audit/) - first-stage editorial source audit.
- [Editorial Source Audit: Second Stage](/amaa/30-editorial-source-audit-second-stage/) - second-stage source comparison record.

{% include navbox-amaa.html %}