// PROTOTYPE — throwaway. See ./README.md
//
// The family-tree data is transcribed from .scratch/livre-famille/spec.md,
// "Arbre Genealogique". That spec is the authority for this artefact; names,
// spelling, dates and explicit unknowns are carried as written. In particular,
// "xx" is the spec's visible unknown partner, and empty dates stay empty.
//
// The graph is not a simple tree: two ancestral couples converge on the
// Christiane GUIMONNEAU × Marcel LETESSIER marriage, and Catherine and Charlotte
// each appear in two separate unions. The source spells those unions out, so
// they are represented as separate couple records sharing the same person ID.

// id -> person record. Absent/empty dates mean the spec gives no date.
#let people = (
  // Generation 1 and 2: two ancestral branches.
  (id: "clement", name: "Clément GUIMONNEAU", born: "?", died: "?"),
  (id: "florence", name: "Florence Nathalie FOUINEAU", born: "?", died: "?"),
  (id: "albert-guimonneau", name: "Albert Jérome GUIMONNEAU", born: "1882", died: "1952"),
  (id: "augustine", name: "Augustine Juliette DAVID", born: "1883", died: "1934"),
  (id: "michel", name: "Michel LETESSIER", born: "1837", died: "1909"),
  (id: "marie-audiau", name: "Marie AUDIAU", born: "1839", died: "1901"),
  (id: "henri", name: "Henri LETESSIER", born: "1883", died: "1915"),
  (id: "marie-guerineau", name: "Marie GUERINEAU", born: "1885", died: "1973"),

  // Generation 3. The four children of Henri and Marie are all represented;
  // only Marcel continues into the focus marriage.
  (id: "christiane", name: "Christiane GUIMONNEAU", born: "1918", died: "2008"),
  (id: "marcel", name: "Marcel LETESSIER", born: "1913", died: "1978"),
  (id: "leonie", name: "Leonie LETESSIER", born: "1910", died: "1992"),
  (id: "maurice", name: "Maurice LETESSER", born: "1912", died: "1913"),
  (id: "albert-letessier", name: "Albert LETESSIER", born: "1914", died: "1985"),

  // Children of Christiane and Marcel.
  (id: "bernadette", name: "Bernadette LETESSIER", born: "1938"),
  (id: "christian", name: "Christian LETESSIER", born: "1939"),
  (id: "anne-marie", name: "Anne-Marie LETESSIER", born: "1946"),
  (id: "chantal", name: "Chantal LETESSIER", born: "1953"),
  (id: "francoise", name: "Francoise LETESSIER", born: "1953"),
  (id: "alain", name: "Alain LETESSIER", born: "1957"),

  // Generation 4 partners and children.
  (id: "monique", name: "Monique LANDAIS", born: "1944"),
  (id: "nicolas", name: "Nicolas", born: "1973", note: "fils de Monique adopté par Christian"),
  (id: "louis", name: "Louis MALLE", born: "1943", died: "2020"),
  (id: "andre", name: "André JOYEAU"),
  (id: "alban", name: "Alban JOYEAU", born: "1973"),
  (id: "catherine", name: "Catherine JOYEAU", born: "1974"),
  (id: "emmanuel", name: "Emmanuel JOYEAU", born: "1976"),
  (id: "vincent", name: "Vincent JOYEAU", born: "1983"),
  (id: "pascal", name: "Pascal JEAN", born: "1954"),
  (id: "cyril", name: "Cyril JEAN", born: "1980"),
  (id: "marion", name: "Marion JEAN", born: "1982"),
  (id: "justine", name: "Justine JEAN", born: "1987"),
  (id: "nelly", name: "Nelly ROUDIL"),
  (id: "erwan", name: "Erwan LETESSIER", born: "1982"),
  (id: "charlotte", name: "Charlotte LETESSIER", born: "1984"),
  (id: "alexandre", name: "Alexandre"),
  (id: "arnaud", name: "Arnaud"),
  (id: "magalie", name: "Magalie", born: "1976"),
  (id: "katia", name: "Katia", born: "1978"),
  (id: "aurelie", name: "Aurélie", born: "1989"),
  (id: "fangyao", name: "Fangyao CHEN", born: "1985"),
  (id: "jonathan", name: "Jonathan CHARTUS"),
  (id: "alexis", name: "Alexis DUPUIS"),
  (id: "unknown-charlotte-1", name: "xx"),
  (id: "unknown-charlotte-2", name: "xx"),
  (id: "pha", name: "Pha", born: "1978"),

  // Generation 5 descendants.
  (id: "sujin", name: "Sujin", born: "1979"),
  (id: "julie", name: "Julie", born: "2013"),
  (id: "anne", name: "Anne", born: "2016"),
  (id: "bastien", name: "Bastien", born: "2003"),
  (id: "maxime", name: "Maxime", born: "2005"),
  (id: "maelle", name: "Maelle", born: "2007"),
  (id: "clara", name: "Clara", born: "2009"),
  (id: "achille", name: "Achille"),
  (id: "isaac", name: "Isaac", born: "2008"),
  (id: "elina", name: "Elina", born: "2017"),
  (id: "timae", name: "Timaé", born: "2019"),
  (id: "laurane", name: "Laurane", born: "2003"),
  (id: "leonard", name: "Léonard", born: "2006"),
  (id: "alice", name: "Alice JEAN", born: "2016"),
  (id: "abel", name: "Abel CHARTUS", born: "2017"),
  (id: "nino", name: "Nino CHARTUS", born: "2022"),
  (id: "bilal", name: "Bilal DUPUIS", born: "2014"),
  (id: "liam", name: "Liam DUPUIS", born: "2016"),
  (id: "norah", name: "Norah", born: "2005"),
  (id: "julia", name: "Julia", born: "2008"),
  (id: "manon", name: "Manon", born: "2010"),
  (id: "esteban", name: "Esteban", born: "2010"),
)

// A couple/union is a list of one or two people and their named children. A
// person may occur in more than one union (Catherine, Charlotte). A union with
// no children is represented by an empty children array and simply ends after
// the parent names. The spec's empty child-list convention means no descendants.
#let couples = (
  // Generation 1.
  (people: ("clement", "florence"), children: ("albert-guimonneau",)),
  (people: ("michel", "marie-audiau"), children: ("henri",)),

  // Generation 2.
  (people: ("albert-guimonneau", "augustine"), married: "1906", children: ("christiane",)),
  (people: ("henri", "marie-guerineau"), children: ("leonie", "maurice", "marcel", "albert-letessier")),

  // Generation 3.
  (
    focus: true,
    people: ("christiane", "marcel"),
    married: "1938",
    children: ("bernadette", "christian", "anne-marie", "chantal", "francoise", "alain"),
  ),

  // Generation 4.
  (people: ("christian", "monique"), children: ("nicolas",)),
  (people: ("anne-marie", "andre"), children: ("alban", "catherine", "emmanuel", "vincent")),
  (people: ("chantal", "pascal"), children: ("cyril", "marion", "justine")),
  (people: ("alain", "nelly"), children: ("erwan", "charlotte")),
  (people: ("bernadette", "louis"), children: ()),

  // Generation 5 unions and their named children.
  (people: ("nicolas", "sujin"), children: ("julie", "anne")),
  (people: ("alban", "magalie"), children: ("bastien", "maxime", "maelle", "clara")),
  (people: ("catherine", "alexandre"), children: ("achille",)),
  (people: ("catherine", "arnaud"), children: ("isaac",)),
  (people: ("emmanuel", "katia"), children: ("laurane", "leonard")),
  (people: ("vincent", "aurelie"), children: ("elina", "timae")),
  (people: ("cyril", "fangyao"), children: ("alice",)),
  (people: ("marion", "jonathan"), children: ("abel", "nino")),
  (people: ("justine", "alexis"), children: ("bilal", "liam")),
  (people: ("charlotte", "unknown-charlotte-1"), children: ("norah",)),
  (people: ("charlotte", "unknown-charlotte-2"), children: ("julia", "manon", "esteban")),
  (people: ("erwan", "pha"), children: ()),
)

#let person(id) = people.filter(p => p.id == id).first()

#let couples-of(id) = couples.filter(c => c.children.contains(id))

#let depth(id) = {
  let owners = couples-of(id)
  if owners.len() == 0 { 0 } else {
    calc.max(..owners.first().people.map(depth)) + 1
  }
}

#let span(p) = {
  let b = p.at("born", default: "")
  let d = p.at("died", default: "")
  if b == "" and d == "" { "" } else {
    let left = if b == "" { "?" } else { b }
    if d == "" { left } else { left + "–" + d }
  }
}

#let partnered = couples.map(c => c.people).flatten()

// Couples/individuals grouped by their graph depth. For people who appear in
// several unions, each union remains a separate unit at the shared depth.
#let units-at(d) = {
  let cs = couples.filter(c => c.people.len() > 0 and depth(c.people.at(0)) == d)
  let loose = people.filter(p => not partnered.contains(p.id) and depth(p.id) == d)
  cs + loose.map(p => (people: (p.id,), children: (), individual: p.id))
}

#let generations = {
  let d = calc.max(..people.map(p => depth(p.id)))
  range(d + 1).map(i => (depth: i, units: units-at(i)))
}

#let focus-couple = couples.filter(c => c.at("focus", default: false)).first()

#let page-setup(body) = {
  set page(
    "a5",
    binding: left,
    margin: (inside: 35mm, outside: 13mm, top: 15mm, bottom: 17mm),
  )
  set text(font: "TeX Gyre Pagella", size: 10.5pt, lang: "fr")
  set par(justify: false, first-line-indent: 0pt, leading: 13pt)
  body
}
