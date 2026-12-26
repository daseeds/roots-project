Type: prototype
Status: claimed
Blocked by: 03

# Prototype the family tree

## Question

What does the *Arbre Genealogique* look like as a book page?

This is the section of the source text that the book is really about, and it is currently
roughly 170 paragraphs of names, dates and places with nine photographs scattered through
it. In a family-history book the tree is the one thing a reader turns to first — and today
it does not exist as a shape, only as prose.

**Prototyping is the right instrument here.** The question is "how should it look", which is
not answerable by discussion. Build something rough and concrete and react to it.

## What to explore

- A **multi-generation tree rendered from the manuscript's own names and dates** — full
  width, one or more page-sized spreads, generations as ruled lines with names set beneath.
  Note this is entirely typographic: no photographs are required to draw it, which matters
  because the tree must hold at a size where the text stays legible.
- Whether the **archival portraits set beside the generation they belong to** works on the
  same spread, or whether the tree and the portraits need to be separate objects.
- Where a tree **stops being legible** — how many generations fit one A5 page, and what to
  do with the ones that overflow. Guimonnneau → LETESSIER spans at least five generations,
  and the source text carries named siblings whose children continue the line.
- Whether a **horizontal** tree (generations left to right) or a **vertical** one
  (generations top to bottom) fits the A5 portrait page better. This is the first thing a
  prototype will settle.
- Whether the tree belongs in **front matter** as a visual table of the family, or in the
  body where the *Arbre Généalogique* section already sits.

## Constraints

The source text is never altered, so the tree is a **new artefact built from** it — never a
transcription of it. Where a name or date is ambiguous in the manuscript, the prototype
should show the ambiguity rather than resolve it silently; those become their own questions.

## Answer

### Reopened after reviewing the renderings

The previous diagram/register direction was **not accepted**. The author found the
first generation misaligned and said parentage and sibling relationships were not
quickly legible. The issue is reopened; the old Variant F is superseded.

### Current experiment: family register (Variant G)

`prototype/family-tree/variant-g-family-register.typ` groups the entire tree as
parent-family blocks, with the children directly beneath each parent couple. The
children in a block form a visible sibling set. Each parent has a separate aligned
line and date at the right, fixing the first-generation alignment. There are no
tree connectors; child markers sit within their block, so lines cannot cross names.

The new register keeps each family block together across page breaks and renders
on five A5 pages. `./render.sh` writes `out-g-family-register-1.png` through
`out-g-family-register-5.png`; A, B, D and E are now measurement sheets only.
The older flat register C and hybrid F are kept as source history but excluded
from the default render.

The current spec data remains the source of truth. `xx`, missing dates, and the
adoption note are retained without inventing details. Catherine's and Charlotte's
two unions each remain separate blocks. The spec's empty children lists mean no
descendants; their register blocks simply end after the parent lines, with no
explanatory note or placeholder. The latest spec adds Bernadette × Louis MALLE,
Catherine × Arnaud and their children, and Elina and Timaé under Vincent × Aurélie.

**This is a new visual experiment, not yet an accepted final design.** Review the
five Variant G pages for whether the parent/child grouping and sibling scan work.

Variant G follows the latest family-tree data in the spec.
