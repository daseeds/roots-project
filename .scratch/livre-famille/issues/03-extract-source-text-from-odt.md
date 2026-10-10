Type: task
Status: open

# Extract the source text from the ODT into a clean intermediate

Blocks: [Choose the typeface and the type scale](06-typeface-and-type-scale.md) — a type
scale chosen against a sample rather than the real text is a guess — and
[Prototype the family tree](07-prototype-the-family-tree.md), which needs the names and
dates in a readable form.

## Question

Turning `text/Assemblage.odt` into a clean, structure-only source that later tickets can
reason about, with the three kinds of text kept strictly apart per `GLOSSARY.md`.

Nothing in the source text is changed. This is a *separation* job, not an editing job.

## Checklist

- [ ] Extract the **56 headings** in document order, and the hierarchy behind them, from the
      ODT's table of contents. The body outline is destroyed — only 9 paragraphs carry real
      heading styles — so the TOC is the only surviving record of the structure. Match each
      entry to its body paragraph by normalised text; all 56 resolve.
- [ ] Separate **source text** from the ODT's **captions**. Captions sit inside ordinary
      paragraphs, sometimes in the image paragraph, sometimes in the next one, sometimes
      absent. They are discarded, not carried. Two headings have merged into their
      neighbouring sentence (`FamilleLETESSIER / GUIMONNEAULe numéro 6`); the merged run is
      source text and stays exactly as it is.
- [ ] Preserve the **empty paragraphs** (633 of 1,248 are empty) as structure, not noise.
      Many encode spacing around images that the new layout will replace — but blank lines
      inside the prose are not decoration and must not be silently reflowed away.
- [ ] Record the **front matter** as it stands: table of contents (entries only, page numbers
      are regenerated), title pages, and the order they appear in.
- [ ] Keep the **footnote** — a single one, at `¶1038`, pointing at
      `fr.wikipedia.org/wiki/Stalag_VIII_C` — and decide how a footnote renders in this
      layout.
- [ ] Emit the result as a plain, readable intermediate — one file per top-level section —
      and **report the word count of the extracted source text** so it can be checked
      against the ODT's 17,354 words. Any discrepancy is an extraction bug, not a decision.
- [ ] Extract the 20 embedded images to `pictures/_from-odt/` as candidates, with their
      original embedded filenames, and flag which are documents rather than photographs
      (marriage certificate, POW letter, street sign, newspaper clipping, road map).

## Answer

_Not yet resolved._