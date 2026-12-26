// PROTOTYPE — throwaway. See ./README.md
//
// Variant D: the horizontal tree. The same cards, the same connectors, the same
// type size as variant A — the generations simply run left to right instead of
// top to bottom.
//
// On A5 the page is 100 mm wide and 178 mm tall. The report quantifies the
// overflow; the clipped chart is deliberately not rendered as a page mockup.

#import "tree-data.typ": *
#import "tree-layout.typ": row-report

#page-setup[
  #block(width: 100%, below: 1.4em)[
    #text(size: 15pt, weight: "bold")[Arbre généalogique]
  ]
  #text(size: 8pt, fill: gray)[Variante D — arbre horizontal, mesures seulement]

  #v(4mm)

  #row-report(orientation: "horizontal")

  #v(3mm)
  #text(size: 7pt, fill: gray)[Dessin omis : le diagramme dépasse largement la largeur de page.]
]
