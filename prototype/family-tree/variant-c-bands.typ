// PROTOTYPE — throwaway. See ./README.md
//
// Variant C: the generational register. Nothing is connected. Each generation
// is a ruled band of names, grouped by generation.
//
// It is radically different in kind from A, B and D: A/B/D are diagrams and
// this is a list. The question it answers is whether a family tree needs
// connectors at all — or whether "these are the people, in order, oldest
// generation first" is enough, and cheaper.

#import "tree-data.typ": *
// The names as they read on the line: the partner who carries the family line
// in full, the spouse in grey, and "nom non renseigné" where the record is
// silent.
#let names-of(dated) = {
  if dated.len() > 1 {
    text(weight: "medium")[#dated.at(0).name]
    text(fill: luma(110))[ × #dated.at(1).name]
  } else if dated.len() == 1 {
    text(weight: "medium")[#dated.at(0).name]
  } else {
    text(style: "italic", fill: luma(140))[nom non renseigné]
  }
}

// One line per couple: the marriageable partner in full, the spouse in grey,
// the dates ranged right.
#let band-line(c, name-size: 8.5pt) = {
  let ps = c.people.map(id => person(id))
  let dated = ps.filter(p => not p.at("anon", default: false))
  let years = dated.map(p => span(p)).filter(s => s != "")
  block(width: 100%, inset: (bottom: 0.9mm))[
    #set text(size: name-size)
    #grid(
      columns: (1fr, auto),
      gutter: 3mm,
      names-of(dated),
      align(right, text(size: name-size - 1pt, fill: luma(130))[#years.join("  ·  ")]),
    )
    #for p in dated.filter(p => p.at("note", default: "") != "") [
      #linebreak()
      #text(size: name-size - 1.2pt, fill: luma(120), style: "italic")[#p.note]
    ]
  ]
}

#page-setup[
  #block(width: 100%, below: 1.4em)[
    #text(size: 15pt, weight: "bold")[Arbre généalogique]
  ]
  #text(size: 8pt, fill: gray)[Variante C — registre des générations, sans liaison]

  #v(4mm)

  #for g in generations [
    #block(width: 100%)[
      #grid(
        columns: (1fr, auto),
        gutter: 2mm,
        text(size: 7pt, fill: luma(120))[
          Génération #(g.depth + 1) — #g.units.len() unité#if g.units.len() > 1 [s]
        ],
        align(right, text(size: 7pt, fill: luma(120))[
          #if g.depth == 2 [mariés en 1938]
        ]),
      )
      #v(0.8mm)
      #line(length: 100%, stroke: 0.5pt)
      #v(1mm)
    ]
    // One column, not two: at half the measure the spouse's name wraps away
    // from the person it belongs to, which is the one thing a register cannot
    // afford.
    #for c in g.units [#band-line(c)]
    #v(3mm)
  ]

  #v(2mm)
  #text(size: 7pt, fill: gray)[
    Aucune liaison. Le lecteur voit les générations, pas les descendances : rien
    ne dit que Nicolas est le fils adoptif de Christian, ni que les quatre enfants
    d'Anne-Marie sont cousins de Bilal.
  ]
]
