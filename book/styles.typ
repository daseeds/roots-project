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

// Three levels only. Four recovered levels were collapsed because 56 headings
// do not justify four treatments; level 4 shares the subsection style.
#let heading(level: 1, body) = {
  if level == 1 {
    // Centred, well above body size — the French chapter-opening convention.
    // width: 100% — without it the block shrink-wraps its content and
    // align(center) has nothing to distribute, so the title sets flush left.
    block(width: 100%, above: 0pt, below: 2.2em, align(center, text(size: 18pt, body)))
  } else if level == 2 {
    block(width: 100%, above: 1.6em, below: 0.8em, text(size: 12pt, weight: "bold", body))
  } else {
    block(width: 100%, above: 1.2em, below: 0.6em, text(size: 10.5pt, weight: "bold", body))
  }
}

// A chapter opens on a left page with a full-page photograph facing it on the
// right. `body` is the chapter's text; `photo` the image.
#let chapter-opening(body: none, photo: none) = context {
  // The photograph, recto.
  pagebreak(to: "odd", weak: true)
  page(
    margin: 0pt,
    // Full bleed: the image runs to the edge of the trimmed paper, not to the
    // bleed box, because a picture page has no text to keep clear of.
    image(photo, width: 100%, height: 100%, fit: "cover"),
  )
  // The chapter, verso — so the two face each other.
  pagebreak(to: "even", weak: true)
  body
}