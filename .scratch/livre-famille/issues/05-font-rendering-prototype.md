Type: prototype
Status: resolved
Blocked by: 02

Blocks: [Choose the typeface and the type scale](06-typeface-and-type-scale.md), which
turns the evidence this produces into a decision.

# Render font candidates and compare them in the PDF

## Question

What does each candidate face actually look like, set in French, at the measure this book
will use — rendered, not described?

Typefaces are usually chosen from specimens, and specimens lie. A face that reads well in a
sample may break down against a 120 mm measure full of names like `GUIMONNEAU`, `LETTESSIER`
and `BINQUENAIS`. And the thing that decides a book face — how the page *looks* at reading
size, page after page — is precisely what no specimen shows you.

**This is why it is a prototype and not a grilling ticket.** It is not a question that can be
settled by talking about it. It needs pages.

## What to build

- [x] Set **the same three pages of real French source text** in each candidate — EB
      Garamond, TeX Gyre Pagella, TeX Gyre Schola — at the settled geometry (120 × 178 mm
      text block, 15 mm gutter) across a small range of sizes around 10.5–12 pt.
- [x] Use **real text from the book, not lorem ipsum**. The test cases that matter are the
      ones the book will be full of: long proper nouns, the accented capitals, the 1937 and
      1942 dates, the guillemets, and a passage dense with `œ`/`Œ`.
- [x] Produce **spreads, not single pages**. A face has to survive facing pages and turning
      pages, which is a different judgement from seeing it alone on screen.
- [x] Vary the **measure** as well as the size, so the interaction between hyphenation
      tolerance and column width is visible rather than assumed.
- [x] Show each candidate at **actual print size** if at all possible, and say plainly how
      it was checked — a specimen viewed on a monitor is not a proof of anything at 10.5 pt.

## What to judge

- Whether the French hyphenation looks native or merely correct.
- How the face handles the long names, and whether it needs to break them at all.
- Whether the page is comfortable at reading size, and where the eye lands first.
- Whether the three faces genuinely differ for this book, or whether the difference is a
  matter of taste that the book has no stake in.

## Constraints

No decision is made here. This ticket produces **evidence**, and the decision belongs to
[Choose the typeface and the type scale](06-typeface-and-type-scale.md), which this
prototype blocks. It is entirely legitimate for the prototype's conclusion to be "all three
are fine" — that is a finding, and it simplifies the decision rather than blocking it.

## Answer

Rendered and compared. **No decision is made here** — that is
[Choose the typeface and the type scale](06-typeface-and-type-scale.md)'s, and
this is the evidence for it.

Nine comparison sheets and three stress sheets, all set in the book's own
extracted French at the real geometry (120 mm measure, 150 dpi, A5 broché):
three faces at the provisional scale, one sheet per size across all three, one
per face at a narrow measure, and a stress sheet of the names and dates the
book is actually full of.

### The finding that changes the ticket's framing

The ticket's stated risk was that a typeface might hyphenate the family names
away. **Measured, the typeface has nothing to do with it.** All three candidates
break exactly the same four words out of seventeen tested:

`GUIMONNEAU`, `MALLE-LETESSIER`, `extraordinairement`, `incompréhensibilité`

Identical across EB Garamond, Pagella and Schola. French hyphenation patterns
decide which words *may* break; the face only changes how wide they are when
they do. So the expected reassurance — "a different face would protect
GUIMONNEAU" — is false. **No typeface choice protects the name.** The defence
has to be the measure, the size, or an explicit hyphenation exception, and that
is where the type-scale ticket should spend its attention.

This was measured rather than eyeballed: each name is rendered in a box narrow
enough to force a break, once with hyphenation on and once off. If the two
renderings differ, the name is breakable. A test guards the finding, because it
is easy to rediscover wrongly.

### What the faces actually differ on

Set width at 10.5 pt, measured from the rendered pixels rather than from font
metrics:

| Face | mm per 100 characters | characters per 120 mm measure |
|---|---|---|
| EB Garamond | 135.1 | ~89 |
| TeX Gyre Pagella | 159.4 | ~75 |
| TeX Gyre Schola | 168.4 | ~71 |

**This is the real trade.** EB Garamond sets ~25% more text per line than
Schola. At the settled 120 mm measure that is the difference between a
comfortable ~70–75 character line and a short one that will want hyphenation
constantly. Schola needed to break `possibi-` / `lité` on the full-measure
sheet where the other two did not; EB Garamond and Pagella broke nothing there
at all.

A 89-character measure is **too long** for a literary book, comfortably beyond
the 65–75 the type-scale ticket aims for. So EB Garamond's advantage is not free:
at this measure it wants either a larger size, a narrower column, or a wider
page. That is a genuine design question, not a defect.

### An honest correction to my own reading

I first read the narrow-measure Schola sheet as evidence that Schola
"hyphenates constantly". It did not — it needed no hyphenation at all at 100 mm.
The hyphenation on its full-measure sheet was an artefact of its wider set, not
a tendency. Recorded because the first reading was wrong.

### Rendered output

`build/font-comparison/` — regenerate with `tools/font_comparison.py` and
`tools/font_stress.py`. The sheets are derived data and not committed.

### What this leaves open

- **The typeface is still unchosen**, deliberately. EB Garamond leads on set
  width and licence (SIL OFL, a true italic, redistributable); Pagella and
  Schola are warmer and more open, which may suit a family memoir better. That
  is a judgement for the author looking at the pages, not a measurement.
- **Nothing here tests the book at reading size on paper.** These were checked
  on screen at 150 dpi. "Does this read well in print" is still unanswered.
- **One passage, one measure, one size per face.** Enough to separate them on
  set width and name-breaking; not enough to judge how a face ages across a
  hundred pages.