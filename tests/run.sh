#!/usr/bin/env bash
#
# Run the test suite against the build seam.
#
# Deliberately one entry point, matching build.sh: the tests are reached the same
# way a reader would reach the book.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [ ! -x "$ROOT/build.sh" ]; then
    printf 'build.sh is not executable — run: chmod +x build.sh tests/run.sh\n' >&2
    exit 1
fi

# No pytest, no pip, no package manager on this machine — unittest is stdlib,
# which is the only reason the suite runs at all here.
exec python3 -m unittest discover -s "$ROOT/tests" -p 'test_*.py' -v "$@"