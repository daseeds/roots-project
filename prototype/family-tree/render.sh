#!/usr/bin/env bash
# PROTOTYPE — throwaway. Render the tree variants at real book geometry.
#
# A, B, D and E are measurement-only. G is the current readable page mockup;
# C and F are superseded experiments and are not included in the render set.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
TYPST="$ROOT/.toolchain/bin/typst"
for v in a-vertical b-bracket d-horizontal e-wrapped g-family-register; do
  rm -f "$HERE/out-$v"-*.png
  "$TYPST" compile --root "$ROOT" --font-path "$ROOT/.toolchain/fonts" \
    --ppi 150 "$HERE/variant-$v.typ" "$HERE/out-$v-{p}.png"
  echo "rendered out-$v-{p}.png"
done
