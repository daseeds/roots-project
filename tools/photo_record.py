#!/usr/bin/env python3
"""Create the photograph record skeleton from the filenames.

The consolidation ticket settles the naming: `YYYY_Name.jpg`. That means the date
and the people are ALREADY IN THE FILENAME — so this does the tedious part and
leaves the judgement to the author.

What it cannot do is decide anything. A date in a filename is a claim someone
made; whether it is the date of the photograph, the date of the print, or a
guess is not derivable from a filename. Nor can it tell a bride from a
spectator, or a church from a field. Those columns are left blank for you.
"""

from __future__ import annotations

import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PICTURES = os.path.join(ROOT, "pictures")
RECORD = os.path.join(PICTURES, "pictures.md")

IMAGE = re.compile(r"\.(jpe?g|png|tiff?|webp)$", re.IGNORECASE)

HEADER = """# Photographs

**The record every caption in this book is generated from.** Nothing here is
source text and nothing here is invented: the build reads this table and writes
the captions, so a corrected date propagates to every place it appears at once,
and no date is ever typed twice. See `GLOSSARY.md`.

The filenames already carry a date and a name — that is the naming the
consolidation settled — so those columns are filled in below. They are a starting
point, not a truth: a date in a filename is a claim somebody made, and whether
it is the date of the photograph, the date of the print, or a guess cannot be
read off a file.

**What is genuinely yours to fill in:**

- **place** — where it was taken.
- **note** — one line on what it shows or why it matters.
- **names** — who is actually in it. The filename gives you the names it could
  have had; only you know which of them is the person you mean, and whether
  someone in the frame is missing from the filename.
- **date** — correct it wherever the filename is wrong or approximate.

An empty cell is fine and is not an error. A photograph with no date does not
enter the book, so that column is the one that matters most.

| file | date | names | place | note |
|---|---|---|---|---|
"""


def parse(name: str) -> tuple[str, str]:
    """Split `1937_Mariage-Christiane-et-Marcel.jpg` into date and names."""
    stem = os.path.splitext(name)[0]
    date, _, rest = stem.partition("_")
    if not rest:
        return "", stem.replace("-", " ")
    if re.fullmatch(r"\d{4}", date):
        return date, rest.replace("-", " ")
    return "", stem.replace("-", " ")


def main() -> int:
    if not os.path.isdir(PICTURES):
        raise SystemExit("pictures/ not found")

    images = sorted(
        f for f in os.listdir(PICTURES)
        if IMAGE.search(f) and not f.startswith("_")
    )
    if not images:
        raise SystemExit("no photographs found")

    rows = []
    for name in images:
        date, names = parse(name)
        rows.append(f"| `{name}` | {date} | {names} |  |  |")

    with open(RECORD, "w", encoding="utf-8") as fh:
        fh.write(HEADER)
        fh.write("\n".join(rows))
        fh.write("\n")

    undated = sum(1 for r in rows if not r.split("|")[2].strip())
    print(f"Photograph record created: {RECORD}")
    print(f"  photographs : {len(images)}")
    print(f"  undated     : {undated} — these cannot enter the book until dated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())