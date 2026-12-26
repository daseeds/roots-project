// PROTOTYPE — throwaway. See ./README.md
//
// Variant G: a family register. Every couple/parent unit gets one block; all
// children in that block are visually grouped as siblings. There are no tree
// connectors, so no rule can cross a name.

#import "tree-data.typ": *

#let parent-name(p, index) = {
  if index == 0 {
    text(size: 8.5pt, weight: "semibold")[#p.name]
  } else {
    [#text(size: 8.5pt, fill: luma(110))[× ]#text(size: 8.5pt, fill: luma(110))[#p.name]]
  }
}

#let date-line(p) = {
  let s = span(p)
  if s != "" { s } else { "" }
}

#let child-cell(child) = {
  [
    #text(size: 8pt)[#child.name]
    #if child.at("note", default: "") != "" [
      #linebreak()
      #text(size: 6.5pt, fill: luma(105), style: "italic")[#child.note]
    ]
  ]
}

#let family-block(c) = {
  let ps = c.people.map(id => person(id))
  let kids = c.children.map(id => person(id))
  let union-note = c.at("married", default: "")

  block(
    width: 100%,
    fill: luma(250),
    inset: (x: 2.2mm, y: 1.4mm),
    below: 2mm,
    breakable: false,
  )[
    #for (i, p) in ps.enumerate() [
      #grid(
        columns: (1fr, auto),
        gutter: 3mm,
        parent-name(p, i),
        align(right, text(size: 7pt, fill: luma(120))[#date-line(p)]),
      )
    ]
    #if union-note != "" [
      #text(size: 6.5pt, fill: luma(120), style: "italic")[Mariés en #union-note]
    ]
    #if kids.len() > 0 [
      #v(0.7mm)
      #line(length: 100%, stroke: 0.35pt + luma(175))
      #v(0.7mm)
      #for (i, child) in kids.enumerate() [
        #grid(
          columns: (5mm, 1fr, auto),
          gutter: 1.5mm,
          text(size: 7pt, fill: luma(130))[
            #if i == kids.len() - 1 [└─] else [├─]
          ],
          child-cell(child),
          align(right, text(size: 7pt, fill: luma(120))[#date-line(child)]),
        )
      ]
    ]
  ]
}

#page-setup[
  #block(width: 100%, below: 1.2em)[
    #text(size: 15pt, weight: "bold")[Arbre généalogique]
  ]
  #text(size: 8pt, fill: gray)[Variante G — registre familial, parents et fratries groupés]
  #v(3mm)

  #let max-depth = calc.max(..couples.map(c => depth(c.people.first())))
  #for d in range(max-depth + 1) [
    #let group = couples.filter(c => depth(c.people.first()) == d)
    #if group.len() > 0 [
      #block(above: 1mm, below: 1.5mm, breakable: false)[
        #block(width: 100%, below: 1.5mm)[
          #text(size: 9pt, weight: "semibold")[Génération #(d + 1)]
        ]
        #family-block(group.first())
      ]
      #for c in group.slice(1) [#family-block(c)]
    ]
  ]

]
