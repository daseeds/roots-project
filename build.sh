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

mkdir -p "$OUT_DIR"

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