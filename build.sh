#!/usr/bin/env bash
#
# The build. This is the single seam the project's tests run against — if you
# want to know whether the book is sound, run this and look at what comes out.
#
# Extra arguments are passed through to `typst compile`, so tests can ask for a
# rasterised render of the same source without a second entry point:
#
#     ./build.sh                                   # build/book.pdf
#     ./build.sh --format png --ppi 110            # build/book-1.png, build/book-2.png
#
# Installs the toolchain on first run, and whenever its pins change.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TYPST="$ROOT/.toolchain/bin/typst"
OUT_DIR="$ROOT/build"

if [ ! -x "$TYPST" ]; then
    "$ROOT/toolchain/install.sh"
fi

# Pinned build timestamp, so two builds of the same source are byte-identical.
# Typst otherwise stamps the wall clock into /CreationDate and /ModDate, which
# makes every build unique and turns "does this rebuild the same book?" into a
# question that can only ever answer no.
set -a
# shellcheck source=toolchain/versions.env
. "$ROOT/toolchain/versions.env"
set +a
export SOURCE_DATE_EPOCH

mkdir -p "$OUT_DIR"

# --- source text ----------------------------------------------------------
# Extracted from the ODT, then verified by a second, independent implementation.
# The verifier failing fails the build: source text is reproduced
# character-for-character or the book is not built at all.
ODT="$ROOT/text/Assemblage.odt"
if [ -f "$ODT" ]; then
    # One extraction, which writes both the source text and the candidate
    # images. Running it a second time "for the images" would rewrite the
    # source text *after* it was verified, which is a confusing way to say
    # something.
    "$ROOT/tools/extract_source.py" || exit 1
    "$ROOT/tools/assemble.py" || exit 1
    if ! "$ROOT/tools/verify_source.py"; then
        printf '\nBUILD FAILED: the extracted source text does not match %s\n' \
            "$ODT" >&2
        printf 'Source text is reproduced character-for-character or not at all.\n' >&2
        exit 1
    fi
else
    printf 'warning: %s not found; building without source text\n' "$ODT" >&2
    printf '         the source material is local and uncommitted by design\n' >&2
fi

output="$OUT_DIR/book.pdf"
if [ "${1:-}" = "--format" ] && [ "${2:-}" = "png" ]; then
    # A multi-page raster export needs a page-number template; without one Typst
    # refuses, because it has no way to name the second file.
    output="$OUT_DIR/book-{p}.png"
fi

# Default the raster resolution, but never fight a caller who set it: Typst
# rejects a repeated --ppi outright.
caller_set_ppi=0
for arg in "$@"; do
    if [ "$arg" = "--ppi" ]; then
        caller_set_ppi=1
        break
    fi
done

ppi=()
if [ "$caller_set_ppi" -eq 0 ]; then
    ppi=(--ppi 300)
fi

exec "$TYPST" compile \
    --root "$ROOT" \
    --font-path "$ROOT/.toolchain/fonts" \
    "${ppi[@]}" \
    "$ROOT/book/main.typ" \
    "$output" \
    "$@"