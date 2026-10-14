#!/usr/bin/env python3
"""Assemble the extracted source text into the book.

This is the join between two things that had been kept apart on purpose: the
verified source text from `build/source/document.jsonl`, and the typography
decided in the type-scale ticket.

The rule that governs it is in `GLOSSARY.md`. Source text is reproduced
character-for-character. The assembler may *arrange* it — decide where a
paragraph falls, which style sets it, which photograph faces it — and may not
change a character, with one named and declared exception: three chapter
banners set in title case, listed in `book/cased-exceptions.txt`.

Page geometry, from the resolved broché-requirements ticket and the author's
type-scale decision: A5 portrait, 35 mm inside, 13 mm outside. Chapters open
on a left page with a full-page photograph facing them on the right.

Read `GLOSSARY.md` first.
"""

from __future__ import annotations

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, "build", "source", "document.jsonl")
EXCEPTIONS = os.path.join(ROOT, "book", "cased-exceptions.txt")
REGIONS = os.path.join(ROOT, "book", "regions.txt")

# Chapters the author has removed, by their source-text heading. Only ever a
# heading that heads nothing: the contents it referred to were discarded as not
# source text, and the book generates its own.
SUPPRESSED_CHAPTERS = {"Table des matieres"}
OUT_DIR = os.path.join(ROOT, "build", "assembled")
STYLES = os.path.join(ROOT, "book", "styles.typ")

# Chapters that are front matter, or about something rather than someone. The
# author will name the facing photograph in pictures/pictures.md; until that
# record exists these use a placeholder.
PLACEHOLDER = "/pictures/1937_Mariage-Christiane-et-Marcel.jpg"


def load_exceptions(path: str = EXCEPTIONS) -> set[str]:
    if not os.path.exists(path):
        return set()
    entries = set()
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line and not line.startswith("#"):
                entries.add(line)
    return entries


def title_case(text: str) -> str:
    """Set capitals in title case. The one permitted alteration."""
    words = []
    for word in text.split(" "):
        if word.isupper() and len(word) > 1:
            words.append(word.capitalize())
        else:
            words.append(word)
    return " ".join(words)


def escape(text: str) -> str:
    """Protect Typst markup characters without changing the text.

    A backslash before them is markup, not source text: the characters that
    reach the page are unchanged.
    """
    return (
        text.replace("\\", "\\\\")
        .replace("#", "\\#")
        .replace("*", "\\*")
        .replace("_", "\\_")
        .replace("<", "\\<")
        .replace(">", "\\>")
        .replace("@", "\\@")
    )


def load_regions(path: str = REGIONS) -> dict:
    """How the book's regions are set. The author's decision, not an inference."""
    regions: dict[str, list] = {"genealogie": [], "verse": [], "questions": []}
    if not os.path.exists(path):
        return regions
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if ":" not in line or line.lstrip().startswith("#"):
                continue
            kind, _, value = line.partition(":")
            kind, value = kind.strip(), value.strip()
            if kind in regions:
                regions[kind].append(int(value) if value.isdigit() else value)
    return regions


def classify(records: list[dict], regions: dict) -> list[dict]:
    """Label each paragraph by region, so the assembler knows how to set it.

    Deliberately not by inference. An earlier version called any run of short
    paragraphs "verse", which set the Arbre Genealogique's records as song
    lyrics. Inferring this is how you end up typesetting somebody's
    grandmother as a limerick.
    """
    marked = []
    chapter = None
    chapter_titles = set(regions["genealogie"]) | set(regions["questions"])
    verse_paras = set(regions["verse"])

    for record in records:
        if record["kind"] == "heading" and record["level"] == 1:
            chapter = record["text"]

        role = record["kind"]
        if record["kind"] == "source":
            if record["index"] in verse_paras:
                role = "verse"
            elif chapter in regions["questions"] and record["text"].rstrip().endswith("?"):
                role = "question"
            elif chapter in regions["genealogie"] and chapter not in verse_paras:
                role = "genealogie"
        marked.append(dict(record, role=role, chapter=chapter))
    return marked


def emit_chapters(records: list[dict], exceptions: set[str]) -> tuple[list[str], list[str]]:
    """Emit Typst for every chapter, returning (chapter files, log lines)."""
    chapters: list[dict] = []
    current: dict | None = None
    for record in records:
        if record["kind"] == "heading" and record["level"] == 1:
            # The document's own "Table des matieres" heading heads an empty
            # chapter: the contents it referred to were discarded, because they
            # are not source text, and the book now has a real generated one.
            # The author's decision is to remove the chapter rather than print
            # the same two words twice. The words still appear — they head the
            # contents page. Recorded as an omission exception in GLOSSARY.md.
            if record["text"] in SUPPRESSED_CHAPTERS:
                current = None
                continue
            current = {"title": record["text"], "blocks": []}
            chapters.append(current)
        if current is None:
            continue
        current["blocks"].append(record)

    os.makedirs(OUT_DIR, exist_ok=True)
    for stale in os.listdir(OUT_DIR):
        if stale.endswith(".typ"):
            os.remove(os.path.join(OUT_DIR, stale))

    written: list[str] = []
    log: list[str] = []
    for number, chapter in enumerate(chapters, start=1):
        name = f"ch{number:02d}.typ"
        body: list[str] = []
        body.append(f"// GENERATED by tools/assemble.py — chapter {number}")
        body.append(f"// Source text verbatim, except any banner listed in")
        body.append(f"// book/cased-exceptions.txt. See GLOSSARY.md.")
        body.append("")
        # Each chapter is its own file and needs its own import: Typst scopes
        # `include` to the including file, so the styles imported by main.typ
        # are not visible here.
        body.append('#import "/book/styles.typ": *')
        body.append("")
        for block in chapter["blocks"]:
            text = block["text"]
            if block["kind"] == "heading":
                level = min(block["level"], 3)
                body.append(f"#heading(level: {level})[{escape(text)}]")
            elif block["kind"] == "empty":
                continue
            else:
                if text in exceptions:
                    text = title_case(text)
                    log.append(f"    title-cased exception applied: {text!r}")
                role = block.get("role", "source")
                if role == "verse":
                    body.append(f"#verse[{escape(text)}]")
                elif role == "question":
                    body.append(f"#question-line[{escape(text)}]")
                elif role == "genealogie":
                    body.append(f"#genealogie[{escape(text)}]")
                else:
                    body.append(f"#body-text[{escape(text)}]")

        path = os.path.join(OUT_DIR, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(body) + "\n")
        written.append(name)
        log.append(f"  {name}  {chapter['title']}")

    return written, log


def render_frontmatter() -> str:
    """The six pages before the book begins, then the table of contents.

    All of this is page furniture — new text, generated by the build. None of it
    is source text, and none of it comes from the manuscript.

    The page sequence is the author's, and it is the French convention: content
    on the right, blanks on the left, so that everything faces the same way.

        1  faux titre        right
        2  blank             left
        3  title page        right
        4  mentions légales   left
        5  blank             right
        6  blank             left
        7  table des matières  right — folios begin here

    The legal notices are PLACEHOLDERS. An ISBN, a printer and a dépôt légal
    are facts, and this tool does not invent facts.
    """
    return '''// GENERATED by tools/assemble.py — do not edit by hand.
//
// Front matter. Page furniture throughout: new text, generated by the build,
// none of it source text.

// Without this the contents heading sets flush left: the level-1 heading style
// lives in styles.typ, and `#include` does not inherit it.
#import "/book/styles.typ": *

#let faux-titre = [Letessier]
#let full-title = [Letessier, de 1938 à nos jours]

// 1 — faux titre, on the right.
#align(center + horizon)[
  #v(60mm)
  #text(size: 16pt)[#faux-titre]
]

// 2 — blank, on the left.
#pagebreak(to: "even")

// 3 — the title page, on the right.
#pagebreak(to: "odd")
#align(center + horizon)[
  #v(52mm)
  #text(size: 18pt)[#full-title]
  #v(14mm)
  #text(size: 10.5pt)[Textes réunis de la famille Letessier]
  #v(40mm)
  #text(size: 10.5pt)[Photographies de la famille]
]

// 4 — legal notices, on the left.
#pagebreak(to: "even")
#set text(size: 7.5pt)
#set par(justify: false, first-line-indent: 0pt, leading: 10pt)
#v(12mm)
[*Mentions légales*]

#v(3mm)
#[À compléter — éditeur]#linebreak()
#[À compléter — imprimeur]#linebreak()
#[À compléter — ISBN]#linebreak()
#[À compléter — dépôt légal]#linebreak()
#[À compléter — date d'édition]#linebreak()

#v(3mm)
Tous les textes et photographies réunis dans cet ouvrage proviennent de la
famille et sont reproduits avec son accord. Tout reprint, même partiel, est
soumis à son autorisation préalable.

#set text(size: 10.5pt)

// 5 and 6 — blank.
// 7 — the table of contents, on the right, where the folios begin.
#pagebreak(to: "odd")
#pagebreak(to: "odd")
// outlined: false — a table of contents listing itself is odd.
#heading(level: 1, outlined: false)[Table des matieres]

// The contents themselves are generated from the recovered headings. The
// document's own table of contents was discarded: its titles were used to
// recover the headings, and its page numbers were wrong by about seven pages.
#outline(title: none, depth: 2, indent: 4mm)
'''


def main() -> int:
    if not os.path.exists(SOURCE):
        raise SystemExit("no extracted source text — run ./build.sh first")

    with open(SOURCE, encoding="utf-8") as fh:
        records = [json.loads(line) for line in fh if line.strip()]

    exceptions = load_exceptions()
    regions = load_regions()
    marked = classify(records, regions)
    written, log = emit_chapters(marked, exceptions)

    with open(os.path.join(ROOT, "book", "frontmatter.typ"), "w", encoding="utf-8") as fh:
        fh.write(render_frontmatter())

    with open(os.path.join(ROOT, "book", "main.typ"), "w", encoding="utf-8") as fh:
        fh.write(render_main(len(written)))

    print(f"Assembled {len(written)} chapters -> build/assembled/")
    for line in log:
        print(line)
    return 0


def render_main(chapter_count: int) -> str:
    # The footer is interpolated as a whole rather than written inline: Typst
    # code is full of braces, and an f-string would try to interpolate every one
    # of them.
    footer = (
        "\n    numbering: \"1\",\n"
        "    // The folio sits in the OUTSIDE bottom corner: right on a\n"
        "    // right-hand page, left on a left-hand page, which is what\n"
        "    // `binding: left` makes the outer edge. Nothing is numbered\n"
        "    // before the table of contents.\n"
        "    footer: context {\n"
        "        set text(size: 9pt)\n"
        "        let folio = counter(page).get().first()\n"
        "        if folio >= 7 {\n"
        "            if calc.odd(folio) [ #align(right)[#counter(page).display()]]\n"
        "            else [ #align(left)[#counter(page).display()]]\n"
        "        }\n"
        "    },\n"
    )

    return f"""// GENERATED by tools/assemble.py — do not edit by hand.
//
// The book. Geometry and typography are decided; see the type-scale ticket and
// the resolved broché-requirements ticket. Chapters are assembled from the
// verified source text by tools/assemble.py.
//
// Read GLOSSARY.md first: a page carries either source text or photographs,
// never both.

#set page(
    "a5",
    binding: left,
    margin: (inside: 35mm, outside: 13mm, top: 15mm, bottom: 17mm),
    bleed: (top: 3mm, bottom: 3mm, inside: 0pt, outside: 3mm),{footer})

// Global, never per-element: Typst's hyphenation engine reads the
// document-level language only.
#set text(font: "TeX Gyre Pagella", size: 10.5pt, lang: "fr", hyphenate: true)

// Ragged right. Justification was opening rivers of white AND forcing the
// hyphenation that split the family names.
#set par(
    justify: false,
    leading: 13pt,
    first-line-indent: 4mm,
)

#import "styles.typ": *
#include "frontmatter.typ"

// The heading rules live HERE, in the document root, not in styles.typ: a
// `#show` rule set inside an imported file applies only within that file, so
// styling the built-in heading from the template left every heading in the
// book setting flush left.

#show heading.where(level: 1): it => block(
  width: 100%, above: 0pt, below: 2.2em,
  align(center, text(size: 18pt, it.body)),
)

#show heading.where(level: 2): it => block(
  width: 100%, above: 1.6em, below: 0.8em,
  text(size: 12pt, weight: "bold", it.body),
)

#show heading.where(level: 3): it => block(
  width: 100%, above: 1.2em, below: 0.6em,
  text(size: 10.5pt, weight: "bold", it.body),
)

// Front matter first: the faux titre, the title page, the legal notices, the
// table of contents. Then the chapters.

// Chapters open on a LEFT page, with a full-page photograph facing them on
// the right. The photograph is a placeholder until the author names it in
// pictures/pictures.md.
{chapter_pairs(chapter_count)}
"""


def chapter_pairs(count: int) -> str:
    out = []
    for number in range(1, count + 1):
        out.append(
            f"#chapter-opening(\n"
            f'  body: [#include "../build/assembled/ch{number:02d}.typ"],\n'
            f'  photo: "{PLACEHOLDER}",\n'
            f")\n"
        )
    return "\n".join(out)


if __name__ == "__main__":
    raise SystemExit(main())