# Glossary

The vocabulary the skills use when laying out and building this book. Terms here are
deliberate: they exist to keep three different kinds of text from being confused.

## Source text

Everything carried over from `text/Assemblage.odt` **except its images and their captions** —
the narrative, the 56 headings, and the genealogical names.

**Never altered.** Reproduced character-for-character, including typos, merged runs, and
stray characters.

The captions that sat in the ODT beside its photographs are *not* source text: they are
discarded, and captions are rewritten for the consolidated photograph set. See
[caption](#caption).

### The one named exception: chapter banners in title case

Three source-text paragraphs — `LA SAGA LETESSIER`, `MON ENFANCE`, `ALAIN LETESSIER` — are
set in **title case** rather than the capitals the author wrote.

This is a deliberate exception, taken by the author after being told exactly what it costs,
and it is the **only** one. It alters the case of the characters, which the rule above
forbids. It exists because three lines of shouting capitals read as an error in an otherwise
quiet book.

The transformation is applied at render time, by name, from a list — never by editing the
extracted source text. So the intermediate stays faithful, the independent verifier still
passes, and this stays the single place where the book shows something other than what was
written. Every future exception must be argued for on its own and added to that list. There
is no blanket permission here.

### The second named exception: one chapter removed

The source document's `Table des matieres` heading headed a chapter with nothing under it —
the contents it referred to were discarded, because they are not source text, and the book
generates its own. The author's decision is to remove the empty chapter rather than print
the same two words twice, once above a real contents and once above nothing.

**The words are still in the book**: they head the contents page, which is where they
belong. What is removed is the duplicate, not the text. The rule above would have required
both occurrences to be printed; this is the one place where a source-text heading is not.

### The third named exception: an accepted glyph substitution

The source text uses a superscript `e` — U+1D49, as in *« classe de 5ᵉ »* — which **TeX Gyre
Pagella does not have**. Typst answers a missing glyph by silently reaching for a font it
ships itself, so those two words are set in Typst's built-in Libertinus Serif: a face not
pinned, not chosen, and not the book's.

The author has accepted this after seeing it. The test suite records the acceptance as an
allowlist of exactly one codepoint rather than switching the check off, so a character
nobody has looked at still fails the build.

### The fourth named exception: the manuscript's name lines, replaced by the tree

The `Arbre Genealogique` chapter is about 170 paragraphs of names and dates — the
author's hand-drawn tree, flattened by the ODT into a linear list. The book replaces that
list with a **new artefact built from it**: the convergence of the two ancestral couples,
drawn as a diagram above the marriage of 1938, and the descendants listed as a register
below it.

This removes source text that the definition above calls source text — *the genealogical
names* — so it needs saying plainly. What is removed is the **duplicate**, not the
information: every name, date and relationship in the manuscript's list appears in the
artefact, and the chapter's own prose — its Preface, the Simone Weil quotation — is
untouched.

One consequence the author has decided deliberately. The manuscript's list reads
`Christiane GUIMONNEAU (18 - 2008)`; the chapter on Chantal reads `1918-2008`. Because the
list is no longer printed, the book prints `1918` and the discrepancy never reaches the
reader. Two source characters are therefore *corrected in the artefact* rather than
reproduced — the only place in this book where that happens, and it is a consequence of the
suppression above rather than a licence of its own.

The suppression, like every other exception, is applied by name and by list — never by
editing the extracted source text. The intermediate stays faithful, the independent verifier
still passes, and this stays a decision recorded in one place.

## Caption

(*la légende*) The new text that accompanies a photograph: its date, the names of the
people in it, and optionally a place or a one-line note.

Written for this book, not carried from the ODT. Captions are generated from the record in
`pictures/pictures.md`, never typed into the book source by hand, so a corrected date
propagates everywhere at once.

A caption belongs to its photograph and may share a page with it. It is not body text.

## Page furniture

(*la mise en page* — folios, titres courants) The structural text of the book that the build
generates: page numbers, running heads, chapter openings, the title page, the colophon.

New text. Never source text, never a caption. Generated by the build, so it reflows when the
layout changes.

## Photograph

(*la photographie*) A dated image in `pictures/`, eligible to appear in the book.

To be in the book at all, a photograph must carry a date and the names of the people in it.
An undated photograph is not yet a candidate — see the photographs in `pictures/_from-odt/`,
which are extracted from the ODT and are candidates only.

## Proof text

Prose written only to exercise the type system — the French character repertoire, the
hyphenation rules, the measure. Never source text, never a caption, never page furniture.

It exists so that a defect in typesetting is caught by the build rather than by the day
the real text arrives wearing it. It has no place in the finished book.

## The rule that governs all three

**Source text is reproduced character-for-character; captions and page furniture are new.**

A page carries either source text or photographs — never both. A caption may share a page
with its photograph, because a caption is part of the photograph rather than a departure
into prose. This is what keeps the book from becoming a scrapbook.