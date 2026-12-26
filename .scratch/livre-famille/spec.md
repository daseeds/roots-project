# Build foundation for the family book

Type: spec
Status: ready-for-agent

## Problem Statement

The story of a family exists as a single 23 MB LibreOffice document. It is not a manuscript
in any usable sense: it carries 68 paragraph styles left behind by a `.docx` conversion,
four different fonts at nine sizes, 633 empty paragraphs out of 1,248, two headings fused
into their neighbouring sentences, an outline destroyed by that same conversion, and no
French language tagging anywhere — so its hyphenation is wrong on every page. Twenty-four
photograph placements float and overlap in the margins at arbitrary coordinates. The table
of contents has page numbers wrong by about seven pages and cannot regenerate itself,
because the headings it refers to no longer exist as headings.

Turning this into a printed book means reproducing 17,354 words of French prose that must
never be altered by a single character, on pages that must also carry photographs, and
doing it in a way that still produces the same book in ten years.

Nothing to build on exists yet. There is no build, no toolchain, no intermediate
representation of the source text, and no assurance that any automated extraction of that
document would be faithful to it.

## Solution

A reproducible build foundation: a toolchain that installs itself, an extractor that
recovers the source text faithfully and records what it discarded, and a single build
entry point that emits a PDF at the geometry already settled for a perfect-bound A5
paperback.

The output of this slice is a **deliberately plain proof** — structurally correct,
typographically provisional. It carries no design decisions, because every design decision
that matters is still open on the map: the typeface and type scale, the picture-page grid,
and caption typography. What this slice proves is that the pipeline is sound and the text
is intact, so that those design decisions can be made on top of something that works rather
than on top of something assumed.

The central guarantee: **source text is reproduced character-for-character, and the build
fails if it is not.** A silently dropped paragraph can never reach a PDF.

## User Stories

1. As the book's author, I want the source text carried into the book character-for-character, so that my family's words are exactly what I wrote, thirty years from now.
2. As the book's author, I want typos and damaged fragments preserved rather than silently corrected, so that the text is honestly the text and not my later opinion about it.
3. As the book's author, I want the two headings that fused into their neighbouring sentences preserved as fused, so that fixing them is a decision I make consciously rather than an accident of tooling.
4. As the book's author, I want to know what was left behind during extraction, so that I can confirm nothing of value was silently dropped.
5. As the book's author, I want the 56 real section headings recovered and given a proper hierarchy, so that the book has structure rather than a flat wall of prose.
6. As the book's author, I want French hyphenation applied correctly, so that the text sets properly at a readable measure instead of breaking at English positions.
7. As the book's author, I want every photograph to carry its date and the names of the people in it, so that the pictures are evidence rather than decoration.
8. As the book's author, I want the date and names recorded once, in a table I fill in, so that correcting a date later is a one-character edit rather than a hunt through the book.
9. As the book's author, I want the documents embedded in the source document preserved as candidates, so that a marriage certificate and a wartime letter are not lost with the file they came from.
10. As the book's author, I want to add photographs from outside the original folders, so that the book can hold pictures I have not yet gathered.
11. As the book's author, I want a photograph without a date to be visibly not-yet-candidate, so that nothing reaches the book undated.
12. As the book's author, I want the empty paragraphs treated as structure rather than noise, so that deliberate spacing survives.
13. As the book's author, I want the build to refuse to produce a book if the text has drifted, so that a bug in extraction cannot become a printed mistake.
14. As the book's author, I want the extracted text's word count checked against the original, so that a whole missing chapter announces itself.
15. As a family reader, I want the text set at a size and measure that is comfortable to read for a whole afternoon, so that I finish the book rather than abandon it at page forty.
16. As a family reader, I want the pages to be either text or photographs and never both, so that the book reads as a book rather than as a scrapbook.
17. As a family reader, I want every photograph captioned with its date and names, so that I can place the person in time without guessing.
18. As a family reader, I want to see where one generation ends and the next begins, so that the family tree is legible at a glance.
19. As a family reader, I want a table of contents with correct page numbers, so that I can find the chapter about a particular person.
20. As a family reader, I want the footnote to still be a footnote, so that a source I cared enough to record is still findable.
21. As a family reader holding the printed book, I want it to open flat and stay open, so that I can read it one-handed while looking at a photograph.
22. As a family reader holding the printed book, I want the text not to disappear into the binding, so that the first and last words on a page are never lost.
23. As a family reader, I want photographs sharp enough to look at closely, so that I can recognise a face — accepting softness where the original is soft, but not accepting it where it is avoidable.
24. As a family reader, I want the same book whether I read a printed copy or a PDF, so that the digital copy is a faithful one.
25. As the print shop, I want the file at the exact trim size with bleed correctly applied, so that nothing important is trimmed away.
26. As the print shop, I want fonts embedded rather than outlined, so that the text reflows identically on my machine.
27. As the print shop, I want a page count within the range perfect binding can handle, so that the spine can be formed.
28. As the print shop, I want the cover generated last, once the page count is known, so that the spine width is right.
29. As someone rebuilding this book in ten years, I want the toolchain to install itself from a pinned definition, so that I do not need to remember what I installed.
30. As someone rebuilding this book in ten years, I want the same input to produce a byte-identical or near-identical output, so that a decision changed today is the only thing that changes tomorrow.
31. As someone rebuilding this book in ten years, I want the build tool itself kept out of the repository, so that a 50 MB binary is not mistaken for source.
32. As someone rebuilding this book in ten years, I want to know which decisions were settled and why, so that I do not silently reverse a choice whose reasoning I have forgotten.
33. As an agent maintaining the build, I want one entry point that produces the book, so that I test one thing rather than a chain of scripts.
34. As an agent maintaining the build, I want the build to fail loudly and specifically, so that I know which invariant broke without reading the whole pipeline.
35. As an agent maintaining the build, I want typography and content separated, so that choosing a typeface later touches no extraction logic.
36. As an agent maintaining the build, I want captions generated from the photograph record rather than typed into the book, so that correcting a date propagates everywhere at once.
37. As an agent maintaining the build, I want the discarded material listed rather than merely deleted, so that the decision to discard is auditable.
38. As an agent maintaining the build, I want the source text tagged as French at build time, so that hyphenation is correct without ever editing the text.

## Implementation Decisions

**Scope of this slice.** This spec covers the build foundation only — toolchain, faithful
extraction, and a build that emits a correct but unstyled PDF. It deliberately resolves no
design question. The typeface and type scale, the picture-page grid, caption typography and
the front and back matter remain open on the map and are out of scope here. This is a
scoping decision, not an oversight: design decisions made before the pipeline is proven
would be made on top of an assumption.

**The build engine is Typst.** It was chosen for layout control over arbitrary French
text and for producing a single self-contained PDF. Its limitation is recorded and accepted:
Typst cannot emit PDF/X or CMYK, its only print option being PDF 1.7 with a bleed box.
Colour management is therefore owned by a later pass or by the print shop, not by this
slice.

**The engine binary is never committed.** It is fetched by a pinned install step. The
repository holds the definition of the toolchain, not the toolchain.

**There is exactly one seam: the build entry point.** Everything is asserted by running the
build. A separate extraction-level test suite is deliberately not created — two seams mean
two things to keep in sync, and the text-fidelity assertion is sharper when it runs against
the real build.

**Text drift fails the build hard.** The build compares its extracted source text against
an independent second extraction of the original document, character for character. Any
difference is a build failure, not a warning. A warning-tolerant build produces plausible
wrong books, which is the one failure mode this project cannot afford.

**Word count is checked independently.** The extracted source text must match the
document's own reported word count. A discrepancy indicates an extraction bug and fails the
build. This catches an entire missing chapter, which a character-level comparison against
the same buggy extractor would not.

**The 56 headings are recovered from the source document's table of contents.** The body
outline was destroyed by the format conversion, so the table of contents is the only
surviving record of the structure. Each entry is matched to its body paragraph by normalised
text; all 56 resolve.

**Table of contents page numbers are regenerated and are not source text.** The 56 entry
titles are source text and are carried verbatim; the page numbers are a fact about layout
and are computed by the build.

**Captions in the source document are discarded, not carried.** They are not source text by
the glossary's definition, and captions are rewritten from the photograph record. Where a
caption line was damaged — the trailing `1960test` in the 1960 family portrait caption —
discarding it resolves the question of whether to preserve the damage.

**Empty paragraphs are preserved as structure.** 633 of 1,248 paragraphs are empty. Those
encoding spacing around photographs will be superseded by the layout; those inside prose
are structure and are not silently reflowed away.

**French language tagging is applied at build time.** The source document carries no language
tagging at all, so its hyphenation is currently English. Tagging is metadata applied at
render time and is not an alteration of the source text.

**The footnote is preserved.** There is exactly one, a source reference attached to a
wartime-camp entry in the 1971 travel journal. Its rendering is deferred to the type scale,
but its presence is not.

**The 20 embedded images are extracted as candidates, not used.** Six are documents rather
than photographs — a marriage certificate, a wartime letter, a street sign, a newspaper
clipping, a road map. They are preserved because losing them would lose family history, but
the source document's placement of them is discarded and their inclusion is a later decision.

**Geometry is fixed by the resolved research ticket** and is not re-decided here: trim
148.0 × 210.0 mm; mirrored gutter 15 mm inside, 13 mm outside; head 15 mm, foot 17 mm;
text block 120 × 178 mm; bleed 3 mm at top, bottom and fore-edge and zero at the spine.
First and last interior pages receive additional white at the spine edge where glue lands.

**The cover is not generated in this slice.** The cover width depends on a spine figure
that no printer publishes, so it stays provisional until a print shop is chosen.

**The typeface is explicitly provisional.** A face is chosen to render the proof and is
marked as such. The typeface decision belongs to the type-scale ticket.

**Photograph records are the single source of truth for captions.** Filenames carry a
sortable date and a short slug and nothing else; the full record — date, names, place,
note — lives in one table the build reads. A caption is never typed into the book by hand.

**Modules.** Four, with a deliberate seam between them:

- **The toolchain installer** — pins and fetches the engine and the text face. No design
  decisions.
- **The extractor** — the source document in, a structured intermediate out. Its only
  contract is fidelity: it may discard, it may restructure, it may never alter.
- **The verifier** — independently re-extracts from the source document and compares
  character-for-character and by word count. It shares no code with the extractor, since a
  shared bug would defeat the comparison.
- **The book assembler** — takes the intermediate and the photograph record, emits the PDF.
  Holds the geometry and knows nothing about where the text came from.

## Testing Decisions

**A good test here asserts externally observable behaviour only.** The tests assert what a
printed page or a PDF file contains, never how the extractor or assembler reaches that
result. Nothing asserts internal function signatures, intermediate data structures, or the
order in which modules run.

**There is one seam: the build entry point.** Run it; assert on the PDF and on the fidelity
report it emits. The ideal number of seams is one, and the fidelity requirement is sharpest
when exercised through the real build rather than against the extractor in isolation.

**What is asserted:**

- **Text fidelity, character for character** — the sharpest assertion in the project, and
  the one that guards the core constraint. The verifier's independent extraction must match
  the build's, with no differences.
- **Word count** — must match the source document's own count. Catches wholesale loss that
  a same-buggy-extractor comparison would miss.
- **Trim and bleed geometry** — the PDF's page boxes must express 148.0 × 210.0 mm trim
  with 3 mm bleed at top, bottom and fore-edge and zero at the spine.
- **Page count within range** — must fall between 40 and 828 pages, outside which perfect
  binding cannot form a credible spine.
- **Fonts embedded** — no font may be referenced without an embedded copy.
- **The page-purity rule** — no page carries both body text and photographs. This is the
  project's central design rule and should be asserted mechanically even before the picture
  layout exists, so that it is never retrofitted.

**Which modules are tested.** The verifier is the only module with a test suite, because it
is the only module whose failure is silent. The extractor's fidelity is tested *through* the
build rather than directly. The assembler is tested through the PDF. The toolchain
installer is tested by the build succeeding on a clean machine.

**Prior art.** There is none. The repository contains no code, no test framework, and no
existing build. Every convention here is new, which is why the seam count was kept at one
and the fidelity check was made a hard failure rather than a warning — with no prior art to
lean on, the assertions must be unambiguous.

## Out of Scope

- **The typeface and type scale**, including measure, leading, and the French hyphenation
  strategy. Open on the map.
- **The picture-page grid** — how many photographs to a page, and the rhythm of alternation
  between text and picture pages. Deferred because the final photograph count is not yet
  known; it lives in the map's *Not yet specified* rather than as a decision.
- **Caption typography** and how caption and photograph pair on a page.
- **Front and back matter** — title page, dedication, colophon, chapter openings, running
  heads. The distinction between source text and page furniture is fixed by the glossary,
  but what the front matter *says* is not decided.
- **The treatment of the 1971 travel journal**, whose twelve day-by-day entries are
  structurally unlike the memoir chapters around them.
- **Cover generation**, which cannot be finalised without a print shop's own spine figure.
- **Colour management**, which Typst cannot provide. A later pass or the print shop owns it.
- **Any restoration, colour correction, sharpening or upscaling of the photographs.** They
  are used at the resolution they have. A soft photograph is an honest one.
- **Choosing a printer, ordering copies, or anything past a print-ready file.**
- **Any alteration, correction, reordering or copy-editing of the source text**, without
  exception.

## Further Notes

**The photograph set is the critical path, and it is not the agent's to do.** Consolidating
the photographs and recovering their dates is the user's work, and 15 of the 18 existing
files carry no date in their metadata at all — those dates come from documents and from
memory. The picture-page grid cannot be decided until that reports a final count and a
distribution of aspect ratios.

**Resolution is the constraint that shaped this design.** No photograph in the collection
reaches 300 dpi at full-bleed A5; the best is 189 dpi and the smallest is about 31. This is
why photographs get pages of their own and are never mixed into text pages — not as an
aesthetic preference, but because at any meaningful size on a text page they would be too
soft to look at.

**The word "main text" is deliberately unused.** The glossary distinguishes source text,
caption, and page furniture, and the three have different rules about whether they may be
changed. Maintaining that distinction is what keeps the extraction honest.

**Nothing in this slice is committed.** The map and its tickets, the glossary and the
research findings are all untracked, so the whole effort can be re-run or discarded without
trace.

## Arbre Genealogique

# Generation 1

Clément GUIMONNEAU (?-?) et Florence Nathalie FOUINEAU (?-?)
 - Albert Jérome GUIMONNEAU

Michel LETESSIER (1837-1909) et Marie AUDIAU (1839-1901)
 - Henri LETESSIER

# Generation 2

Albert Jérome GUIMONNEAU (1882-1952) et Augustine Juliette DAVID (1883-1934)
 - Christiane GUIMONNEAU

Henri LETESSIER (1883-1915) et Marie GUERINEAU (1885-1973)
 - Leonie LETESSIER (1910-1992)
 - Maurice LETESSER (1912-1913)
 - Marcel LETESSIER (1913-1978)
 - Albert LETESSIER (1914-1985)

# Generation 3

Christiane GUIMONNEAU (1918-2008) et Marcel LETESSIER (1913-1978)
 - Bernadette LETESSIER (1938)
 - Christian LETESSIER (1939)
 - Anne-Marie LETESSIER (1946)
 - Chantal LETESSIER (1953)
 - Francoise LETESSIER (1953)
 - Alain LETESSIER (1957)

 # Generation 4

Christian LETESSIER (1939) et Monique LANDAIS (1944)
 - Nicolas (fils de Monique adopté par Christian)

Anne-Marie LETESSIER () et André JOYEAU ()
 - Alban JOYEAU (1973)
 - Catherine JOYEAU (1974)
 - Emmanuel JOYEAU (1976)
 - Vincent JOYEAU (1983)

Chantal LETESSIER (1953) et Pascal JEAN (1954)
 - Cyril JEAN (1980)
 - Marion JEAN (1982)
 - Justine JEAN (1987)

Alain LETESSIER (19xx) et Nelly ROUDIL ()
 - Erwan LETESSIER (1982)
 - Charlotte LETESSIER (1984)

Bernadette LETESSIER et Louis MALLE (1943-2020)

# Generation 5

Nicolas (1973) et Sujin (1979)
  - Julie (2013)
  - Anne (2016)

Alban JOYEAU et Magalie (1976)
  - Bastien (2003)
  - Maxime (2005)
  - Maelle (2007)
  - Clara (2009)

Catherine et Alexandre
  - Achille (2004)

Catherine et Arnaud
  - Isaac (2008)

Emmanuel JOYEAU et Katia (1978)
 - Laurane (2003)
 - Léonard (2006)

Vincent JOYEAU et Aurélie (1989)
 - Elina (2017)
 - Timaé (2019)

Cyril JEAN et Fangyao CHEN (1985)
 - Alice JEAN (2016)

Marion JEAN et Jonathan CHARTUS
 - Abel CHARTUS (2017)
 - Nino CHARTUS (2022)

Justine JEAN et Alexis DUPUIS
 - Bilal DUPUIS (2014)
 - Liam DUPUIS (2016)

Charlotte et xx
 - Norah (2005)

Charlotte et xx
 - Julia (2008)
 - Manon (2010)
 - Esteban (2010) 

Erwan LETESSIER et Pha (1978)