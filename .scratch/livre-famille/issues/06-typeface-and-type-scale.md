Type: grilling
Status: open
Blocked by: 02, 03, 05

# Choose the typeface and the type scale

## Question

What typographic system sets the book?

The measure is bounded by the trim, which is settled: **A5 portrait, 148 × 210 mm**, bound
as a paperback. What is not settled is everything that fills it.

**The typeface is not chosen here on the basis of a description.** The candidates are
rendered and compared in [Render font candidates and compare them in the PDF](05-font-rendering-prototype.md);
this ticket turns that evidence into a decision, and sets the scale around the winner.

## What to decide

- **The text face.** EB Garamond is the strongest candidate: SIL OFL, a true italic rather
  than an oblique, full French coverage, and free to embed in a print-ready PDF. The
  alternative is to stay with an installed face — `TeX Gyre Pagella` or `TeX Gyre Schola` —
  at the cost of neither licensing nor download. **Do not build on `Apple Garamond`**: it is
  a licensed Apple font, not redistributable, and thin on glyphs.
- **Size and leading.** The source text is currently Garamond 14pt on US Letter at 115%
  leading. At A5 that will be far too large — a 95 mm measure at 14pt gives roughly 45
  characters per line, which is unreadable. Find the size where the measure carries
  65–75 characters.
- **The measure.** Inside margins come from the perfect-bound geometry; the text block
  width follows from them. Whether the book runs one column at full width, or a narrower
  column with a wide outer margin, is a decision, and it interacts with where
  photographs sit on facing pages.
- **French hyphenation.** The source text carries no language tagging, so the build must
  supply it. Decide how much hyphenation the book tolerates — French practice is generous,
  but a family memoir with long proper nouns (`GUIMONNEAU`, `LETTESSIER`,
  `BINQUENAIS`) hyphenates badly. Consider a slightly narrower measure or a larger size to
  reduce the need.
- **A display face for headings**, or none. A family book can get by on weight and size
  alone.
- **The style sheet.** The ODT carries 68 paragraph styles from a `.docx` conversion —
  `Standard` plus `P1` through `P74` — with no discipline at all. Decide how many styles the
  book actually needs. This is the same decision as the typographic scale; make them
  together.

## Known defects in the current proof

Observed by the author in the PDF produced by the build foundation, and deliberately
**held** for this ticket rather than patched early. The proof's type scale is marked
provisional in the book source, so these are consequences of a placeholder, not of a
decision — except the first.

1. **Proper nouns are being hyphenated.** The proof breaks `GUIMON-` / `NEAU` across a line.
   A family-history book must not do this to its own family's names. This is a real defect
   rather than a provisional choice, and it constrains the scale: whatever measure and size
   are chosen, `GUIMONNEAU`, `LETTESSIER` and `BINQUENAIS` have to survive intact on a line.
2. **Justification is loose**, with visible rivers of white, because too little hyphenation
   is happening to absorb the slack. Follows from the size and measure, and interacts with
   how much hyphenation the book tolerates.
3. **The title is oversized** at 22 pt on a 120 mm measure, and there are no first-line
   indents, so consecutive paragraphs read as one grey block. Indentation or inter-paragraph
   spacing is a style-sheet decision, below.
4. **The page is roughly 70% empty** and carries test strings — the character-repertoire
   line exists only to prove the font, and should never appear in the finished book.

None of these should be fixed by nudging the provisional numbers. They are the visible
consequence of a type scale that has not been chosen, which is this ticket's whole subject.

## Constraints

Read `GLOSSARY.md` first. Source text is never altered, so every typographic choice has to
work with the text exactly as it is — including the merged runs, the `1960test` fragments
in discarded captions, and 633 empty paragraphs of varying lengths.

## Answer

_Not yet resolved._