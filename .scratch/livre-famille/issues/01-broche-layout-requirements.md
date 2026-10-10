Type: research
Status: resolved

# What does a perfect-bound A5 book physically require?

Blocks: [Render font candidates and compare them in the PDF](05-font-rendering-prototype.md),
[Choose the typeface and the type scale](06-typeface-and-type-scale.md), and every later
layout decision that needs a gutter or a spine figure.

## Question

What are the hard layout constraints of a print-ready perfect-bound (*livre broché*) A5
paperback at 148 × 210 mm?

Specifically, and with sources:

- **Cover geometry.** How many millimetres does the cover wrap past the trim on each edge,
  and how is the spine width calculated from page count and paper caliper? What page-count
  range keeps the spine from becoming absurdly thick or thin?
- **Gutter.** What minimum inside margin does the binding require? Unlike a hardcover, a
  perfect-bound book sits flush to the spine, so the inner margin can be tight — but not
  zero. What is the real floor, and does mirror margins apply?
- **Head, foot and fore-edge.** Sensible minimums, and whether any of them must clear the
  binding.
- **Bleed.** Does a perfect-bound book need bleed on interior pages, and how much?
- **The file.** What does a print shop actually require — PDF/X-1a or X-4, embedded fonts or
  outlined, CMYK or a colour space with an output intent, crop marks, or none of these?
  What is the difference between the PDFs a print shop *accepts* and the one it *prefers*?
- **Text block vs cover.** Must the text block shift on the cover to account for the spine,
  and how is that expressed in the file?

Answer with concrete numbers and citations, not generalities. The answer decides the
geometry every later layout ticket inherits, so a wrong figure here is expensive.

## Answer

Full findings with sources: **[docs/research/broche-layout-requirements.md](../../../docs/research/broche-layout-requirements.md)**.

Recommended A5 *livre broché* geometry:

| | mm |
|---|---|
| Trim | 148.0 × 210.0 |
| Inside (gutter, mirrored) | **15** |
| Outside (fore-edge) | **13** |
| Head / Foot | **15 / 17** |
| Text block | **120 × 178** (≈70 characters at 10.5 pt) |
| Bleed | 3 mm top/bottom/fore-edge, **0 at the spine** |

Decisions this settles:

- **Gutter is 15 mm, and margins mirror.** Sources genuinely disagree (5 / 9.6 / 15 / 20 mm);
  15 mm is the smallest value none of them rejects, and 20 mm would cost 5 mm of measure on a
  148 mm trim. Only the gutter varies for binding — head, foot and fore-edge need no binding
  clearance, only trim-tolerance clearance.
- **First and last interior pages need 5 mm of extra white at the spine edge**, where glue lands.
- **Spine = pages × 0.0572 mm**, so ~120 pp gives a ~6.9 mm spine. **No spine type** — under
  7 mm the binder's ±1 mm tolerance shows. Page count must stay in 40–828.
- **The cover is `(302 + spine) × 216 mm`, built last.** The interior does not shift for the spine.
- **Fonts embedded, never outlined.** PDF/X-4 preferred, X-1a accepted. Crop marks are
  contested across the industry — ship without them and supply a TrimBox.

Three things that cost us:

- **Typst cannot emit PDF/X or CMYK.** Its only print option is `--pdf-standard a-2b`, so a
  Ghostscript pass or the printer owns colour management. This is now a known gap in the
  build, not an oversight.
- **The cover cannot be finalised without the printer's own spine figure.** No French printer
  publishes a per-page caliper factor, so the `(302 + S)` width stays provisional until a shop
  is chosen.
- One French shop defines A5 as **148.5 mm, not 148.0** — state 148.0 explicitly in the order.

Note: the original question cited ISO 12830 as a prepress standard. It is not — it is a
paper-chemistry test, withdrawn in 2019.