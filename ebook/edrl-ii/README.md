# E-book production: Essays on Dalits, Religion and Liberation II

This directory contains a direct-to-main production workflow for the EDRL II editorial preview. It does not change the original essay pages.

## Current preview scope

- Nine full-text essays selected exclusively from the TSAP category "Writings not in Essays on Dalits, Religion and Liberation".
- Essays arranged by original publication date, oldest first. The relative order of the two 1988 works remains provisional because one publication date is known only to the year.
- The EPUB is designed independently as a reflowable EPUB 3 publication. Its reading order begins with a dedicated cover, followed by one title page, publication information, author portrait and epigraph, Foreword, Editor's Note, Acknowledgement, About the Author, linked Contents and the nine essays. It does not reproduce print pagination, half-title pages, blank versos or print page-breaks. All nine essays and all front-matter text are copied into `epub/content/` as book-local source files. The EPUB builder reads only these copies; it does not read the live article pages, the paperback PDF, or the print builder.
- Editor: Tito Dutta. Project website: https://sunilabraham.in. Planned publication date: 29 November 2026.
- The e-book ISBN is 978-93-345-1180-2. The paperback ISBN must not be used for the EPUB.
- The front matter is a preview, not a final rights/copyright page. Do not publish the preview as a final edition.
- The book-local snapshots are the EPUB's content source of truth for this edition. Later edits to the website articles do not silently alter this book.

## Files

- `manifest.yml`: ordered essay selection, source paths and original publication details.
- `epub/front-matter.md`: EPUB-specific title page, publication details, front-matter sequence and linked Contents. The cover is embedded separately as the EPUB cover image.
- `epub/content/`: independent text snapshots for the nine essays, Foreword, Editor's Note, Acknowledgement and About the Author.
- `epub/metadata.yml`: EPUB bibliographic metadata.
- `epub/epub.css`: reflowable EPUB styling and front-matter composition rules.
- `epub/build.py`: extraction, manuscript assembly, note-integrity checks, EPUB 3 cover and navigation generation, and package validation. This workflow builds an EPUB only; it does not generate a PDF.
- `epub/build.sh`: local launcher.
- `epub/output/`: generated manuscript and preview files; build products are not committed by default.

## Build locally

From the repository root:

```bash
python3 ebook/edrl-ii/epub/build.py
```

Or:

```bash
bash ebook/edrl-ii/epub/build.sh
```

Requires Python 3 and Pandoc.

## Automated build

The GitHub Actions workflow at `.github/workflows/build-edrl-ii.yml` runs on relevant pushes and can also be started manually from the Actions tab. The downloadable artifact contains the generated EPUB preview. Artifacts are retained for 30 days, so download and retain a reviewed copy. The automated workflow also runs EPUBCheck against the generated EPUB and fails the build if EPUB conformance errors or warnings are reported.

## Quality assurance

The script checks that all nine manifest sources exist, each extraction is substantial, footnote reference/note counts are not reduced, the EPUB ZIP/package is readable, its title metadata is present, and it contains enough XHTML chapters. These are automated safeguards, not a substitute for editorial proofing or a full EPUBCheck validation.

Before publication, inspect all essays against the source, check note links and all references, test the cover, contents and return links plus EPUB navigation and reflow in actual reading applications, validate with EPUBCheck, and proof the EPUB in more than one reading application. Confirm whether a foreword or editor's note will be included, and approve the final rights/copyright statement and bibliographic details. Never claim the book is ready for publication based only on a successful build.
