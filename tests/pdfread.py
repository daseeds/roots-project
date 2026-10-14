"""A very small PDF reader, written because this machine has none.

There is no `pdftotext`, no `mutool`, no Ghostscript and no package manager to
obtain any of them, so the test suite reads what it needs out of the PDF with the
standard library alone. Typst's output is friendly: objects are uncompressed,
there are no object streams, and every stream is a single FlateDecode or a
verbatim JPEG.

Scope is deliberately narrow. This reads what the build's assertions need — page
boxes, embedded font programs and their glyph coverage, and image placement. It is
not a general PDF library and does not try to be.

Text extraction is explicitly NOT here. That is the subject of a separate ticket,
which has to establish whether it is achievable at all.
"""

from __future__ import annotations

import re
import zlib

_OBJ = re.compile(rb"(\d+)\s+0\s+obj\b(.*?)\bendobj", re.DOTALL)
_STREAM = re.compile(rb"stream\r?\n(.*?)\r?\nendstream", re.DOTALL)


class Pdf:
    def __init__(self, path: str) -> None:
        with open(path, "rb") as fh:
            self.data = fh.read()
        self.objects: dict[int, tuple[bytes, bytes | None]] = {}
        for match in _OBJ.finditer(self.data):
            number = int(match.group(1))
            body = match.group(2)
            stream = _STREAM.search(body)
            if stream:
                head = body[: stream.start()]
                raw = stream.group(1)
                self.objects[number] = (head, self._decode(head, raw))
            else:
                self.objects[number] = (body, None)

    def _decode(self, head: bytes, raw: bytes) -> bytes:
        if b"/FlateDecode" in head:
            try:
                return zlib.decompress(raw)
            except zlib.error:
                # Some writers emit a slightly ragged final stream; a partial
                # inflate recovers the structured prefix, which is enough for
                # everything we inspect.
                d = zlib.decompressobj()
                return d.decompress(raw)
        return raw

    # -- object helpers ----------------------------------------------------

    def raw(self, number: int) -> bytes:
        return self.objects[number][0]

    def stream(self, number: int) -> bytes | None:
        return self.objects[number][1]

    def resolve(self, token: bytes) -> bytes:
        """Follow an indirect reference such as ``12 0 R`` to its object body."""
        number = int(token.split()[0])
        return self.raw(number)

    # -- pages -------------------------------------------------------------

    def pages(self) -> list[int]:
        return [
            num
            for num, (body, _) in self.objects.items()
            if re.search(rb"/Type\s*/Page\b", body)
        ]

    def page_box(self, page: int, name: bytes) -> tuple[float, float, float, float] | None:
        body = self.raw(page)
        found = re.search(rb"/" + name + rb"\s*\[([^\]]*)\]", body)
        if not found:
            return None
        nums = [float(n) for n in found.group(1).split()]
        return (nums[0], nums[1], nums[2], nums[3])

    def content_streams(self, page: int) -> list[bytes]:
        body = self.raw(page)
        found = re.search(rb"/Contents\s*\[([^\]]*)\]", body)
        refs: list[bytes] = []
        if found:
            refs = re.findall(rb"\d+\s+0\s+R", found.group(1))
        else:
            single = re.search(rb"/Contents\s+(\d+\s+0\s+R)", body)
            if single:
                refs = [single.group(1)]
        out = []
        for ref in refs:
            data = self.stream(int(ref.split()[0]))
            if data:
                out.append(data)
        return out

    # -- fonts -------------------------------------------------------------

    def font_descriptors(self) -> list[int]:
        return [
            num
            for num, (body, _) in self.objects.items()
            if re.search(rb"/Type\s*/FontDescriptor", body)
        ]

    def font_program(self, descriptor: int) -> bytes | None:
        """The embedded font program for a descriptor, or None if it is absent."""
        body = self.raw(descriptor)
        found = re.search(rb"/FontFile[23]?\s+(\d+)\s+0\s+R", body)
        if not found:
            return None
        return self.stream(int(found.group(1)))

    def catalog_lang(self) -> str | None:
        body = self.data
        found = re.search(rb"/Catalog[^>]*?/Lang\(([^)]*)\)", body, re.DOTALL)
        return found.group(1).decode("latin-1") if found else None

    # -- images ------------------------------------------------------------

    def images(self) -> list[int]:
        return [
            num
            for num, (body, _) in self.objects.items()
            if re.search(rb"/Subtype\s*/Image", body)
        ]

    def image_names(self) -> dict[int, str]:
        """Map each image object number to the name its page draws it under.

        Placement is expressed per resource name, so measuring an image's
        resolution requires knowing which name refers to it.
        """
        names: dict[int, str] = {}
        for num, (body, _) in self.objects.items():
            if not re.search(rb"/Type\s*/Page\b", body):
                continue
            # /Resources is usually an indirect reference, so it has to be
            # followed before /XObject can be read out of it.
            indirect = re.search(rb"/Resources\s+(\d+)\s+0\s+R", body)
            if indirect:
                resources = self.raw(int(indirect.group(1)))
            else:
                inline = re.search(rb"/Resources\s*<<(.*)", body, re.DOTALL)
                resources = inline.group(1) if inline else b""
            found = re.search(rb"/XObject\s*<<(.*?)>>", resources, re.DOTALL)
            if not found:
                continue
            for name, ref in re.findall(
                rb"/([^\s/\[\]<>(){}]+)\s+(\d+)\s+0\s+R", found.group(1)
            ):
                names[int(ref)] = name.decode()
        return names

    def image_name(self, image: int) -> str | None:
        return self.image_names().get(image)

    def image_info(self, image: int) -> dict:
        body = self.raw(image)
        info = {}
        for key in (b"Width", b"Height"):
            found = re.search(rb"/" + key + rb"\s+(\d+)", body)
            if found:
                info[key.decode().lower()] = int(found.group(1))
        info["filter"] = (
            b"DCTDecode" if b"/DCTDecode" in body else b"unknown"
        )
        info["bytes"] = self.stream(image) or b""
        return info

    def image_placement(self, page: int) -> dict[str, tuple[float, float]]:
        """Map each placed XObject name to its drawn width and height in points.

        The scale a resource is drawn at lives in the `cm` matrix immediately
        preceding the `Do` that draws it. Good enough for images, which Typst
        always draws with an axis-aligned matrix.
        """
        placed: dict[str, tuple[float, float]] = {}
        for content in self.content_streams(page):
            placed.update(self._cm_pairs(content))
        return placed

    def _cm_pairs(self, content: bytes) -> dict[str, tuple[float, float]]:
        placed: dict[str, tuple[float, float]] = {}
        # The XObject name is captured as its own group. Consuming the `Do` in
        # the pattern and then searching the tail for another `Do` — which is
        # what this did first — can never match.
        for match in re.finditer(
            rb"([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+cm"
            rb"(?:[^/]*?)/([^\s/\[\]<>(){}]+)\s+Do",
            content,
            re.DOTALL,
        ):
            sx, sy = abs(float(match.group(1))), abs(float(match.group(4)))
            placed[match.group(7).decode()] = (sx, sy)
        return placed

    # -- text layer --------------------------------------------------------

    def shown_text(self, page: int) -> bytes:
        """Concatenate the strings the page actually draws.

        Typst emits `TJ` arrays of escaped byte strings, never bare `Tj`, so a
        check that only looks for `Tj` silently counts zero characters and never
        fails. This walks both operators and unescapes the literals, giving an
        approximate but real measure of how much text a page carries.
        """
        chunks: list[bytes] = []
        literal = re.compile(rb"\((?:[^()\\]|\\.)*\)", re.DOTALL)
        for content in self.content_streams(page):
            for match in re.finditer(rb"\[(.*?)\]\s*TJ|\((.*?)\)\s*Tj", content, re.DOTALL):
                body = match.group(1)
                if body is not None:
                    # A TJ array holds several parenthesised literals, which have
                    # to be pulled out individually — keeping the parentheses
                    # themselves inflates the count by two per fragment.
                    for lit in literal.findall(body):
                        chunks.append(_unescape_pdf_string(lit[1:-1]))
                elif match.group(2) is not None:
                    chunks.append(_unescape_pdf_string(match.group(2)))
        return b"".join(chunks)

    def shown_characters(self, page: int) -> int:
        """Approximate characters drawn on a page.

        The font is CID-keyed, so each glyph occupies two bytes. Dividing by two
        gives characters; dividing again to get words conflates the two, and
        makes a caption look nine characters long instead of forty-seven.
        """
        return len(self.shown_text(page)) // 2

    def to_unicode_codepoints(self) -> set[int]:
        """Every Unicode codepoint the PDF's text layer maps back to.

        Typst embeds fonts as CID-keyed subsets with no `cmap` table, so the
        embedded font program cannot answer "which characters are in here".
        The `/ToUnicode` CMap is where a PDF records that mapping, and it is
        also what makes the book searchable and copy-pasteable — so asserting on
        it tests something that matters in its own right.
        """
        points: set[int] = set()
        for _, stream in self.objects.values():
            if not stream or b"begincmap" not in stream:
                continue
            points |= self._parse_cmap(stream)
        return points

    @staticmethod
    def _parse_cmap(stream: bytes) -> set[int]:
        points: set[int] = set()
        for block in re.findall(rb"beginbfchar(.*?)endbfchar", stream, re.DOTALL):
            for src, dst in re.findall(rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", block):
                points |= _utf16be(dst)
        for block in re.findall(rb"beginbfrange(.*?)endbfrange", stream, re.DOTALL):
            for start, end, dst in re.findall(
                rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", block
            ):
                lo, hi = int(start, 16), int(end, 16)
                base = int(dst, 16)
                for i in range(min(hi - lo + 1, 0x1000)):
                    points |= _utf16be(f"{base + i:04X}")
        return points


def font_codepoints(path: str) -> set[int]:
    """Every codepoint a font can draw.

    Asked of `fc-query`, not hand-parsed. An earlier version parsed the `cmap`
    table directly and reported that a font could not draw the letter "a",
    because the format-4 subtable it read had indirect lookups it did not
    follow. fontconfig is installed, is the same authority Typst ultimately
    defers to, and answers correctly.

    Used to ask the question the substitution test cares about: which
    characters in the source text cannot be drawn by the chosen face. Typst
    answers that question by silently reaching for a font it ships itself, and
    the page still looks nearly right.
    """
    import subprocess

    out = subprocess.run(
        ["fc-query", "-f", "%{charset}", path],
        capture_output=True, text=True, check=True,
    ).stdout
    points: set[int] = set()
    for token in out.split():
        if "-" in token:
            low, high = token.split("-", 1)
            low, high = int(low, 16), int(high, 16)
        else:
            low = high = int(token, 16)
        points.update(range(low, high + 1))
    return points


def _utf16be(hex_digits: bytes) -> set[int]:
    raw = bytes.fromhex(hex_digits.decode())
    if len(raw) % 2:
        raw += b"\x00"
    return {int.from_bytes(raw[i : i + 2], "big") for i in range(0, len(raw), 2)}


_OCTAL = re.compile(rb"\\([0-7]{1,3})")


def _unescape_pdf_string(body: bytes) -> bytes:
    """Resolve the octal escapes Typst writes into the bytes they denote."""
    return _OCTAL.sub(lambda m: bytes([int(m.group(1), 8)]), body)
