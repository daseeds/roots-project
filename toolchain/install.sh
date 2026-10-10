#!/usr/bin/env bash
#
# Install the build toolchain into .toolchain/, reproducibly.
#
# Deliberately free of any dependency on the user's shell: no `uv`, no package
# manager, no reliance on anything being on PATH beyond curl, tar and
# sha256sum. `uv` lives at ~/.local/bin/uv and is not on PATH; a future session
# must not have to know that.
#
# Idempotent: re-running verifies what is already there and does no work if it
# is already correct.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOLCHAIN="$ROOT/.toolchain"
BIN="$TOOLCHAIN/bin"
FONTS="$TOOLCHAIN/fonts"

# versions.env is shell, and is sourced.
# shellcheck source=toolchain/versions.env
. "$ROOT/toolchain/versions.env"

mkdir -p "$BIN" "$FONTS"

log() { printf '  %s\n' "$*"; }

sha_of() { sha256sum "$1" | cut -d' ' -f1; }

# fetch <url> <destination> <expected-sha256>
# Writes only if the file is absent or does not match its pin. A checksum
# mismatch on an existing file is treated as corruption and re-fetched, because
# silently proceeding on a bad binary is how a build stops being reproducible.
fetch() {
    local url="$1" dest="$2" want="$3" got

    if [ -f "$dest" ]; then
        got="$(sha_of "$dest")"
        if [ "$got" = "$want" ]; then
            log "ok      $(basename "$dest")"
            return 0
        fi
        log "corrupt $(basename "$dest") — refetching"
        rm -f "$dest"
    fi

    curl --fail --silent --show-error --location --max-time 300 -o "$dest.tmp" "$url"
    got="$(sha_of "$dest.tmp")"
    if [ "$got" != "$want" ]; then
        rm -f "$dest.tmp"
        printf 'checksum mismatch for %s\n  expected %s\n  got      %s\n' \
            "$url" "$want" "$got" >&2
        exit 1
    fi
    mv "$dest.tmp" "$dest"
    log "fetched $(basename "$dest")"
}

printf 'Installing toolchain (Typst %s)\n' "$TYPST_VERSION"

# --- the engine -------------------------------------------------------------
# Installed under a version-stamped name, so the active engine is readable from
# the filesystem without running anything.
if [ ! -x "$BIN/typst-$TYPST_VERSION" ]; then
    tmpdir="$(mktemp -d)"
    trap 'rm -rf "$tmpdir"' EXIT
    fetch "$TYPST_URL" "$tmpdir/typst.tar.xz" "$TYPST_SHA256"
    tar -xJf "$tmpdir/typst.tar.xz" -C "$tmpdir"
    # Locate the binary rather than assuming the archive's directory layout —
    # the upstream tarball nests it under typst-<platform>/, and a rename there
    # would otherwise break the install in a way that is tedious to diagnose.
    engine="$(find "$tmpdir" -type f -name typst -perm -u+x | head -n 1)"
    if [ -z "$engine" ]; then
        printf 'no typst binary found in %s\n' "$TYPST_URL" >&2
        exit 1
    fi
    install -m 0755 "$engine" "$BIN/typst-$TYPST_VERSION"
fi
ln -sfn "typst-$TYPST_VERSION" "$BIN/typst"

# Verify the engine reports the version we pinned, rather than trusting the
# filename we just wrote.
actual="$("$BIN/typst" --version | awk '{print $2}')"
if [ "$actual" != "$TYPST_VERSION" ]; then
    printf 'Typst version mismatch: pinned %s, binary reports %s\n' \
        "$TYPST_VERSION" "$actual" >&2
    exit 1
fi
log "engine   typst $actual"

# --- the fonts --------------------------------------------------------------
# fonts.lock is DATA and is parsed, never sourced.
font_count=0
system_count=0
# `|| [ -n "${kind:-}" ]` guards the last line: read returns non-zero at EOF
# without a trailing newline, having still populated the variables, so a plain
# `while read` silently drops the final font. It did, once.
while IFS='|' read -r kind name url sha || [ -n "${kind:-}" ]; do
    case "$kind" in
        font)
            [ -n "${name:-}" ] || continue
            fetch "$url" "$FONTS/$name" "$sha"
            font_count=$((font_count + 1))
            ;;
        systemfont)
            # Present on this machine rather than fetchable. Pinned by the
            # checksum of the exact file, and copied in so the build uses these
            # bytes rather than whatever fontconfig resolves.
            [ -n "${name:-}" ] || continue
            if [ ! -f "$url" ]; then
                printf 'missing system font: %s (%s)\n' "$name" "$url" >&2
                continue
            fi
            got="$(sha_of "$url")"
            if [ "$got" != "$sha" ]; then
                printf 'system font %s does not match its pin\n  expected %s\n  got      %s\n' \
                    "$name" "$sha" "$got" >&2
                exit 1
            fi
            cp -f "$url" "$FONTS/$name"
            log "system  $(basename "$name")"
            system_count=$((system_count + 1))
            ;;
    esac
done < "$ROOT/toolchain/fonts.lock"

if [ "$font_count" -eq 0 ]; then
    printf 'no fonts in toolchain/fonts.lock\n' >&2
    exit 1
fi
if [ "$system_count" -eq 0 ]; then
    printf 'no system fonts in toolchain/fonts.lock — the candidate comparison\n' >&2
    printf 'would have only one face to compare\n' >&2
    exit 1
fi

# Licence text. Not a build input, so fetched without a checksum; failing to get
# it must not fail the install.
if [ ! -f "$FONTS/OFL.txt" ]; then
    curl --fail --silent --show-error --location --max-time 120 -o "$FONTS/OFL.txt" \
        "https://raw.githubusercontent.com/google/fonts/f8c1d3d6cc75e30d77130bdcbfbff27e3b6233fe/ofl/ebgaramond/OFL.txt" \
        || printf '  warn    could not fetch OFL.txt (licence text)\n' >&2
fi

printf 'Toolchain ready: %s\n' "$BIN/typst"