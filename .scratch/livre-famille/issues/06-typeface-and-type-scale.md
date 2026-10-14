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

**Style sheet: five styles, and no more.** Each exists because the text contains
something that needs setting differently, not because a stylesheet ought to have a
certain number of entries.

| Style | Set as | Why it exists |
|---|---|---|
| body | Pagella 10.5/13, ragged right, 4 mm first-line indent | The default. Indent rather than blank line: 146 of 496 paragraphs are under 60 characters, and a blank line between each would spend about three pages on nothing. |
| heading, level 1 | Centred, 18 pt | The French chapter-opening convention. |
| heading, level 2 | Flush left, 12 pt bold | |
| heading, level 3 | Flush left, 10.5 pt bold | Level 4 shares this; 56 headings do not justify four treatments. |
| verse | Indented 6 mm, ragged, 12.5 pt leading, breaks preserved | Louis's song, 24 short paragraphs that would stretch into a comb if justified. |
| question | Italic, 0.7 em above | The Discussion alternates question and answer; without this the reader cannot see who is speaking. |

**No display face.** Weight and size alone, in Pagella. One family throughout — the 1971
journal is already a different author's voice, and a second typeface would add a second
layer of difference on top of that.

**Paragraph after a heading: not indented.** The heading already says *new bit here*.

**Chapters open with a full-page photograph on the LEFT and the chapter on the RIGHT.**

This reverses the arrangement first described ("chapter on a left page, picture on the
right"), and the reversal was the author's after seeing it. It is also the conventional
French arrangement, where the illustration faces the opening it introduces — so chapters
now open on a **right-hand** page, which is where French books conventionally open them.

Photographs are placeholders until the author names them in `pictures/pictures.md`; the
current placeholder is the 1937 wedding, used for every chapter.

## One defect found by building it, not by discussing it — resolved

**A glyph is being set from a font that is not in our pins.**

The source text uses a **superscript e** — U+1D49, `ᵉ` — twice, in *« Quand j'étais en
classe de 5ᵉ »* and *« l'année de ma 5ᵉ »*. **Pagella has no such glyph.** Typst falls back
to a font it ships itself, and does so silently: the two words now set in **Typst's
built-in Libertinus Serif**, a face that is not in `toolchain/fonts.lock` and was chosen by
nobody.

This is the worst class of failure in this project, because nothing reports it. The page
looks almost right; the word is a slightly different letterform at a slightly different
weight; no build step fails.

Two tests now fail because of it, deliberately: one asserts that only the chosen face
appears in the PDF, and one asserts nothing is substituted. They should stay red until this
is decided — a test that stops noticing is worse than no test.

The options were: use a face that has the glyph; accept the substitution; or make the
build fail loudly.

**The author accepted the substitution.** The two words are set in Libertinus. The tests
now record that acceptance as an **allowlist of exactly one codepoint** rather than
switching the check off, so a character nobody has looked at still fails the build — which
was verified by emptying the allowlist and watching the test fail.

Two further things came out of this. The original check asked "is any unexpected font in
the PDF?", which cannot tell a deliberate substitution from a fresh one; it now asks "can
the chosen face draw every character the book uses?", which can. And the font-coverage
helper now asks `fontconfig` rather than parsing the `cmap` table directly — the hand-rolled
parser claimed Pagella could not draw the letter "a".

## Still to decide

- **The Arbre Genealogique.** It is currently set as a dense list of records, which is
  honest and unreadable. It is a structured record of names, dates and places, and its real
  form is the tree the prototype will draw — see
  [Prototype the family tree](07-prototype-the-family-tree.md).
- **Front and back matter**: title page, table of contents, colophon. The TOC chapter is
  currently empty, because the document's table of contents is not source text and nothing
  has replaced it yet.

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