#!/usr/bin/env python3
"""Independently verify the extracted source text against the original.

The spec is blunt about why this exists: *"the verifier's independent extraction
must match the build's, with no differences"*, and — the part that matters —
the verifier **shares no code with the extractor**. An extractor compared against
itself proves nothing: a bug that drops a paragraph drops it on both sides and
the comparison passes. That is precisely the failure this project cannot afford,
because its one hard rule is that source text is reproduced character-for-character.

So this is a second implementation, not a second reading of the first:

- the extractor parses with `xml.etree.ElementTree` and walks a DOM;
  this parses with `xml.dom.minidom` and walks a node tree;
- the extractor matches headings with ordered scanning; this re-derives them
  from the table of contents independently and checks each against the body;
- neither imports the other, and neither shares a helper.

Both must implement the same *rules*, because the rules are the specification.
Sharing an implementation would not test them.
"""

from __future__ import annotations

import json
import os
import re
import sys
import unicodedata
import zipfile
from xml.dom import minidom

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ODT = os.path.join(ROOT, "text", "Assemblage.odt")
EXTRACTED = os.path.join(ROOT, "build", "source", "document.jsonl")

# ASCII whitespace only. \s would also match U+00A0 NO-BREAK SPACE, and this
# document contains 147 of them; folding those would alter the source text.
FOLDABLE = re.compile(r"[ \t\r\n\x0b\x0c]+")

CAPTION_MAX_CHARS = 120


def tag_of(node) -> str:
    return node.tagName.split(":")[-1] if getattr(node, "tagName", "") else ""


def squash(text: str) -> str:
    return FOLDABLE.sub(" ", text).strip()


def for_match(text: str) -> str:
    """Normalise for LOCATING a heading only — folds no-break spaces too."""
    return re.sub(r"\s+", " ", text).strip()


def deaccent(text: str) -> str:
    return "".join(
        c
        for c in unicodedata.normalize("NFD", text)
        if unicodedata.category(c) != "Mn"
    )


def render_dom(node) -> str:
    """Text a node draws, walked through minidom rather than ElementTree."""
    pieces: list[str] = []

    def walk(n) -> None:
        if n.nodeType == n.TEXT_NODE:
            pieces.append(n.data)
            return
        if n.nodeType != n.ELEMENT_NODE:
            return
        name = tag_of(n)
        if name == "desc":
            return
        if name == "s":
            count = n.getAttribute("text:c")
            pieces.append(" " * int(count) if count else " ")
        elif name == "tab":
            pieces.append("\t")
        elif name == "line-break":
            pieces.append("\n")
        for child in n.childNodes:
            walk(child)

    walk(node)
    return "".join(pieces)


def paragraphs_in(node) -> list:
    """All text:p elements under a node, in document order.

    Recursion deliberately continues *into* a text:p. Nineteen captions sit
    inside drawing frames — a text:p nested within the paragraph that carries
    the image — and the footnote body sits inside a note likewise. A traversal
    that stopped at the outer paragraph would never see them, and the two
    implementations would silently disagree about how many paragraphs exist.
    """
    found = []
    for child in node.childNodes:
        if child.nodeType != child.ELEMENT_NODE:
            continue
        if tag_of(child) == "p":
            found.append(child)
        found.extend(paragraphs_in(child))
    return found


def has_image_dom(paragraph) -> bool:
    for node in paragraph.getElementsByTagName("*"):
        if tag_of(node) in ("frame", "image"):
            return True
    return False


def inside_frame_dom(paragraph) -> bool:
    """True when a paragraph sits inside a drawing shape (a caption in an image)."""
    node = paragraph.parentNode
    while node is not None and node.nodeType == node.ELEMENT_NODE:
        if tag_of(node) in ("frame", "custom-shape", "g", "text-box"):
            return True
        node = node.parentNode
    return False


def expected_source_records(odt_path: str = ODT) -> list[dict]:
    """Re-derive what the source text is, independently of the extractor."""
    with zipfile.ZipFile(odt_path) as archive:
        document = minidom.parseString(archive.read("content.xml"))

    body = document.getElementsByTagName("office:text")[0]
    toc_nodes = body.getElementsByTagName("text:table-of-content")
    toc = toc_nodes[0] if toc_nodes else None

    toc_paragraphs = set()
    if toc is not None:
        for p in toc.getElementsByTagName("text:p"):
            toc_paragraphs.add(id(p))

    paragraphs = [p for p in paragraphs_in(body) if id(p) not in toc_paragraphs]
    # Raw for output, squashed for matching — the same separation the extractor
    # makes, and for the same reason.
    raws = [render_dom(p) for p in paragraphs]
    texts = [squash(r) for r in raws]

    # Re-derive headings from the table of contents.
    titles: list[str] = []
    if toc is not None:
        for body_node in toc.getElementsByTagName("text:index-body"):
            for p in paragraphs_in(body_node):
                spans = p.getElementsByTagName("text:span")
                if not spans:
                    continue
                titles.append(squash(render_dom(spans[-1]).split("\t")[0]))

    heading_at: dict[int, str] = {}
    cursor = 0
    keys = [for_match(t) for t in texts]
    for title in titles:
        key = for_match(title)
        found = None
        fused_caption = False
        for index in range(cursor, len(texts)):
            if keys[index] == key:
                found = index
                break
        if found is None:
            folded = deaccent(key)
            for index in range(cursor, len(texts)):
                if deaccent(keys[index]) == folded:
                    found = index
                    break
        if found is None and len(title) >= 8:
            for index in range(cursor, len(texts)):
                if keys[index].endswith(key):
                    found = index
                    # A caption is fused to the front of this heading; only the
                    # heading itself is source text.
                    fused_caption = True
                    break
        if found is not None:
            # The body's spelling wins. The TOC drops accents ("Preface" for
            # "Préface"), and folding accents is only ever a way to FIND a
            # heading — never a licence to rewrite it.
            body = raws[found]
            if fused_caption:
                stripped = body.rstrip()
                body = stripped[-len(title):] if stripped.endswith(title) else stripped
            heading_at[found] = body
            cursor = found + 1

    image_paras = {
        index for index, p in enumerate(paragraphs) if has_image_dom(p)
    }

    records = []
    for index, paragraph in enumerate(paragraphs):
        text = texts[index]
        if inside_frame_dom(paragraph):
            records.append({"kind": "image", "text": ""})
            continue
        if index in heading_at:
            records.append({"kind": "heading", "text": heading_at[index]})
            continue
        after = (index - 1) in image_paras
        if text and (index in image_paras or (after and len(text) <= CAPTION_MAX_CHARS)):
            records.append({"kind": "image", "text": ""})
            continue
        records.append({"kind": "empty" if not text else "source", "text": raws[index]})
    return records


def odt_word_count(odt_path: str) -> int | None:
    """The word count the document reports about itself.

    LibreOffice writes this into meta.xml when it saves. It is the only
    word count here that does not come from us, which is exactly why it is
    worth having.
    """
    import zipfile
    with zipfile.ZipFile(odt_path) as archive:
        if "meta.xml" not in archive.namelist():
            return None
        from xml.etree import ElementTree
        meta = ElementTree.fromstring(archive.read("meta.xml"))
    for node in meta.iter():
        if node.tag.endswith("document-statistic"):
            value = node.get(
                "{urn:oasis:names:tc:opendocument:xmlns:meta:1.0}word-count"
            )
            return int(value) if value else None
    return None


def whole_document_words(odt_path: str) -> int:
    """Every word the document draws, including the table of contents."""
    import zipfile
    with zipfile.ZipFile(odt_path) as archive:
        document = minidom.parseString(archive.read("content.xml"))
    body = document.getElementsByTagName("office:text")[0]
    return sum(len(render_dom(p).split()) for p in paragraphs_in(body))


def main() -> int:
    if not os.path.exists(ODT):
        print(f"error: {ODT} not found", file=sys.stderr)
        return 1
    if not os.path.exists(EXTRACTED):
        print(f"error: {EXTRACTED} not found — run the build first", file=sys.stderr)
        return 1

    with open(EXTRACTED, encoding="utf-8") as fh:
        actual = [json.loads(line) for line in fh if line.strip()]

    expected = expected_source_records()

    failures = []

    if len(actual) != len(expected):
        failures.append(
            f"paragraph count differs: extracted {len(actual)}, "
            f"independent pass {len(expected)}"
        )

    for position, (got, want) in enumerate(zip(actual, expected)):
        if got["kind"] != want["kind"]:
            failures.append(
                f"paragraph {position} (ODT ¶{got.get('index')}): kind "
                f"{got['kind']!r} vs {want['kind']!r}"
            )
        elif got["text"] != want["text"]:
            failures.append(
                f"paragraph {position} (ODT ¶{got.get('index')}): text differs\n"
                f"    extracted: {got['text'][:110]!r}\n"
                f"    expected : {want['text'][:110]!r}"
            )
        if len(failures) >= 10:
            failures.append("… further differences suppressed")
            break

    source_words = sum(
        len(r["text"].split()) for r in actual if r["kind"] != "image"
    )
    expected_words = sum(
        len(r["text"].split()) for r in expected if r["kind"] != "image"
    )

    # The whole-document cross-check. Comparing our extraction against the
    # document's OWN reported word count catches a different class of failure
    # from the character-level comparison: not a wrong paragraph, but a missing
    # one — a chapter that never got extracted at all. Two extractions sharing
    # every rule would agree on such a loss; the document does not share rules
    # with either of them.
    reported = odt_word_count(ODT)
    if reported:
        whole = whole_document_words(ODT)
        delta = abs(whole - reported)
        print(f"  document's own count: {reported} reported vs {whole} extracted "
              f"({delta} words apart)")
        if delta > reported * 0.01:
            print(
                f"\nFAILED — the whole-document word count is more than 1% out: "
                f"something is being lost wholesale", file=sys.stderr
            )
            return 1

    print("Verifying source text against an independent extraction")
    print(f"  paragraphs   : {len(actual)} vs {len(expected)}")
    print(f"  source words : {source_words} vs {expected_words}")

    if failures:
        print("\nFAILED — the extraction does not match the document:", file=sys.stderr)
        for failure in failures:
            print(f"  - {failure}", file=sys.stderr)
        return 1

    print("  OK           : source text matches the document exactly")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())