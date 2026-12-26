// PROTOTYPE — throwaway. See ./README.md
//
// Variant A: the vertical tree. Generations run down the page, siblings fan out
// left to right — the obvious first idea, worth testing before assuming it
// works.
//
// The full tree exceeds the text block in both dimensions. This page reports
// the measurement; no clipped, unreadable drawing is emitted.

#import "tree-data.typ": *
#import "tree-layout.typ": row-report

#page-setup[
  #block(width: 100%, below: 1.4em)[
    #text(size: 15pt, weight: "bold")[Arbre généalogique]
  ]
  #text(size: 8pt, fill: gray)[Variante A — arbre vertical, mesures seulement]

  #v(4mm)

  #row-report(orientation: "vertical")

  #v(3mm)
  #text(size: 7pt, fill: gray)[Dessin omis : le diagramme dépasserait la page et masquerait les noms.]
]
