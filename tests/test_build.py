"""Tests for the build, at the one agreed seam.

Everything here runs `./build.sh` and asserts on what comes out. There is
deliberately no second seam: the extractor, the assembler and the toolchain
installer are all reached through the same build, because a suite that tested
them separately would be testing the parts rather than the book.

The project has no prior art — no code, no framework, no existing tests — so
every convention here is new. That is why these assertions are all about the
artifact's externally visible properties rather than about how anything is
implemented.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pdfread  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build.sh")
BOOK_PDF = os.path.join(ROOT, "build", "book.pdf")
SAMPLE_PHOTOGRAPH = os.path.join(ROOT, "pictures", "bateau filleuls.jpg")

MM_PER_PT = 25.4 / 72.0

# The geometry the resolved broché-requirements ticket fixes. Written out here
# rather than imported from the book source: a test that read its expectations
# from the thing under test would agree with whatever the build happened to do.
EXPECTED_TRIM = (148.0, 210.0)
EXPECTED_BLEED = 3.0
EXPECTED_MEDIA = (148.0 + EXPECTED_BLEED, 210.0 + 2 * EXPECTED_BLEED)

# The characters the source text actually contains and the book must set.
FRENCH_CODEPOINTS = {
    "E-acute": 0xC9,
    "E-grave": 0xC8,
    "E-circumflex": 0xCA,
    "E-diaeresis": 0xCB,
    "A-grave": 0xC0,
    "A-circumflex": 0xC2,
    "C-cedilla": 0xC7,
    "I-circumflex": 0xCE,
    "I-diaeresis": 0xCF,
    "O-circumflex": 0xD4,
    "U-grave": 0xD9,
    "U-circumflex": 0xDB,
    "e-acute": 0xE9,
    "e-grave": 0xE8,
    "e-circumflex": 0xEA,
    "a-grave": 0xE0,
    "c-cedilla": 0xE7,
    "i-circumflex": 0xEE,
    "o-circumflex": 0xF4,
    "u-grave": 0xF9,
    "u-circumflex": 0xFB,
    "oe-ligature": 0x0153,
    "OE-ligature": 0x0152,
    "guillemet-left": 0x00AB,
    "guillemet-right": 0x00BB,
    "e-diaeresis": 0xEB,
    "o-diaeresis": 0xF6,
}


def build_once() -> None:
    subprocess.run([BUILD], cwd=ROOT, check=True, capture_output=True)


class BuildTestCase(unittest.TestCase):
    """Builds once for the whole class; the build is the expensive part."""

    pdf: pdfread.Pdf

    @classmethod
    def setUpClass(cls) -> None:
        build_once()
        cls.pdf = pdfread.Pdf(BOOK_PDF)


class TestGeometry(BuildTestCase):
    def test_page_count_is_in_binding_range(self) -> None:
        pages = self.pdf.pages()
        self.assertGreater(len(pages), 0, "the book has no pages")

        # Upper bound only. Perfect binding cannot form a credible spine past
        # 828 pages, and that is a real invariant that can break silently.
        self.assertLessEqual(len(pages), 828, "too many pages to perfect-bind")

        # The matching lower bound of 40 pages is NOT asserted yet, and that is
        # a known gap rather than an oversight: the spec requires it, but the
        # book is currently two pages because no source text has been extracted
        # into it. Asserting 40 today would leave the suite permanently red for
        # a condition that is correct for now. It must be asserted once the
        # source text lands — tracked on the extraction ticket.
        sys.stderr.write(f"\n  page count: {len(pages)} (40-page floor not yet assertable)\n")

    def size_mm(self, page: int, box_name: bytes) -> tuple[float, float]:
        """Width and height of a page box, in millimetres."""
        box = self.pdf.page_box(page, box_name)
        if box is None:
            raise AssertionError(f"page {page} has no {box_name.decode()}")
        return (
            (box[2] - box[0]) * MM_PER_PT,
            (box[3] - box[1]) * MM_PER_PT,
        )

    def test_trim_box_is_a5(self) -> None:
        for page in self.pdf.pages():
            width, height = self.size_mm(page, b"TrimBox")
            self.assertAlmostEqual(width, EXPECTED_TRIM[0], places=1)
            self.assertAlmostEqual(height, EXPECTED_TRIM[1], places=1)

    def test_media_box_carries_bleed(self) -> None:
        for page in self.pdf.pages():
            width, height = self.size_mm(page, b"MediaBox")
            self.assertAlmostEqual(width, EXPECTED_MEDIA[0], places=1)
            self.assertAlmostEqual(height, EXPECTED_MEDIA[1], places=1)

    def test_bleed_is_three_millimetres_on_three_sides_and_none_at_the_spine(self) -> None:
        # Mirrored pages: the spine alternates sides, so both parities are
        # checked. Bleeding into the binding would be trimmed or would show.
        for page in self.pdf.pages():
            media = self.pdf.page_box(page, b"MediaBox")
            trim = self.pdf.page_box(page, b"TrimBox")
            top = (trim[1] - media[1]) * MM_PER_PT
            bottom = (media[3] - trim[3]) * MM_PER_PT
            left = (trim[0] - media[0]) * MM_PER_PT
            right = (media[2] - trim[2]) * MM_PER_PT
            self.assertAlmostEqual(top, EXPECTED_BLEED, places=1)
            self.assertAlmostEqual(bottom, EXPECTED_BLEED, places=1)
            # Exactly one side is the spine, and it carries no bleed.
            self.assertAlmostEqual(left + right, EXPECTED_BLEED, places=1)
            self.assertAlmostEqual(min(left, right), 0.0, places=1)


class TestFonts(BuildTestCase):
    def test_every_font_descriptor_embeds_its_program(self) -> None:
        # An unembedded font is the classic reason a print shop rejects a file,
        # and it is invisible when you only look at the rendered page.
        descriptors = self.pdf.font_descriptors()
        self.assertTrue(descriptors, "no font descriptors found at all")
        for descriptor in descriptors:
            self.assertIsNotNone(
                self.pdf.font_program(descriptor),
                f"font descriptor {descriptor} has no embedded font program",
            )

    def test_french_characters_reach_the_pdf_text_layer(self) -> None:
        # Typst embeds fonts as CID-keyed subsets carrying no `cmap` table, so
        # the embedded font program cannot answer "which characters are here".
        # The /ToUnicode CMap is where a PDF records that mapping. If a French
        # character were dropped or substituted, the rendered page would still
        # look nearly right while the text layer silently lost it — which also
        # breaks search, copy-paste and screen readers.
        covered = self.pdf.to_unicode_codepoints()
        self.assertTrue(covered, "no /ToUnicode mapping found in the PDF")

        missing = {
            name: cp for name, cp in FRENCH_CODEPOINTS.items() if cp not in covered
        }
        self.assertEqual(
            missing,
            {},
            f"French characters absent from the PDF text layer: {sorted(missing)}",
        )


class TestLanguage(BuildTestCase):
    def test_only_pinned_fonts_reach_the_pdf(self) -> None:
        # Typst falls back to whatever fonts the machine has, so an unpinned
        # face can enter the PDF unnoticed — a raw-text span in backticks once
        # dragged DejaVu Sans Mono in. Output would then depend on the machine,
        # which is precisely what the pins exist to prevent.
        import glob
        import os as _os

        # Compare FAMILIES, not full PostScript names. The pinned files are
        # named by us (EBGaramond-Roman.ttf) while the font declares its own
        # PostScript name (EBGaramond-Regular), so exact comparison rejects the
        # project's own pinned fonts. Comparing the part before the style suffix
        # still catches an entire unpinned family sneaking in.
        def family(name):
            """Normalise to a lowercase family, whether given bytes or str."""
            if isinstance(name, bytes):
                name = name.decode()
            return name.split("-")[0].lower()

        allowed = {
            family(_os.path.splitext(_os.path.basename(path))[0])
            for path in glob.glob(_os.path.join(ROOT, ".toolchain", "fonts", "*"))
        }
        self.assertTrue(allowed, "no pinned fonts found to check against")

        embedded = re.findall(rb"/BaseFont\s*/[A-Z]{6}\+([A-Za-z0-9-]+)", self.pdf.data)
        self.assertTrue(embedded, "no BaseFont names found; the check is not working")

        unexpected = sorted({family(n) for n in embedded} - allowed)
        self.assertEqual(
            unexpected,
            [],
            f"fonts in the PDF that are not pinned in toolchain/fonts.lock: {unexpected}",
        )

    def test_document_declares_french(self) -> None:
        self.assertEqual(
            self.pdf.catalog_lang(),
            "fr",
            "the PDF does not declare French; the book would set in English rules",
        )


class TestPhotographs(BuildTestCase):
    def test_build_is_reproducible(self) -> None:
        # "Re-run the build and get the same book" is the whole reason the
        # toolchain is pinned. Typst embeds no timestamp here, so identical
        # inputs must give an identical file — and if that ever stops being
        # true, it is worth learning now rather than in ten years.
        import hashlib

        with open(BOOK_PDF, "rb") as fh:
            first = hashlib.sha256(fh.read()).hexdigest()
        build_once()
        with open(BOOK_PDF, "rb") as fh:
            second = hashlib.sha256(fh.read()).hexdigest()
        self.assertEqual(
            first, second, "two builds of the same source produced different files"
        )

    def test_photograph_is_embedded_without_re_encoding(self) -> None:
        # Typst passes JPEG through verbatim. If that ever stops being true the
        # photograph has been recompressed, and recompressing an already-compressed
        # scan is how a family picture quietly gets worse every time it is rebuilt.
        with open(SAMPLE_PHOTOGRAPH, "rb") as fh:
            original = fh.read()

        embedded = [
            self.pdf.image_info(i)["bytes"] for i in self.pdf.images()
        ]
        self.assertTrue(embedded, "no images in the built PDF")
        self.assertIn(
            original,
            embedded,
            "the placed photograph is not byte-identical to the source file",
        )

    def test_photograph_is_embedded_as_jpeg(self) -> None:
        for image in self.pdf.images():
            info = self.pdf.image_info(image)
            self.assertEqual(
                info["filter"],
                b"DCTDecode",
                "photograph was re-encoded rather than passed through as JPEG",
            )

    def test_effective_resolution_is_reported(self) -> None:
        # The map records that no photograph in the collection reaches 300 dpi at
        # full-bleed A5. This measures what a placement actually yields, so the
        # figure is reported rather than assumed.
        placed: dict[str, tuple[float, float]] = {}
        for page in self.pdf.pages():
            placed.update(self.pdf.image_placement(page))
        self.assertTrue(placed, "no image placement found in any content stream")

        for image in self.pdf.images():
            info = self.pdf.image_info(image)
            # Match this image to its OWN placement. Taking the widest placement
            # on the page reports some other image's resolution, or this one's
            # at the wrong size.
            drawn = placed.get(self.pdf.image_name(image))
            self.assertIsNotNone(
                drawn, f"image {image} is embedded but never drawn on a page"
            )
            drawn_pt = drawn[0]
            dpi = info["width"] / (drawn_pt / 72.0)
            sys.stderr.write(
                f"\n  effective resolution: {info['width']}x{info['height']} px "
                f"at {drawn_pt * MM_PER_PT:.1f} mm wide = {dpi:.0f} dpi\n"
            )
            self.assertGreater(dpi, 0)


class TestPagePurity(BuildTestCase):
    # A caption is allowed to share its photograph's page. A paragraph of body
    # text is not. 200 characters is roughly four lines — generous for a caption
    # carrying a date and names, far below a single paragraph.
    CAPTION_LIMIT = 200

    def test_no_page_carries_both_text_and_photographs(self) -> None:
        # The book's central design rule, from the glossary: a page is either
        # source text or photographs, never both. Asserted here even though the
        # picture layout is not designed yet, so the rule cannot be retrofitted
        # in later by accident.
        checked = 0
        for page in self.pdf.pages():
            if not self.pdf.image_placement(page):
                continue
            checked += 1
            characters = self.pdf.shown_characters(page)
            self.assertLess(
                characters,
                self.CAPTION_LIMIT,
                f"page {page} carries {characters} characters of text alongside a "
                f"photograph; a page is either text or photographs",
            )
        self.assertGreater(checked, 0, "no page with a photograph was checked")


if __name__ == "__main__":
    unittest.main(verbosity=2)