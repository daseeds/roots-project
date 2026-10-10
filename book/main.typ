// The book.
//
// PROVISIONAL BY DESIGN. This slice is the build foundation: it proves the
// pipeline and the text are sound. It resolves no design decision. The typeface
// here is a placeholder — choosing one belongs to the type-scale ticket, and
// the candidate comparison belongs to the font prototype.
//
// The prose below is written for this proof. It is NOT source text: source text
// comes from text/Assemblage.odt and is extracted character-for-character by a
// separate step. Nothing here may be mistaken for the book's words.

// ---------------------------------------------------------------------------
// Geometry. Trim, bleed and binding are fixed by the resolved
// broché-requirements ticket: A5 portrait, perfect-bound, 3 mm bleed with none
// at the spine. The inside margin is the author's decision — see the type-scale
// ticket, and the comparison sheet it was chosen from.
//
// The wider inside margin is a deliberate departure from the 15 mm the research
// ticket recommended. Perfect binding needs no gutter, so this space is not
// spent on the binding; it is given to the thumb and to the eye at the gutter.
// It costs 20 mm of measure, and the measure was judged worth it.
// ---------------------------------------------------------------------------
#set page(
    "a5",
    binding: left,
    margin: (inside: 35mm, outside: 13mm, top: 15mm, bottom: 17mm),
    bleed: (top: 3mm, bottom: 3mm, inside: 0pt, outside: 3mm),
)

// ---------------------------------------------------------------------------
// Language. This MUST be set globally, on `set`, not per-element on `text`.
//
// Typst 0.15.1 feeds the hyphenation engine from the document-level language.
// Setting it per element — #text(lang: "fr")[...] — changes justification but
// silently leaves hyphenation patterns unswitched, so the book would set in
// English patterns while looking correctly French. Verified during the
// toolchain ticket; asserted by the test suite.
// ---------------------------------------------------------------------------
#set text(
    // CHOSEN by the author from the rendered comparison, not from a specimen.
    // TeX Gyre Pagella: a Palatino-class old-style serif, warmer and more open
    // than EB Garamond, which read better against these photographs and these
    // memories. See the type-scale ticket.
    font: "TeX Gyre Pagella",
    // Also chosen: 10.5 pt on a 13 pt leading, judged at reading size in the
    // comparison sheets rather than taken from a scale.
    size: 10.5pt,
    lang: "fr",
    hyphenate: true,
)

#set par(justify: true, leading: 13pt)

// ---------------------------------------------------------------------------
// Front matter — placeholder. Decided by the front/back-matter decision, which
// has not been made.
// ---------------------------------------------------------------------------
#align(center)[
  #v(28mm)
  #text(size: 22pt)[Sommaire de l'essai]
  #v(6mm)
  #text(size: 11pt)[Épreuve de composition]
]

#v(12mm)

// ---------------------------------------------------------------------------
// Proof of French typesetting. Every glyph class the book will need, at reading
// size. The accented capitals and œ/Œ are present in the source text; the
// guillemets exercise French spacing.
// ---------------------------------------------------------------------------
Réseau extraordinairement arrangements : la maison demeurait silencieuse
pendant que le petit bois crépitait dans la cheminée. Les enfants se levaient
à la hâte, sans un mot, comme si le moindre bruit avait le pouvoir de rompre un
équilibre délicat.

Écrit à Âgeron, près de la Çreuse. Accentues : ÉÈÊËÀÂÇÎÏÔÙÛŸŒÆ.
// No raw/code spans anywhere in this book: Typst falls back to an UNPINNED
// system font for raw text, which made the build's output depend on whatever
// fonts the machine happened to have. An earlier draft had a word in backticks
// and pulled DejaVu Sans Mono into the PDF.
Guillemets : « espaces insécables », and proper nouns that refuse to
syllable politely : GUIMONNEAU, LETESSIER, BINQUENAIS.

// The full French repertoire the source text needs, exercised explicitly. A
// proof page that only happened to contain capitals would leave the lowercase
// accents and the œ ligature untested until the day the real text reached them.
// The German-diaeresis letters are here too, not because French needs them but
// because this family has Stalag and prisoner-of-war correspondence in its
// history, and names of German origin can turn up anywhere in it.
Répertoire : é è ê ë à â ç î ï ô ù û ü ÿ œ Œ æ Æ ö Ö « »  — all present.

#pagebreak()

// ---------------------------------------------------------------------------
// A photograph, placed by path, on a page of its own.
//
// No body text shares this page — the rule the glossary fixes. A caption
// belongs to its photograph and may share its page, so it is neither source
// text nor page furniture: those are the two categories the glossary keeps
// apart, and a caption is a third thing, generated from the photograph record.
//
// KNOWN BREACH, temporary: the glossary says a caption is never typed into the
// book source by hand, and this one is. pictures/pictures.md — the record the
// caption should be generated from — does not exist yet; it is the output of
// the photograph-consolidation ticket, which is the author's work. This line
// is a placeholder and is replaced by generated captions once that record
// exists. Flagged rather than quietly kept.
// ---------------------------------------------------------------------------
#figure(
    // Root-relative, because Typst resolves bare paths against the .typ file's
    // own directory, not the project root. The consolidation ticket renames
    // these to `YYYY_slug.jpg`, which also retires the space in this one.
    image("/pictures/bateau filleuls.jpg", width: 100%),
    caption: [_Bateau, 1971 — légende provisoire._],
    // "Fig. 1." is not this book's furniture: a caption is a date and names, not
    // a numbered figure reference.
    supplement: none,
)