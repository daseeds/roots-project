Type: prototype
Status: open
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

- [ ] Set **the same three pages of real French source text** in each candidate — EB
      Garamond, TeX Gyre Pagella, TeX Gyre Schola — at the settled geometry (120 × 178 mm
      text block, 15 mm gutter) across a small range of sizes around 10.5–12 pt.
- [ ] Use **real text from the book, not lorem ipsum**. The test cases that matter are the
      ones the book will be full of: long proper nouns, the accented capitals, the 1937 and
      1942 dates, the guillemets, and a passage dense with `œ`/`Œ`.
- [ ] Produce **spreads, not single pages**. A face has to survive facing pages and turning
      pages, which is a different judgement from seeing it alone on screen.
- [ ] Vary the **measure** as well as the size, so the interaction between hyphenation
      tolerance and column width is visible rather than assumed.
- [ ] Show each candidate at **actual print size** if at all possible, and say plainly how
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

_Not yet resolved._