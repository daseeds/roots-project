// PROTOTYPE — throwaway. See ./README.md
//
// Variant B: the classical descendancy bracket — the form every genealogy
// office uses because it is compact.
//
// It is compact because it is a CROP, not a tree. It starts at the marriage of
// 1938 and only ever descends, so the ancestor generations do not appear. Its
// measurement is useful; the 288.6 mm row is not legible on the page, so no
// clipped drawing is emitted.
//
// The other thing this variant tests: a bracket with six children on it, which
// is the thing the 100 mm measure has no room for.

#import "tree-data.typ": *
#import "tree-layout.typ": row-report

#page-setup[
  #block(width: 100%, below: 1.4em)[
    #text(size: 15pt, weight: "bold")[Arbre généalogique]
  ]
  #text(size: 8pt, fill: gray)[Variante B — descendance, mesures seulement]

  #v(4mm)

  #row-report(orientation: "vertical", from-depth: 2)

  #v(3mm)
  #text(size: 7pt, fill: gray)[Dessin omis : la ligne la plus large dépasse la mesure et recouvre les noms.]
]
