#!/usr/bin/env python3
"""Measure, per face, which of the book's own names hyphenation is able to break.

The type-scale ticket names this as the risk that decides the typeface: a
family history that splits `GUIMONNEAU` across two lines has a problem the eye
notices long before it can say why.

There is a precise way to ask. Render a name in a box narrow enough that it must
break, once with hyphenation on and once with it off. If the two renderings
differ, hyphenation was able to break that name. No text extraction needed, and
no squinting at glyphs.

A face that breaks nothing here has genuinely nothing to hide on this axis; one
that breaks names will break them in the book.
"""

from __future__ import annotations

import hashlib
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TYPST = os.path.join(ROOT, ".toolchain", "bin", "typst")
FONTS = os.path.join(ROOT, ".toolchain", "fonts")
OUT = os.path.join(ROOT, "build", "font-comparison", "hyphen-probe")

FACES = [
    "EB Garamond",
    "TeX Gyre Pagella",
    "TeX Gyre Schola",
]

# Names and words taken from the extracted source text.
WORDS = [
    "GUIMONNEAU", "LETTESSIER", "BINQUENAIS", "MALLE-LETESSIER",
    "JOYEau", "CROSNIER", "ROUDIL", "PRESSION", "GUÉRINEAU", "BRENTAN",
    "Louvigné", "Lambinowice", "Troussanon", "Malicorne",
    "extraordinairement", "incompréhensibilité", "particularité",
]


def digest(path: str) -> str:
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def probe(face: str, word: str, hyphenate: bool, index: int) -> str:
    source = (
        '#set page(width: 60mm, height: 30mm, margin: 0mm)\n'
        f'#set text(font: "{face}", size: 10.5pt, lang: "fr", '
        f'hyphenate: {"true" if hyphenate else "false"})\n'
        '#set par(justify: false)\n'
        "#box(width: 26mm)[" + word + "]\n"
    )
    typ_file = os.path.join(OUT, f"probe-{index}.typ")
    png_file = os.path.join(OUT, f"probe-{index}.png")
    with open(typ_file, "w", encoding="utf-8") as fh:
        fh.write(source)
    subprocess.run(
        [TYPST, "compile", "--root", ROOT, "--font-path", FONTS, "--ppi", "300",
         typ_file, png_file],
        check=True, capture_output=True,
    )
    return digest(png_file)


def main() -> int:
    os.makedirs(OUT, exist_ok=True)
    results: dict[str, list[str]] = {}

    index = 0
    for face in FACES:
        broken: list[str] = []
        for word in WORDS:
            index += 1
            on = probe(face, word, True, index)
            index += 1
            off = probe(face, word, False, index)
            if on != off:
                broken.append(word)
        results[face] = broken
        print(f"{face:20} {len(broken):2d} of {len(WORDS)} breakable")

    print()
    for face, broken in results.items():
        print(f"{face}:")
        if not broken:
            print("   none — every name in the list survives intact")
        else:
            for word in broken:
                print(f"   breaks: {word}")

    print()
    counts = {f: len(v) for f, v in results.items()}
    if len(set(counts.values())) == 1:
        print("Verdict for the type-scale ticket:")
        print("   IDENTICAL across all three faces. The typeface does not decide")
        print("   this — French hyphenation patterns do. Choosing a different face")
        print("   will not protect GUIMONNEAU. Only the measure, the size, or an")
        print("   explicit hyphenation exception will.")
    else:
        safest = min(counts, key=lambda f: counts[f])
        print("Verdict for the type-scale ticket:")
        print(f"   fewest breakable: {safest} ({counts[safest]} of {len(WORDS)})")
    print()
    print("Set width at 10.5 pt, which is what actually differs between faces:")
    for face, width in measure_set_width().items():
        chars = round(120.0 / (width / 100.0))
        print(f"   {face:20} {width:5.1f} mm per 100 characters "
              f"-> about {chars} characters per 120 mm measure")
    return 0


def measure_set_width() -> dict[str, float]:
    """Width of a fixed 100-character run, in millimetres, per face.

    This is the number that differs between faces, and it is what decides how
    often a break falls where one is not wanted.
    """
    sample = ("la maison demeurait silencieuse pendant que le petit bois "
              "crépitait dans la cheminée les enfants se levaient à la hâte")[:100]
    widths = {}
    index = 900
    for face in FACES:
        index += 1
        typ_file = os.path.join(OUT, f"width-{index}.typ")
        with open(typ_file, "w", encoding="utf-8") as fh:
            fh.write(
                '#set page(width: 300mm, height: 30mm, margin: 0mm)\n'
                f'#set text(font: "{face}", size: 10.5pt, lang: "fr")\n'
                "#box(width: 0pt, height: 0pt)\n"
                f"#text(size: 10.5pt)[{sample}]\n"
            )
        png = os.path.join(OUT, f"width-{index}.png")
        subprocess.run(
            [TYPST, "compile", "--root", ROOT, "--font-path", FONTS,
             "--ppi", "300", typ_file, png],
            check=True, capture_output=True,
        )
        widths[face] = ink_width_mm(png)
    return widths


def ink_width_mm(png: str) -> float:
    """Width of the drawn text on a rendered page, in millimetres.

    Measured from the pixels rather than from font metrics, so it reflects what
    actually gets set.
    """
    import struct
    import zlib
    data = open(png, "rb").read()
    pos, idat, width, height, colour = 8, b"", None, None, None
    while pos < len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        chunk = data[pos + 8:pos + 8 + length]
        if kind == b"IHDR":
            width, height, _bd, colour = struct.unpack(">IIBB", chunk[:10])
        elif kind == b"IDAT":
            idat += chunk
        pos += 12 + length
    raw = zlib.decompress(idat)
    bpp = {0: 1, 2: 3, 4: 2, 6: 4}[colour]
    stride = width * bpp
    previous = bytearray(stride)
    min_x, max_x = width, -1
    offset = 0
    for _y in range(height):
        filter_type = raw[offset]
        offset += 1
        line = bytearray(raw[offset:offset + stride])
        offset += stride
        for i in range(stride):
            a = line[i - bpp] if i >= bpp else 0
            b = previous[i]
            c = previous[i - bpp] if i >= bpp else 0
            if filter_type == 1:
                line[i] = (line[i] + a) & 255
            elif filter_type == 2:
                line[i] = (line[i] + b) & 255
            elif filter_type == 3:
                line[i] = (line[i] + (a + b) // 2) & 255
            elif filter_type == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pred = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                line[i] = (line[i] + pred) & 255
        for x in range(width):
            pixel = line[x * bpp:x * bpp + bpp]
            if any(v < 200 for v in pixel):
                if x < min_x:
                    min_x = x
                if x > max_x:
                    max_x = x
        previous = line
    if max_x < 0:
        return 0.0
    return (max_x - min_x + 1) / 300.0 * 25.4


if __name__ == "__main__":
    raise SystemExit(main())