// The book's styles.
//
// Written by hand; everything else in the book is generated. Each style here
// exists because the source text contains something that needs setting
// differently — not because a stylesheet ought to have a certain number of
// entries.
//
// Read GLOSSARY.md first: a page carries either source text or photographs,
// never both. A caption may share its photograph's page.

// Body text. First-line indent, no space between paragraphs: 146 of the book's
// 496 source paragraphs are under 60 characters, and a blank line between each
// would spend about three pages on nothing.
#let body-text(body) = par(body)

// A question in the Discussion. The chapter alternates question and answer,
// and without this the reader cannot see who is speaking. Italic and a little
// air, not a rule and not a colour.
#let question-line(body) = block(above: 0.7em, width: auto)[
  #set par(justify: false)
  #text(style: "italic", body)
]

// Louis's song: 24 consecutive short paragraphs that would stretch into a comb
// if justified. Line breaks preserved, flush left, indented from the margin.
#let verse(body) = block(indent: 6mm, width: auto)[
  #set par(justify: false, first-line-indent: 0pt, leading: 12.5pt)
  #body
]

// One genealogy record. Kept separate from the block above so each person
// stands alone rather than running on.

// A passage from the Arbre Genealogique. A structured record of names, dates and
// places, not prose and not verse. Its real form is the tree the prototype will
// draw; until then it is set plainly, one record per line, so nothing is lost.
#let genealogie(body) = block(width: 100%, above: 0.45em, below: 0.45em)[
  // Each record is a person. It needs air around it, and it needs leading that
  // clears the descenders and the parentheses this text is full of — at 13.5pt
  // the records were still running into one another.
  #set par(justify: false, first-line-indent: 0pt, leading: 14pt)
  #body
]

// Headings are styled by SHOWING Typst's built-in `heading`, not by replacing
// it with a lookalike of our own. An earlier version defined its own
// `#heading`, and the table of contents came out holding a single entry:
// Typst's `#outline` collects the built-in heading, and a function of our own
// with the same name is invisible to it.
//
// Three levels only. Four recovered levels were collapsed because 56 headings do
// not justify four treatments; level 4 shares the subsection style.
//
// width: 100% matters — without it the block shrink-wraps its content and
// align(center) has nothing to distribute, so the title sets flush left.
// The heading rules are NOT here. A `#show` rule set inside an imported file
// applies only within that file, so styling the built-in heading from this
// template left every heading in the book setting flush left. They live in the
// document root instead — see tools/assemble.py.

// A chapter opens with a full-page photograph on the LEFT and the chapter
// itself on the RIGHT — the conventional French arrangement, where the
// illustration faces the opening it introduces.
//
// So the photograph takes the verso and the chapter the recto. This reverses
// the "chapter on a left page" first described: a chapter now opens on a
// right-hand page, which is where French books conventionally open them.
#let chapter-opening(body: none, photo: none) = {
  // The photograph, verso.
  pagebreak(to: "even", weak: true)
  page(
    margin: 0pt,
    // Full bleed: the image runs to the edge of the trimmed paper, not to the
    // bleed box, because a picture page has no text to keep clear of.
    image(photo, width: 100%, height: 100%, fit: "cover"),
  )
  // The chapter, recto — so the two face each other.
  pagebreak(to: "odd", weak: true)
  body
}