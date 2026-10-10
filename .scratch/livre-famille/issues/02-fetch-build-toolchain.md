Type: task
Status: resolved

# Fetch the build toolchain and prove French renders

Blocks: [Render font candidates and compare them in the PDF](05-font-rendering-prototype.md),
[Choose the typeface and the type scale](06-typeface-and-type-scale.md), and
[Verify that the source text survives into the PDF](08-verify-text-survives-into-pdf.md).

## Question

Standing up the toolchain this map assumes, so that no later layout decision has to be
taken blind. Nothing here is a design decision — it is the precondition for making them.

## Checklist

- [x] Install **Typst**. There is no LaTeX, Typst, pandoc, ImageMagick or LibreOffice on
      this machine, and no system package manager (no apt, dnf, pacman or flatpak binary).
      `uv` is at `~/.local/bin/uv` but is **not on `PATH`** — a future session will not find
      it either, so the install must not depend on `PATH` being set. The network reaches
      GitHub, PyPI and fonts.google.com, so a static Typst binary is fetchable. Confirm it
      runs.
- [x] Add a **`.gitignore`**, and put the engine and any fetched binary in a location it
      covers. "Decide where it lives so it is never committed" is a decision with no teeth
      until something enforces it.
      *(Corrected: this item was written when the repo had no `.gitignore`. One now exists
      and already covers the source material; this ticket extended it to the toolchain,
      build output and Python bytecode.)*
- [x] Establish a **repeatable install** recorded in the repo — a pinned version, not
      `latest` — so the book rebuilds identically on another machine in ten years. The
      mechanism is unspecified on purpose; pick what is simplest to reproduce.
- [x] **Provision font candidates; do not choose one.** The typeface decision belongs to
      [Choose the typeface and the type scale](06-typeface-and-type-scale.md), informed by
      [Render font candidates and compare them in the PDF](05-font-rendering-prototype.md).
      Install:
      - **EB Garamond** (SIL OFL, redistributable, true italic, complete French coverage) —
        the strongest candidate, fetched over the network.
      - **TeX Gyre Pagella** — already installed locally, a Palatino-class old-style serif.
      - **TeX Gyre Schola** — already installed locally, a Century-class old-style serif.

      Two notes, both load-bearing. **There is no `Libertinus Serif` on this machine** — an
      earlier draft of this ticket named it as a fallback and was wrong. And `Apple Garamond`
      is installed but is a **licensed Apple font**: not redistributable, and it lacks `€`,
      narrow no-break space and `U+2116`. Do not build on it.

- [x] Decide **how the font reaches the build reproducibly**: either commit the OFL-licensed
      OTF into the repository, or fetch it from a pinned URL with a checksum check. This is
      the difference between a build that reproduces in ten years and one that silently
      changes. Do not leave it implicit.
- [x] Prove **French renders correctly**: accented capitals (`É`, `À`, `Ç`), `œ` and `Œ`,
      guillemets with correct spacing, and **French hyphenation rather than English** —
      hyphenation is the load-bearing one, not the glyphs. Note that the ODT has **zero**
      `fo:language` attributes, so its text carries no French tagging; this must be supplied
      at build time, and doing so is metadata, not an alteration of the source text.
- [x] Confirm the build can place a JPEG by path and scale it without re-encoding loss, and
      report the effective dpi of a sample placement, so the resolution ceiling in the map's
      Notes is confirmed rather than assumed.
- [x] Decide **who owns colour management**, and record the finding either way. Typst cannot
      emit PDF/X or CMYK — its only print option is PDF 1.7 with a bleed box — and this
      machine has no Ghostscript and no package manager to obtain one. The question is
      whether a Ghostscript pass is installable here at all, or whether the print shop owns
      colour outright. **This currently has no owner**, and if it is forgotten the book
      ships as a file no shop accepts, discovered after all the design work is done.

## Answer

Delivered. The engine, the pins, the fonts and the build entry point exist, and the
build is asserted by a test suite at the one agreed seam.

### The finding that would have silently broken the book

**Typst only feeds its hyphenation engine from the document-level language.** Setting
`lang` per element — `#text(lang: "fr")[…]` — changes justification but leaves
hyphenation patterns unswitched. The book would have set in English rules while looking
correctly French at every casual glance.

Verified by bisection: with `lang` per element, French and German break points were
identical (German `Bundeskanzleramt` broke `Bundeskanzler-/amt`, which is not a German
compound break). With `#set text(lang: …)` globally, the two languages diverge. The build
sets it globally, and the suite asserts the built PDF declares `/Lang(fr)`.

Worth knowing for the font prototype: French and English patterns agree on most of this
book's vocabulary — 30 long French words produced **zero** break-point differences. The
divergence is real but rare, so the prototype should not treat agreement as evidence the
language tag is missing.

### Decisions taken

- **Font delivery: fetch, don't commit.** Fonts are pinned to an immutable
  `google/fonts` commit SHA plus a SHA-256, and land in `.toolchain/fonts/`. A commit
  SHA cannot move, so this URL resolves to the same bytes indefinitely; the checksum
  catches corruption. Committing 1.6 MB of binaries would have grown the repo for no gain,
  given the pins reproduce the bytes exactly.
- **Colour management: the print shop owns it.** Typst's only print option is
  `--pdf-standard a-2b` (PDF 1.7 with a bleed box) — no PDF/X, no CMYK. No Ghostscript is
  installed, no system package manager can install one, no static build is published for
  it, and there is no container runtime to borrow one from. So a conversion pass on our
  side is not obtainable here. We ship fonts embedded, TrimBox set and MediaBox carrying
  the bleed; conversion to PDF/X happens at the printer. **This is the safe default anyway**
  — shops routinely prefer their own conversion.
- **Typst emits no `/BleedBox`.** The MediaBox *is* the bleed box: 151.0 × 216.0 mm around
  a 148.0 × 210.0 mm trim, with 0 mm at the spine and 3 mm on the other three sides.
  Measured, not assumed, on both mirrored parities.

### Measured, not assumed

| Facts | Value |
|---|---|
| Best photograph at full text-block width | `bateau filleuls` at 2060 × 1526 px, placed 120.0 mm wide = **436 dpi** |
| Photograph embedding | JPEG passes through **byte-for-byte** (388,513 bytes verbatim, `DCTDecode`), no re-encoding |
| French characters in the PDF text layer | all 28 in the required repertoire present |
| Fonts embedded | 3 of 3 descriptors carry a font program |

**CORRECTION — reproducibility was not real when this ticket was first resolved.** The
claim of a byte-for-byte reproducible build was checked twice inside the same second and
passed. Typst stamps `/CreationDate` and `/ModDate` into the PDF, so every build was in
fact unique; the check simply could not see it. The extraction ticket caught it when the
two builds happened to straddle a second boundary. The build now pins
`SOURCE_DATE_EPOCH`, and reproducibility is verified across a second boundary rather than
within one.

The 436 dpi is the upside of the resolution ceiling the map records. A 2060 px photograph
placed across the text block is comfortably printable; the constraint bites at full-bleed
A5, not at text-block width.

### Two bugs the tests caught, both silent

- **A missing trailing newline in the lock file** made the `while read` loop drop the last
  font — the italic silently never installed, and the install still reported success. Fixed,
  and the loop now tolerates a final line without a newline.
- **The proof page under-exercised the font.** It contained the accented capitals and `Œ`
  but no lowercase `ê ë î ï ô ù û` and no lowercase `œ`, so the suite failed on characters
  the book would need and the proof never contained. The test was right; the page was wrong.
  The repertoire line now exercises the full set — including German-diaeresis letters, since
  this family has Stalag and prisoner-of-war correspondence in its history and names of
  German origin can surface anywhere in it.

### What this leaves open

- **No PDF text extraction still.** There is no `pdftotext`, no `mutool`, no Ghostscript
  and no package manager. The suite therefore reads the PDF with a small stdlib reader
  (`tests/pdfread.py`) that inspects page boxes, font programs, the `/ToUnicode` CMap and
  image placement. Reading the *text* back out is
  [Verify that the source text survives into the PDF](08-verify-text-survives-into-pdf.md),
  which still has to establish whether it is achievable at all.
- **The build has no fidelity assertion yet.** `./build.sh` green-lights a book of
  invented prose, because that is all there is until the source text is extracted. This
  is the spec's sharpest requirement and it is **not** satisfied by this ticket — it
  belongs to the extraction ticket, and the suite should be treated as incomplete until
  it is.
- **The 40-page lower bound of the binding range is not asserted.** The upper bound (828)
  is. Asserting the floor today would leave the suite permanently red for a condition that
  is currently correct — the book is two pages. It must be asserted once source text lands.
- **Typst embeds fonts as CID-keyed subsets with no `cmap` table**, so the embedded font
  program cannot answer "which characters are here". Glyph coverage is asserted against the
  `/ToUnicode` CMap instead — which is also what makes the book searchable and copy-pasteable,
  so the test earns its place twice.
- **TeX Gyre Pagella and Schola are pinned by checksum, not by fetchable source.** CTAN
  serves an unversioned path and the GitHub mirrors 404, so they are verified against the
  exact files on this machine and copied into the toolchain. If one of them is ever *chosen*,
  it needs a real pin first: a system font is not a reproducible dependency.
- **A caption is currently typed into the book source by hand**, which the glossary forbids.
  The photograph record it should be generated from does not exist yet. Flagged in the source
  rather than quietly kept.
- **The typeface and type scale are provisional but present** (EB Garamond at 10.5/13 pt).
  The spec puts both out of scope for this slice; they are marked provisional in the source
  and choosing them belongs to [Choose the typeface and the type scale](06-typeface-and-type-scale.md).
- **Photograph filenames still contain spaces and accents.** The build works around it with a
  root-relative path; the consolidation ticket's `YYYY_slug.jpg` scheme retires it.
- **The build requires `pictures/`.** It is gitignored, so a clone without it cannot build.
  Bootstrap was verified from a clean copy of the tracked files **plus** the gitignored
  photographs — not from tracked files alone, which fails on the missing image.

### What review changed

The work was reviewed on two axes and the review found real defects, all now fixed:

- **A test that could not fail.** The page-purity check looked for `Tj`, but Typst emits
  only `TJ` arrays, so it counted zero characters and passed no matter what was put on the
  page. It now parses both operators and counts real glyphs, and was verified by
  injecting a violation: it fails at 347 characters and passes at 47.
- **A dpi figure measuring the wrong image.** The test took the widest placement on a page
  rather than the placement of the image under test.
- **An unpinned font in the build.** A raw-text span in backticks made Typst fall back to
  system DejaVu Sans Mono, so output depended on the machine. Removed, and a test now fails
  if any font in the PDF is not pinned in the toolchain — also verified by injection.
- **Two candidates never provisioned.** Pagella and Schola were assumed present from the
  system rather than provisioned. Now pinned and copied into the toolchain.
- **A silently dropped font.** A missing trailing newline in the lock file made the install
  loop skip the italic, while still reporting success.