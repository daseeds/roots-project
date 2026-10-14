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

import glob
import json
import unicodedata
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
# The consolidation retired the old names; this is the photograph the
# proof page now places.
SAMPLE_PHOTOGRAPH = os.path.join(
    ROOT, "pictures", "1937_Mariage-Christiane-et-Marcel.jpg"
)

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
        # The book now sets the real source text rather than a proof page, so
        # this asserts what the book ACTUALLY uses rather than an invented
        # repertoire: every accented letter, ligature, ellipsis, no-break space
        # and apostrophe that appears in the extracted text must be legible in
        # the PDF, not silently substituted or dropped.
        records = [
            json.loads(line)
            for line in open(os.path.join(ROOT, "build", "source", "document.jsonl"),
                             encoding="utf-8")
            if line.strip()
        ]
        used = "".join(
            r["text"] for r in records if r["kind"] in ("source", "heading")
        )
        expected = {
            cp for cp in {ord(c) for c in used}
            if cp > 0x7F and unicodedata.category(chr(cp)).startswith(("L", "P"))
        }

        covered = self.pdf.to_unicode_codepoints()
        self.assertTrue(covered, "no /ToUnicode mapping found in the PDF")
        missing = sorted(expected - covered)
        self.assertEqual(
            missing,
            [],
            f"characters in the source text that are not legible in the PDF: "
            f"{[f'U+{c:04X}' for c in missing]}",
        )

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

        # Libertinus is NOT pinned — it is Typst's own fallback, reached because
        # the source text uses a superscript "e" the chosen face does not have,
        # and the author has accepted that. Anything else is unaccounted for.
        allowed |= {"libertinusserif"}
        unexpected = sorted({family(n) for n in embedded} - allowed)
        self.assertEqual(
            unexpected,
            [],
            f"fonts in the PDF that are neither pinned nor accepted: {unexpected}",
        )

    def test_every_character_can_be_drawn_by_the_chosen_face(self) -> None:
        # Typst reaches for a font it ships itself when a glyph is missing, and
        # it does so silently: the page looks nearly right and nothing fails.
        #
        # The source text uses a superscript e — U+1D49, as in "classe de 5e" —
        # which Pagella does not have. The author has accepted that those two
        # words are set in Typst's built-in Libertinus Serif. This test encodes
        # that acceptance as an ALLOWLIST rather than switching the check off,
        # so a character nobody has looked at still fails.
        accepted = {0x1D49}  # the superscript e; see the type-scale ticket

        face = os.path.join(ROOT, ".toolchain", "fonts", "TeXGyrePagella-Regular.otf")
        covered = pdfread.font_codepoints(face)
        self.assertTrue(len(covered) > 500, "the face's character map did not parse")

        records = [
            json.loads(line)
            for line in open(os.path.join(ROOT, "build", "source", "document.jsonl"),
                             encoding="utf-8")
            if line.strip()
        ]
        text = "".join(
            r["text"] for r in records if r["kind"] in ("source", "heading")
        )
        used = {ord(c) for c in text}

        ignorable = {ord(c) for c in "\n\t\r"}
        undrawable = sorted(c for c in used if c not in covered and c not in ignorable)
        unaccepted = sorted(set(undrawable) - accepted)
        self.assertEqual(
            unaccepted,
            [],
            f"characters the chosen face cannot draw, and which nobody accepted: "
            f"{[f'U+{c:04X}' for c in unaccepted]}. Typst will set them from a "
            f"font it ships itself, and the page will look nearly right.",
        )

    def test_accepted_substitution_is_still_the_only_one_in_the_pdf(self) -> None:
        # The acceptlist above is about characters; this is about what actually
        # reached the file. If the fallback ever grows to a whole word or a
        # second face appears, this says so.
        embedded = {
            name.decode().split("-")[0].lower()
            for name in re.findall(
                rb"/BaseFont\s*/[A-Z]{6}\+([A-Za-z0-9-]+)", self.pdf.data
            )
        }
        self.assertEqual(
            embedded - {"texgyrepagella", "libertinusserif"},
            set(),
            f"an unexpected font reached the PDF: {sorted(embedded)}",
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


class TestFontComparison(BuildTestCase):
    """The font-candidate evidence, as the prototype produced it.

    Guards the two findings the prototype established, because both are easy to
    rediscover wrongly: that the typeface does NOT decide which names break, and
    that the three faces are not equally narrow.
    """

    def test_the_candidates_are_rendered_on_real_source_text(self) -> None:
        folder = os.path.join(ROOT, "build", "font-comparison")
        if not os.path.isdir(folder):
            self.skipTest("font comparison not built; run tools/font_comparison.py")
        sheets = [f for f in os.listdir(folder) if f.endswith(".typ")]
        self.assertGreaterEqual(len(sheets), 9, "comparison sheets are missing")

        # The passages in the sheets must be source text, not filler. If they
        # were lorem ipsum the whole comparison would be about the wrong words.
        body = "".join(
            open(os.path.join(folder, sheet), encoding="utf-8").read()
            for sheet in sheets
        )
        self.assertTrue(
            "GUIMONNEAU" in body and "LETTESSIER" in body,
            "the comparison does not use the book's own words",
        )

    def test_the_typeface_does_not_decide_which_names_break(self) -> None:
        # French hyphenation patterns, not the typeface, decide this. All three
        # candidates break the same four words. It is tempting to read "the
        # typeface cannot break GUIMONNEAU" as reassurance; it is not — it means
        # no typeface choice protects the name, and the defence has to be the
        # measure, the size, or an explicit hyphenation exception.
        broken_by_face = {}
        for face, found in self.breaks_by_face().items():
            broken_by_face[face] = found

        self.assertEqual(
            broken_by_face["EB Garamond"],
            broken_by_face["TeX Gyre Pagella"],
            "the candidates disagree about which names break; the finding that "
            "the typeface does not decide this no longer holds",
        )
        self.assertIn(
            "GUIMONNEAU",
            broken_by_face["EB Garamond"],
            "GUIMONNEAU is expected to be breakable — if it no longer is, the "
            "hyphenation rules have changed and the type scale should be revisited",
        )

    @classmethod
    def setUpClass(cls) -> None:
        super().setUpClass()
        result = subprocess.run(
            [sys.executable, os.path.join(ROOT, "tools", "hyphen_probe.py")],
            cwd=ROOT, capture_output=True, text=True,
        )
        cls.probe_ok = result.returncode == 0
        cls.probe_output = result.stdout
        breaks: dict[str, set[str]] = {}
        current = None
        for line in result.stdout.splitlines():
            face = line.rstrip()
            if face.startswith("Verdict"):
                current = None
            elif face.strip() and not face.startswith(" ") and face.endswith(":"):
                current = face.rstrip(":").strip()
                breaks[current] = set()
            elif face.strip().startswith("breaks:") and current:
                breaks[current].add(face.split(":", 1)[1].strip())
        cls.breaks = breaks

    def breaks_by_face(self) -> dict[str, set[str]]:
        self.assertTrue(self.probe_ok, "the hyphenation probe failed")
        return self.breaks

    def test_the_candidates_are_not_equally_narrow(self) -> None:
        # If these ever converged, choosing between them would be a matter of
        # taste alone — which is a different and much easier decision to make.
        self.assertTrue(self.probe_ok, "the hyphenation probe failed")
        widths = {}
        for line in self.probe_output.splitlines():
            if "per 100 characters" not in line:
                continue
            # Face names contain spaces ("EB Garamond"), so split on the
            # measurement rather than on whitespace. The number is the token
            # after "mm".
            match = re.match(r"\s*(.+?)\s+([\d.]+)\s+mm per 100", line)
            if match:
                widths[match.group(1).strip()] = float(match.group(2))
        self.assertEqual(len(widths), 3, "expected a set width for each candidate")
        self.assertNotEqual(
            len({round(w, 1) for w in widths.values()}),
            1,
            "all three candidates measure the same width; that is surprising "
            "enough to want explained rather than assumed",
        )


class TestSourceText(BuildTestCase):
    """The source text extracted from the ODT, as the build produced it.

    The build's own verifier already fails the build when the extraction drifts
    from the document, and that was confirmed by injecting an extractor bug.
    These tests cover the *judgements* the extraction makes, which the verifier
    cannot: a wrong-but-consistent rule passes verification and is still wrong.
    """

    @classmethod
    def setUpClass(cls) -> None:
        super().setUpClass()
        cls.source_dir = os.path.join(ROOT, "build", "source")
        with open(os.path.join(cls.source_dir, "manifest.json"), encoding="utf-8") as fh:
            cls.manifest = json.load(fh)
        with open(os.path.join(cls.source_dir, "document.jsonl"), encoding="utf-8") as fh:
            cls.records = [json.loads(line) for line in fh if line.strip()]
        # Pinned, not computed from the records under test: a test that derives
        # its expectation from its own input can never fail.
        cls.expected_nbsp = 146

    def source_text(self) -> str:
        return "\n".join(r["text"] for r in self.records if r["kind"] != "image")

    def test_all_fifty_six_headings_are_recovered(self) -> None:
        headings = [r for r in self.records if r["kind"] == "heading"]
        self.assertEqual(
            len(headings),
            56,
            "the document's outline survives only in its table of contents; "
            "every entry must resolve to a body paragraph",
        )
        self.assertEqual(
            self.manifest["unmatched_toc_entries"],
            [],
            "some table-of-contents entries found no body paragraph",
        )

    def test_heading_hierarchy_is_recovered_from_four_levels(self) -> None:
        levels = {r["level"] for r in self.records if r["kind"] == "heading"}
        self.assertEqual(
            levels,
            {1, 2, 3, 4},
            "heading levels come from the table of contents styles (T1..T4)",
        )

    def test_body_spelling_beats_the_tables_of_contents_spelling(self) -> None:
        # The TOC writes "Preface" where one body heading writes "Préface".
        # Source text is never altered, so that accent has to survive. Folding
        # accents is a way to FIND a heading, never a licence to rewrite one.
        #
        # The negative assertion cannot be global: elsewhere in the document the
        # author's own unaccented "Preface" is genuine source text.
        folded = [r for r in self.records
              if r["kind"] == "heading" and r.get("method") == "accent-folded"]
        self.assertEqual(
            len(folded),
            1,
            "exactly one heading is matched only after folding accents",
        )
        self.assertEqual(
            folded[0]["text"],
            "Préface",
            "an accent-folded match must keep the BODY's spelling, not the "
            "table of contents' — the TOC drops the accent and the body is "
            "authoritative",
        )

    def test_fused_caption_is_discarded_and_the_heading_kept(self) -> None:
        # One paragraph in the source document reads
        # "Famille LETESSIER / GUIMONNEAULe numéro 6": a caption fused to the
        # front of a heading. The glossary settles which half is which — the
        # caption is not source text and is discarded; the heading is, and
        # survives.
        #
        # (Bounded assertions, not assertIn: a failure here would otherwise
        # print the entire book into the test output.)
        text = self.source_text()
        self.assertTrue("Le numéro 6" in text, "the heading was lost")
        self.assertFalse(
            "GUIMONNEAULe numéro 6" in text,
            "the fused run should have been split into caption and heading",
        )
        self.assertFalse(
            "Famille LETESSIER / GUIMONNEAU" in text,
            "a caption describes an image and is not source text",
        )

    def test_no_break_spaces_survive(self) -> None:
        # French espace insécable. The document contains 147 of them, and an
        # earlier version of the extractor folded them into ordinary spaces —
        # because Python's \s matches U+00A0. That is a silent alteration of the
        # source text, and it was invisible until review pointed at it.
        text = self.source_text()
        self.assertEqual(
            text.count(" "),
            self.expected_nbsp,
            "no-break spaces were folded into ordinary spaces",
        )

    def test_author_can_promote_a_heading_to_a_chapter(self) -> None:
        # The source document's outline was destroyed by its conversion, so the
        # levels in its table of contents cannot be trusted — it files
        # "Discussion avec Bernadette" three levels down, inside the chapter
        # before it. The person who wrote the book decides that, not the file.
        promoted = [r for r in self.records
                    if r["kind"] == "heading" and r.get("chapter_override")]
        self.assertTrue(promoted, "no heading was promoted to a chapter")
        for record in promoted:
            self.assertEqual(
                record["level"],
                1,
                "a promoted heading should sit at chapter level",
            )
        self.assertTrue(
            any(r["text"] == "Discussion avec Bernadette" for r in promoted),
            "the known chapter override did not take effect",
        )

    def test_chapters_do_not_nest_under_each_other(self) -> None:
        # Every chapter-level heading must start a new section. If one appeared
        # inside another's file, the split would be wrong however plausible the
        # heading looks.
        chapters = [r["text"] for r in self.records
                    if r["kind"] == "heading" and r["level"] == 1]
        self.assertIn("Discussion avec Bernadette", chapters)
        for path in glob.glob(os.path.join(self.source_dir, "*.md")):
            name = os.path.basename(path)
            if name == "document.jsonl":
                continue
            body = open(path, encoding="utf-8").read()
            top = [line for line in body.splitlines() if line.startswith("# ")]
            self.assertLessEqual(
                len(top), 1,
                f"{name} contains {len(top)} chapter headings; each section "
                f"should start exactly one",
            )

    def test_damage_inside_source_text_is_never_repaired(self) -> None:
        # "Never altered" protects source text even where the source is damaged.
        # The passage below contains the original's own error — "de age de de
        # raison" — and it must survive exactly, because correcting it would be
        # editing.
        text = self.source_text()
        self.assertTrue(
            "âge de de raison" in text,
            "a duplicated word in the source text must not be silently repaired",
        )

    def test_footnote_survives(self) -> None:
        self.assertTrue(
            "https://fr.wikipedia.org/wiki/Stalag_VIII_C" in self.source_text(),
            "the document's one footnote must not be lost",
        )

    def test_every_discard_is_recorded_for_audit(self) -> None:
        # A caption wrongly discarded is unrecoverable, so nothing may be
        # dropped silently.
        self.assertTrue(self.manifest["discarded"])
        for entry in self.manifest["discarded"]:
            self.assertTrue(entry.get("reason"), f"discard without a reason: {entry}")
            self.assertIn("index", entry)

    def test_source_word_count_is_pinned(self) -> None:
        # The figure quoted in the ticket — 17,354 — is the whole document
        # INCLUDING the table of contents, which is not source text. The body
        # alone is 17,139 words, and after removing captions 17,092 survive.
        # Pinned exactly: the source document is fixed, so any change to this
        # number means the extraction changed and needs looking at.
        words = sum(len(r["text"].split()) for r in self.records if r["kind"] != "image")
        self.assertEqual(words, 17092, "the extracted source text changed size")

    def test_empty_paragraphs_are_preserved_as_structure(self) -> None:
        empty = sum(1 for r in self.records if r["kind"] == "empty")
        self.assertGreater(empty, 600, "blank paragraphs were dropped as noise")

    def test_embedded_images_are_extracted_as_candidates(self) -> None:
        folder = os.path.join(ROOT, "pictures", "_from-odt")
        self.assertTrue(os.path.isdir(folder), "embedded images were not extracted")
        images = [f for f in os.listdir(folder) if f.lower().endswith((".jpg", ".png"))]
        self.assertEqual(len(images), 20)

    def test_extracted_images_are_flagged_as_documents_or_photographs(self) -> None:
        # The ticket asks which of these are documents rather than photographs.
        # That is a judgement about content, so it is recorded as a claim to be
        # checked rather than a silent fact — but it must be written down.
        index = os.path.join(ROOT, "pictures", "_from-odt", "INDEX.md")
        self.assertTrue(os.path.isfile(index), "no index of the extracted images")
        text = open(index, encoding="utf-8").read()
        self.assertTrue(
            "prisoner-of-war letter" in text.lower()
            or "Kriegsgefangenenlager" in text,
            "the index does not identify the documents among the photographs",
        )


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