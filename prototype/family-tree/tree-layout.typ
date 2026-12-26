// PROTOTYPE — throwaway. See ./README.md
//
// The drawing engine shared by variants A and D. Both draw the SAME cards with
// the SAME connectors; they differ only in which axis the generations run
// along. That is deliberate: the ticket asks whether a horizontal tree or a
// vertical one fits A5 better, and the only honest way to answer that is to
// hold everything else constant.
//
// Cards are sized to their CONTENT, never squeezed into an equal share of the
// measure. A tree that has been squeezed still looks like a tree, which is
// exactly the illusion this prototype exists to strip away. Where a generation
// needs more room than the page has, it is given the room and bleeds off the
// page — and `row-report` reports the number in millimetres.

#import "tree-data.typ": *

#let total(xs) = xs.reduce((a, b) => a + b)

// Typst 0.15 has no array.chunk.
#let chunk(xs, n) = {
  let out = ()
  let i = 0
  while i < xs.len() {
    out.push(xs.slice(i, calc.min(i + n, xs.len())))
    i += n
  }
  out
}

// One card per couple (or per unmarried person), sized to its content.
#let card(c, name-size: 7pt) = {
  let ps = c.people.map(id => person(id))
  let married = c.at("married", default: "")
  box(
    inset: (x: 1mm, y: 0.7mm),
    fill: white,
  )[
    #set text(size: name-size)
    #for (i, p) in ps.enumerate() {
      if i > 0 [
        #v(0.2mm)
        #align(center)[#box(width: 7mm, height: 0.25pt, fill: luma(150))]
        #v(0.2mm)
      ]
      if p.at("anon", default: false) [
        #text(size: name-size - 1pt, fill: luma(140), style: "italic")[nom non renseigné]
      ] else [
        #text(size: name-size, weight: "medium")[#p.name]
        #let s = span(p)
        #if s != "" [
          #linebreak()
          #text(size: name-size - 1pt, fill: luma(130))[#s]
        ]
        #if p.at("note", default: "") != "" [
          #linebreak()
          #text(size: name-size - 1.4pt, fill: luma(130), style: "italic")[#p.note]
        ]
      ]
    }
    #if married != "" [
      #linebreak()
      #text(size: name-size - 1.4pt, fill: luma(130))[
        #h(0.35em) mariage #married #h(0.35em)
      ]
    ]
  ]
}

// "59.0 mm" rather than Typst's 590/10, and no French decimal comma: these are
// millimetres of paper, not prose.
#let mm(length) = {
  let tenths = calc.round(length / 1mm * 10)
  str(calc.floor(tenths / 10)) + "." + str(calc.rem(tenths, 10))
}

// How much room the tree needs on each axis, in millimetres. A prototype's
// job here is to produce a number, not a squeezed page.
//
// `bar` is how much room one generation takes side by side; `stack` is how tall
// its tallest card is. Which of the two runs out of paper depends on the
// orientation, and that is the whole question.
#let row-report(
  orientation: "vertical",
  gutter: 1.2mm,
  gap: 7mm,
  name-size: 7pt,
  from-depth: 0,
  per-row: 99,
) = context {
  let rows = generations.filter(g => g.depth >= from-depth).map(g => {
    let units = g.units.map(c => {
      let m = measure(card(c, name-size: name-size))
      (w: m.width, h: m.height)
    })
    // A generation that had to be wrapped is as wide as its widest ROW, not as
    // wide as itself — that is the whole point of wrapping it. And a wrapped
    // generation is as TALL as all its rows, not as one.
    let bar-all = total(units.map(m => m.w)) + gutter * (units.len() - 1)
    let per = calc.min(per-row, calc.max(units.len(), 1))
    let wrapped = if bar-all > 100mm and units.len() > per-row { chunk(units, per) } else { (units,) }
    let bars = wrapped.map(row => total(row.map(m => m.w)) + gutter * (row.len() - 1))
    (
      depth: g.depth,
      count: units.len(),
      rows: wrapped.len(),
      bar: calc.max(..bars),
      bar-all: bar-all,
      pile: total(units.map(m => m.h)) + gutter * (units.len() - 1),
      stack: total(wrapped.map(row => calc.max(..row.map(m => m.h)))) + gap * (wrapped.len() - 1),
    )
  })
  let widest-bar = calc.max(..rows.map(r => r.bar))
  let tallest-pile = calc.max(..rows.map(r => r.pile))
  let all-bars = total(rows.map(r => r.bar-all)) + gap * (rows.len() - 1)
  let all-stacks = total(rows.map(r => r.stack)) + gap * (rows.len() - 1)

  // What runs along the page, what runs across it, and what each has to fit in.
  // A wrapped generation costs an extra row, which shows up on the along axis.
  let along = if orientation == "vertical" { all-stacks } else { all-bars }
  // The A5 text block is 100 mm wide and 178 mm tall: 148 - 35 - 13, and
  // 210 - 15 - 17.
  let along-available = if orientation == "vertical" { 178mm } else { 100mm }
  let along-name = if orientation == "vertical" { [Hauteur] } else { [Largeur] }
  let across = if orientation == "vertical" { widest-bar } else { tallest-pile }
  let across-available = if orientation == "vertical" { 100mm } else { 178mm }
  let across-name = if orientation == "vertical" { [Largeur] } else { [Hauteur] }
  let heading = if orientation == "vertical" {
    [Générations sur une barre, l'une sous l'autre.]
  } else {
    [Générations sur une colonne, l'une à côté de l'autre.]
  }

  set text(size: 6.5pt, fill: luma(120))
  heading
  linebreak()
  for r in rows {
    if r.count > 1 [
      Génération #(r.depth + 1) : #r.count unités
      #if r.rows > 1 [ sur #r.rows rangées]#h(0.4em)
      #mm(r.bar) mm#linebreak()
    ]
  }
  linebreak()
  [#along-name total : *#mm(along) mm* pour *#mm(along-available) mm* disponibles.]
  linebreak()
  [#across-name de la plus grosse : *#mm(across) mm* pour *#mm(across-available) mm* disponibles.]
  linebreak()
  if along > along-available or across > across-available {
    [
      #let d-along = calc.max(along - along-available, 0pt)
      #let d-across = calc.max(across - across-available, 0pt)
      #if d-along > 0pt [Débordement : *#mm(d-along) mm* en #lower(along-name).]
      #if d-across > 0pt [Débordement : *#mm(d-across) mm* en #lower(across-name).]
    ]
  } else {
    [Rien ne déborde.]
  }
}

// Position every unit on the page, then draw the connectors between them.
//
// `orientation` is "vertical" (generations run down the page, siblings fan out
// left to right) or "horizontal" (generations run across the page, siblings
// stack).
#let draw-tree(
  orientation,
  width: 100mm,
  height: 150mm,
  gutter: 1.2mm,
  gap: 7mm,
  name-size: 7pt,
  from-depth: 0,
  to-depth: none,
  per-row: 99,
) = context {
  let hair = luma(150)
  let gaps = generations.filter(g => g.depth >= from-depth and (to-depth == none or g.depth <= to-depth))

  // Measure every card, pack each generation at its natural size, and centre
  // the packed row. A generation too wide for the measure is WRAPPED: it is
  // split into rows of `per-row` units, and the connector into it becomes an
  // elbow rather than a bar.
  let placed = ()
  for g in gaps {
    let measured = g.units.map(c => {
      let m = measure(card(c, name-size: name-size))
      (couple: c, w: m.width, h: m.height)
    })
    if orientation == "vertical" {
      // Wrap only what does not fit. A generation that fits is left alone even
      // if `per-row` would have split it — the point is to fit the measure, not
      // to impose a uniform row length.
      let full-w = total(measured.map(m => m.w)) + gutter * (measured.len() - 1)
      let rows = if full-w > width and measured.len() > per-row {
        chunk(measured, per-row)
      } else {
        (measured,)
      }
      let y = 0pt
      for (ci, row) in rows.enumerate() {
        let row-w = total(row.map(m => m.w)) + gutter * (row.len() - 1)
        let start = -(row-w - width) / 2
        let row-h = calc.max(..row.map(m => m.h))
        for m in row {
          placed.push((
            couple: m.couple,
            x: start + m.w / 2,
            y: y + row-h / 2,
            w: m.w,
            h: m.h,
            depth: g.depth,
            sub: ci,
          ))
          start += m.w + gutter
        }
        y += row-h + if ci < rows.len() - 1 { gap } else { 0pt }
      }
    } else {
      let stack-h = total(measured.map(m => m.h)) + gutter * (measured.len() - 1)
      let top = -(stack-h - height) / 2
      for m in measured {
        placed.push((
          couple: m.couple,
          x: m.w / 2,
          y: top + m.h / 2,
          w: m.w,
          h: m.h,
          depth: g.depth,
          sub: 0,
        ))
        top += m.h + gutter
      }
    }
  }

  // Walk the generations in order, offsetting each along the main axis.
  let offsets = (0mm, 0mm)
  let by-depth = ()
  let last-depth = gaps.last().depth
  for d in gaps.map(g => g.depth) {
    if orientation == "vertical" {
      let rows = ()
      let subs = placed.filter(p => p.depth == d).map(p => p.sub).dedup()
      for (i, sub) in subs.enumerate() {
        let row = placed.filter(p => p.depth == d and p.sub == sub)
        let row-h = calc.max(..row.map(p => p.h))
        offsets.at(0) += row-h / 2
        for p in row {
          rows.push((couple: p.couple, x: p.x, y: offsets.at(0), w: p.w, h: p.h, depth: d, sub: sub))
        }
        offsets.at(0) += row-h / 2
        // A gap between rows, but never a trailing one — that would count as
        // height the tree does not use and push the last row onto a new page.
        if i < subs.len() - 1 or d != last-depth { offsets.at(0) += gap }
      }
      by-depth.push(rows)
    } else {
      let row = placed.filter(p => p.depth == d)
      let row-w = calc.max(..row.map(p => p.w))
      offsets.at(0) += row-w / 2
      by-depth.push(row.map(p => (
        couple: p.couple,
        x: offsets.at(0),
        y: p.y,
        w: p.w,
        h: p.h,
        depth: d,
        sub: p.sub,
      )))
      if d != last-depth { offsets.at(0) += gap }
    }
  }
  placed = by-depth.flatten()

  // Classic bracket: a stem out of the parent, a bar across the children, and
  // a stem into each child.
  let connect(parent, kid, stroke) = {
    if orientation == "vertical" {
      let from = (parent.x, parent.y + parent.h / 2)
      let to = (kid.x, kid.y - kid.h / 2)
      let bar = (from.at(1) + to.at(1)) / 2
      place(dx: from.at(0), dy: from.at(1), line(end: (0mm, bar - from.at(1)), stroke: stroke))
      place(dx: to.at(0), dy: bar, line(end: (0mm, to.at(1) - bar), stroke: stroke))
      place(
        dx: calc.min(from.at(0), to.at(0)),
        dy: bar,
        line(end: (calc.abs(to.at(0) - from.at(0)), 0mm), stroke: stroke),
      )
    } else {
      let from = (parent.x + parent.w / 2, parent.y)
      let to = (kid.x - kid.w / 2, kid.y)
      let bar = (from.at(0) + to.at(0)) / 2
      place(dx: from.at(0), dy: from.at(1), line(end: (bar - from.at(0), 0mm), stroke: stroke))
      place(dx: bar, dy: to.at(1), line(end: (to.at(0) - bar, 0mm), stroke: stroke))
      place(
        dx: bar,
        dy: calc.min(from.at(1), to.at(1)),
        line(end: (0mm, calc.abs(to.at(1) - from.at(1))), stroke: stroke),
      )
    }
  }

  let connectors = ()

  // A wrapped generation cannot be reached by a single bar. Two arrangements
  // both work on paper; one of them does not:
  //
  //   ✗ one rule running BETWEEN the rows, upper row above it and lower row
  //     below — the stub into an upper card then runs the full height of that
  //     card, straight through the name on it.
  //
  //   ✓ a ladder: each row gets its own bar in the gutter above it, and a
  //     spine down the left margin joins the bars. Every stub is short, the
  //     parent's stem lands on the first bar, and nothing crosses a name.
  let connect-wrapped(parent, kids, stroke) = {
    let subs = kids.map(k => k.sub).dedup()
    let spine = calc.min(..kids.map(k => k.x - k.w / 2)) - 1.5mm
    let bars = ()
    let above = parent.y + parent.h / 2
    for s in subs {
      let row = kids.filter(k => k.sub == s)
      let row-top = calc.min(..row.map(k => k.y - k.h / 2))
      let bar-y = (above + row-top) / 2
      bars.push((y: bar-y, row: row))
      above = calc.max(..row.map(k => k.y + k.h / 2))
    }
    // The spine, and each bar reaching across from it to its row.
    place(
      dx: spine,
      dy: bars.first().y,
      line(end: (0mm, bars.last().y - bars.first().y), stroke: stroke),
    )
    for b in bars {
      let right = calc.max(..b.row.map(k => k.x + k.w / 2))
      place(dx: spine, dy: b.y, line(end: (right - spine, 0mm), stroke: stroke))
      for k in b.row {
        place(dx: k.x, dy: b.y, line(end: (0mm, k.y - k.h / 2 - b.y), stroke: stroke))
      }
    }
  }

  for c in couples {
    // Connect every child to their next-generation unit, including children
    // who have no partner and therefore appear as a single-person node. If a
    // person has multiple unions, each union is a distinct target unit.
    let parent = placed.filter(p => p.couple == c)
    if parent.len() == 0 { continue }
    let parent = parent.first()
    let kids = placed.filter(p =>
      p.depth == parent.depth + 1
        and c.children.any(id =>
          p.couple.people.contains(id)
            or p.couple.at("individual", default: "") == id
        )
    )
    let stroke = if c.at("focus", default: false) { 0.6pt + luma(60) } else { 0.3pt + hair }
    let wrapped = kids.map(kid => kid.sub).dedup().len() > 1
    if wrapped {
      connectors.push(connect-wrapped(parent, kids, stroke))
    } else {
      for kid in kids {
        connectors.push(connect(parent, kid, stroke))
      }
    }
  }

  // The tree is drawn at its natural extent. Where it is wider or taller than
  // the page, it is allowed to run off — clipping it would hide the very fact
  // the numbers are reporting.
  block(
    width: if orientation == "vertical" { width } else { offsets.at(1) },
    height: if orientation == "vertical" { offsets.at(0) } else { height },
  )[
    #for con in connectors [#con]
    #for p in placed [#place(dx: p.x - p.w / 2, dy: p.y - p.h / 2, card(p.couple, name-size: name-size))]
  ]
}
