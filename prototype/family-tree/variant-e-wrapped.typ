// PROTOTYPE — throwaway. See ./README.md
//
// Variant E: the full updated tree, with each row capped at three units.
//
// This tests the earlier decision to wrap the six children after the spec added
// twelve unions and nineteen final-cohort entries. It now wraps every wide
// generation, so the report shows the true height cost of that treatment. The
// drawing is omitted: at this height it cannot be a readable A5 page.

#import "tree-data.typ": *
#import "tree-layout.typ": row-report

#page-setup[
  #block(width: 100%, below: 1.4em)[
    #text(size: 15pt, weight: "bold")[Arbre généalogique]
  ]
  #text(size: 8pt, fill: gray)[Variante E — mesures, trois unités par rangée]

  #v(4mm)

  #row-report(orientation: "vertical", per-row: 3)

  #v(3mm)
  #text(size: 7pt, fill: gray)[Dessin omis : la version complète demanderait plus du double de la hauteur disponible.]
]
