# Livre de famille — map

Type: map
Status: open

## Destination

A print-ready A5 *livre broché* PDF and the build source that generates it, both in this
repo. The ODT's source text reproduced character-for-character and set as a literary book;
photographs on their own pages; every photograph in the book dated and captioned.

## Notes

**Domain**: a French family-history book. Read `GLOSSARY.md` before laying out anything —
*source text*, *caption*, *page furniture* and *photograph* are not interchangeable, and
the difference between them is what keeps the book from being a scrapbook.

**Skills**: every session calls `grilling` and `domain-modeling`. The family tree is a
`prototype` ticket.

**Standing constraints** — settled, do not relitigate:

- Source text is never altered. Captions and page furniture are new text.
- A page carries either source text or photographs, never both. A caption may share its
  photograph's page.
- Every photograph in the book is dated and carries names.
- A5 portrait, 148 × 210 mm, perfect-bound paperback.
- The ODT's own images and image placement are discarded. Its embedded files are preserved
  as candidates in `pictures/_from-odt/`.

**Build**: Typst with a French text face, fetched over the network. The binary is never
committed.

**Known facts** (established 2026-10-10, do not re-derive):

- Source text is 17,354 words, 1,248 paragraphs, ~50% of them empty. Currently 68 pages
  on US Letter with conversion junk typography.
- The body outline is destroyed; the 56 real headings survive only in the ODT's table of
  contents. The table of contents will be regenerated, so its 56 entry titles are the
  recovered structure.
- No photograph in `pictures/` reaches 300 dpi at full-bleed A4. The best is 189 dpi. The
  smallest, `Bernadette Christian et Christiane2.jpg`, is 232 × 350 px — about 31 dpi
  full-bleed. This is why photographs get their own pages: it is the only way they hold up.
- 15 of the 18 files in `pictures/` carry no date in EXIF. Dates must come from documents
  and from the family's memory.
- No photograph carries an ICC profile.
- The environment has no LaTeX, Typst, pandoc, ImageMagick or LibreOffice, and no system
  package manager. `uv`, network access and fontconfig are available.
- **Typst cannot emit PDF/X or CMYK** — `--pdf-standard a-2b` is its only print option. A
  Ghostscript pass or the print shop owns colour management. The cover width stays
  provisional until a printer supplies its own spine figure.

## Decisions so far

<!-- the index: one line per closed ticket, enough to judge relevance, then zoom the link
     for the detail the ticket holds -->

- [What does a perfect-bound A5 book physically require?](issues/01-broche-layout-requirements.md):
  15 mm mirrored gutter, 13 mm outside, 120 × 178 mm text block, 3 mm bleed at zero at the
  spine; spine = pages × 0.0572 mm with no spine type under 7 mm; cover is
  `(302 + spine) × 216 mm` built last. Findings in
  [`docs/research/broche-layout-requirements.md`](../../docs/research/broche-layout-requirements.md).
- [Fetch the build toolchain and prove French renders](issues/02-fetch-build-toolchain.md):
  Typst 0.15.1 and three candidate faces pinned by version and SHA-256, fetched rather than
  committed. **Hyphenation only follows the document-level language** — a per-element `lang`
  looks right and silently sets English rules. Colour management belongs to the print shop:
  Typst emits no PDF/X or CMYK and no conversion tool is obtainable here. Photographs pass
  through byte-for-byte at 436 dpi at text-block width. *(Corrected: reproducibility was not real until
  `SOURCE_DATE_EPOCH` was pinned — Typst stamps the wall clock into the PDF.)*
- [Extract the source text from the ODT into a clean intermediate](issues/03-extract-source-text-from-odt.md):
  17,092 words of source text across 10 sections, 56 headings recovered from the
  document's table of contents across four levels, 26 captions discarded and each one
  individually recorded. Alt-text is metadata rather than prose, which is what makes
  three headings fused to Google Lens output readable at all. Checked by a second
  implementation that shares no code; the build fails if the two disagree.
- [Which face, at what size?](issues/05-font-rendering-prototype.md):
  **TeX Gyre Pagella, 10.5 pt on 13 pt, ragged right, French set document-wide.** All
  three candidates hyphenate `GUIMONNEAU` identically — *no typeface prevents the
  surname breaking*, so the book sets it ragged right and lets it break. Set widths
  measured: EB Garamond 89 chars, Pagella 75, Schola 71.
- [Family-tree presentation](issues/07-prototype-the-family-tree.md): the earlier
  diagram/register direction was rejected after review because alignment and parent/sibling
  relationships were unclear. Ticket 07 is reopened; Variant G tests a family register with
  each parent couple and sibling set grouped in one block. Five A5 pages, pending review.

## Not yet specified

- The picture-page grid: how many photographs to a page, and the rhythm of alternation with
  text spreads. Coarse until the consolidated set is known — one large photograph per page
  and a grid of six small ones are both still on the table, and which is right depends
  entirely on the final count and the final aspect ratios.
- Caption typography, and how caption and photograph pair on a page.
- What to do about the photographs carrying **no ICC profile** — untagged images are
  reinterpreted by whatever opens them, so the same file may print differently on two
  machines. Folds into the picture-page work once the set is consolidated.
- Front and back matter: title page, dedication, colophon, and the rules for chapter
  openings and running heads.
- The *Journal de Voyage de Christiane* — twelve day-by-day entries, 12–26 July 1971 — is
  structurally unlike the memoir chapters around it and may need its own treatment. Not
  sharp until the text is in a readable form.
- The style sheet: collapsing 68 conversion paragraph styles into the handful the book
  actually uses.

## Out of scope

- Restoring, colour-correcting, sharpening or upscaling the photographs. They are used at
  the resolution they have; a soft photograph is an honest one.
- Choosing a printer, ordering copies, or anything past a print-ready file.
