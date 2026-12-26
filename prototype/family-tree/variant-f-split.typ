// PROTOTYPE — throwaway. See ./README.md
//
// Variant F: the resolved treatment, refreshed from the expanded tree in
// .scratch/livre-famille/spec.md. Ancestors and the convergence through the
// Christiane × Marcel marriage are a diagram; all later generations are a
// register. This keeps the resolved distinction while allowing the new data to
// flow through without an invented page limit.

#import "tree-data.typ": *
#import "tree-layout.typ": draw-tree, row-report

#let band-line(c, name-size: 8pt) = {
  let ps = c.people.map(id => person(id))
  let dated = ps.filter(p => not p.at("anon", default: false))
  let years = dated.map(p => span(p)).filter(s => s != "")
  block(width: 100%, inset: (bottom: 0.5mm))[
    #set text(size: name-size)
    #grid(
      columns: (1fr, auto),
      gutter: 3mm,
      {
        if dated.len() > 1 {
          text(weight: "medium")[#dated.at(0).name]
          text(fill: luma(110))[ × #dated.at(1).name]
        } else if dated.len() == 1 {
          text(weight: "medium")[#dated.at(0).name]
        } else {
          text(style: "italic", fill: luma(140))[nom non renseigné]
        }
      },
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
  #text(size: 8pt, fill: gray)[Variante F — la convergence en diagramme, la descendance en registre]

  #v(4mm)

  #draw-tree("vertical", width: 100mm, height: 152mm, to-depth: 2, gap: 5mm)

  #v(3mm)

  #for g in generations.filter(g => g.depth > 2) [
    #block(width: 100%)[
      #text(size: 7pt, fill: luma(120))[Descendance — génération #(g.depth + 1)]
      #v(0.6mm)
      #line(length: 100%, stroke: 0.4pt)
      #v(0.8mm)
    ]
    #for c in g.units [#band-line(c, name-size: 7.5pt)]
  ]
]
