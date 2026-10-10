#!/usr/bin/env python3
"""Build the font-candidate comparison sheets.

Three faces, three sizes, three measures, set in the book's own French text.

The point of this is NOT to decide anything. Specimens lie: a face reads
well in a sample and falls apart across a spread, and the words that break a
book face are the ones this book is full of — `GUIMONNEAU`, `LETTESSIER`,
`BINQUENAIS`, dates, and the accented capitals. So every sheet here is real
source text, drawn from the extracted intermediate, at the measure and the
resolution the book will actually use.

Read `GLOSSARY.md` first. The passages below are source text and are used
verbatim; the only thing added around them is furniture, which is the one
kind of text the build is allowed to invent.
"""

from __future__ import annotations

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, "build", "source", "document.jsonl")
OUT = os.path.join(ROOT, "build", "font-comparison")

# Text block geometry, from the resolved broché ticket.
TRIM_W, TRIM_H = 148.0, 210.0
BLEED = 3.0
MEDIA_W = TRIM_W + BLEED          # no bleed at the spine
MEDIA_H = TRIM_H + 2 * BLEED
INSIDE, OUTSIDE = 15.0, 13.0
TOP, BOTTOM = 15.0, 17.0

FACES = [
    ("EB Garamond", "EBGaramond-Roman.ttf", "EBGaramond-Italic.ttf"),
    ("TeX Gyre Pagella", "TeXGyrePagella-Regular.otf", "TeXGyrePagella-Italic.otf"),
    ("TeX Gyre Schola", "TeXGyreSchola-Regular.otf", "TeXGyreSchola-Italic.otf"),
]

# The book at three settings around the provisional one, rather than a wide
# sweep: the question is which scale to *fine-tune*, not where to start.
SETTINGS = [
    (10.0, 12.0, "10.0 / 12.0"),
    (10.5, 13.0, "10.5 / 13.0"),
    (11.0, 14.0, "11.0 / 14.0"),
]


def load_paragraphs() -> list[dict]:
    if not os.path.exists(SOURCE):
        raise SystemExit(
            "no extracted source text — run ./build.sh first"
        )
    with open(SOURCE, encoding="utf-8") as fh:
        return [
            json.loads(line)
            for line in fh
            if line.strip() and json.loads(line)["kind"] == "source"
        ]


def escape(text: str) -> str:
    """Make source text safe for Typst markup, without changing it.

    Typst treats * as emphasis and # as code, and this book has neither. A
    backslash before them is markup, not source text, so the characters that
    reach the page are unchanged.
    """
    return text.replace("\\", "\\\\").replace("#", "\\#").replace("*", "\\*")


def pick(paragraphs: list[dict], minimum: int, maximum: int, skip: set[str]) -> dict | None:
    for record in paragraphs:
        text = record["text"].strip()
        if not (minimum <= len(text) <= maximum):
            continue
        if text in skip:
            continue
        if len(text.split()) < 40:
            continue
        return record
    return None


def main() -> int:
    paragraphs = load_paragraphs()
    used: set[str] = set()

    narrative = pick(paragraphs, 380, 620, used)
    if narrative:
        used.add(narrative["text"].strip())
    registry = pick(paragraphs, 250, 460, used)
    if registry:
        used.add(registry["text"].strip())

    if not narrative or not registry:
        raise SystemExit("could not find enough source text to compare")

    sheets = []

    # One sheet per face at the provisional scale, full measure: the headline
    # comparison, at the size and width the book would use today.
    for number, (family, _regular, _italic) in enumerate(FACES, start=1):
        sheets.append({
            "file": f"{number:02d}-{family.lower().replace(' ', '-')}-baseline.typ",
            "title": family,
            "subtitle": "10.5 / 13.0 pt — full measure (120 mm)",
            "family": family,
            "size": 10.5,
            "leading": 13.0,
            "width": None,
        })

    # One sheet holding all three faces at the three scales, same passages.
    # This is the one to flip through.
    for number, (size, leading, label) in enumerate(SETTINGS, start=1):
        sheets.append({
            "file": f"1{number}-scale-comparison.typ",
            "title": "Scale comparison",
            "subtitle": f"{label} pt — all three faces, full measure",
            "family": None,
            "size": size,
            "leading": leading,
            "width": None,
        })

    # One sheet holding all three faces at a narrower measure, because
    # justification and hyphenation depend on the measure as much as the size.
    for family_index, (family, _r, _i) in enumerate(FACES, start=1):
        sheets.append({
            "file": f"2{family_index}-narrow-measure.typ",
            "title": f"{family} — narrow measure",
            "subtitle": "10.5 / 13.0 pt — 100 mm measure",
            "family": family,
            "size": 10.5,
            "leading": 13.0,
            "width": 100.0,
        })

    os.makedirs(OUT, exist_ok=True)
    for stale in os.listdir(OUT):
        if stale.endswith(".typ") or stale.endswith(".pdf"):
            os.remove(os.path.join(OUT, stale))

    for sheet in sheets:
        path = os.path.join(OUT, sheet["file"])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(render_sheet(sheet, narrative, registry))

    print(f"Font comparison: {len(sheets)} sheets -> build/font-comparison/")
    for sheet in sheets:
        print(f"  {sheet['file']:38} {sheet['title']} — {sheet['subtitle']}")
    return 0


def render_sheet(sheet: dict, narrative: dict, registry: dict) -> str:
    if sheet["width"]:
        # Narrower measure, still justified against the same outer edge: 120 mm
        # of text block becomes 100 mm, the extra 20 mm going to the inside.
        margin = f"left: {INSIDE + 20}mm, right: {OUTSIDE}mm, top: {TOP}mm, bottom: {BOTTOM}mm"
    else:
        margin = (
            f"left: {INSIDE}mm, right: {OUTSIDE}mm, "
            f"top: {TOP}mm, bottom: {BOTTOM}mm"
        )

    out = []
    out.append("// GENERATED by tools/font_comparison.py — do not edit by hand.")
    out.append("// Furniture (this header) is generated; the two passages below are")
    out.append("// source text, verbatim, from build/source/document.jsonl.")
    out.append(
        f'#set page(width: {MEDIA_W}mm, height: {MEDIA_H}mm, margin: ({margin}), '
        f'bleed: (top: {BLEED}mm, bottom: {BLEED}mm, left: 0pt, right: {BLEED}mm))'
    )
    # Global, never per-element: the hyphenation engine only reads the
    # document-level language. See the toolchain ticket.
    out.append('#set text(font: "EB Garamond", size: 10.5pt, lang: "fr", hyphenate: true)')
    out.append("#set par(justify: true)")
    out.append("")
    out.append("#align(right)[")
    out.append(f'  #text(size: 8pt)[{escape(sheet["title"])}]\\')
    out.append(f'  #text(size: 8pt)[{escape(sheet["subtitle"])}]')
    out.append("]")
    out.append("#v(4mm)")
    out.append("")

    narrative_text = escape(narrative["text"].strip())
    registry_text = escape(registry["text"].strip())

    if sheet["family"] is None:
        # Scale sheet: each face runs the same passage, separated by a rule.
        for index, (family, _r, _i) in enumerate(FACES):
            if index:
                out.append("#v(3mm)")
                out.append("#line(length: 100%, stroke: 0.3pt + gray)")
                out.append("#v(3mm)")
            out.append(
                f'#text(font: "{family}", size: {sheet["size"]}pt)['
                f'#text(size: 7.5pt, fill: gray)[{family}]\\'
            )
            out.append(f"#set par(leading: {sheet['leading']}pt)")
            out.append(f"  {narrative_text}]")
    else:
        out.append(f'#set par(leading: {sheet["leading"]}pt)')
        out.append(f'#text(font: "{sheet["family"]}", size: {sheet["size"]}pt)[')
        out.append(f"  {narrative_text}]")
        out.append("#v(4mm)")
        out.append(
            f'#text(font: "{sheet["family"]}", size: {sheet["size"] * 0.85:.1f}pt)['
        )
        out.append(f"  {registry_text}]")

    out.append("")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    raise SystemExit(main())