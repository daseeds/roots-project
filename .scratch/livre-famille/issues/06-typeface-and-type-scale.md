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

## Settled so far

**Text face: TeX Gyre Pagella.** Chosen by the author from the rendered comparison
sheets, not from a specimen — warmer and more open than EB Garamond against these
photographs and these memories. A Palatino-class old-style serif, freely
redistributable, and it embeds cleanly.

**Size and leading: 10.5 pt on 13 pt.** Judged at reading size on the comparison
sheets. Roughly 68 characters per line at the chosen measure.

**Measure: 35 mm inside, 13 mm outside — a 100.8 mm text block.** A deliberate
departure from the 15 mm the research ticket recommended. Perfect binding needs
no gutter, so this space is not spent on the binding; it is given to the thumb and
to the eye at the gutter, at the cost of 20 mm of measure. The measure was judged
worth it.

**Hyphenation: French, and accepted as it comes.** This is the one to read twice,
because it was decided after seeing the consequence rather than before.

The font prototype measured that **the typeface cannot protect the names**: all
three candidates break exactly the same four words, because French hyphenation
rules decide which words may break and the face only changes their width. At this
measure the consequence is visible — `LETTESSIER` sets as `LE-` / `TESSIER`.

The author was shown the rendered page and **accepted it**. Plenty of French books
hyphenate surnames; this is a legitimate choice, and it is recorded as a choice so
it is never mistaken later for an oversight.

If it is ever revisited, the options are known and all have a cost:

- **Typst 0.15.1 has no `hyphenate` callback** — `text(hyphenate: …)` takes only
  boolean or `auto`, so no stylesheet rule can exempt a word.
- **Wrapping protected names in boxes would work**, since Typst cannot break a
  box — but it means editing the source text, which `GLOSSARY.md` forbids without
  exception. Not available without a change to the project's one hard rule.
- **Wider measure or smaller size** reduces the pressure. Both reverse a decision
  the author has made.

## Still to decide

- **A display face for headings**, or none. A family book can get by on weight and
  size alone.
- **The style sheet.** The ODT carries 68 paragraph styles from a `.docx` conversion —
  `Standard` plus `P1` through `P74` — with no discipline at all. Decide how many styles the
  book actually needs. This is the same decision as the typographic scale; make them
  together.

## Known defects in the current proof

Observed by the author in the PDF produced by the build foundation. **The first is no
longer a defect** — it was shown to the author, who accepted it, and it is now recorded as
a decision above rather than a fault. The rest still stand.

1. ~~**Proper nouns are being hyphenated.**~~ **Accepted by the author** after seeing it
   rendered: `LETTESSIER` sets as `LE-` / `TESSIER` at the chosen measure. Kept in this
   list rather than deleted, because it is the single most likely thing to look like a
   bug to whoever reads this next — and it is not one.
2. **Justification is loose**, with visible rivers of white, because too little hyphenation
   is happening to absorb the slack. Follows from the size and measure, and interacts with
   how much hyphenation the book tolerates.
3. **The title is oversized** at 22 pt on a 100 mm measure, and there are no first-line
   indents, so consecutive paragraphs read as one grey block. Indentation or inter-paragraph
   spacing is a style-sheet decision, below.
4. **The page is roughly 70% empty** and carries test strings — the character-repertoire
   line exists only to prove the font, and should never appear in the finished book.

Items 2 and 3 may shift now the measure has changed from 120 mm to 100 mm; neither has been
re-judged against the new geometry, and both should be re-checked once the real source text
is being set rather than a proof page.

None of these should be fixed by nudging the provisional numbers. They are the visible
consequence of a type scale that has not been finished, which is this ticket's remaining
subject.

## Constraints

Read `GLOSSARY.md` first. Source text is never altered, so every typographic choice has to
work with the text exactly as it is — including the merged runs, the `1960test` fragments
in discarded captions, and 633 empty paragraphs of varying lengths.

## Answer

_Not yet resolved._