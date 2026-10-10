Type: task
Status: open

# Fetch the build toolchain and prove French renders

Blocks: [Render font candidates and compare them in the PDF](05-font-rendering-prototype.md),
[Choose the typeface and the type scale](06-typeface-and-type-scale.md), and
[Verify that the source text survives into the PDF](08-verify-text-survives-into-pdf.md).

## Question

Standing up the toolchain this map assumes, so that no later layout decision has to be
taken blind. Nothing here is a design decision — it is the precondition for making them.

## Checklist

- [ ] Install **Typst**. There is no LaTeX, Typst, pandoc, ImageMagick or LibreOffice on
      this machine, and no system package manager (no apt, dnf, pacman or flatpak binary).
      `uv` is at `~/.local/bin/uv` but is **not on `PATH`** — a future session will not find
      it either, so the install must not depend on `PATH` being set. The network reaches
      GitHub, PyPI and fonts.google.com, so a static Typst binary is fetchable. Confirm it
      runs.
- [ ] Add a **`.gitignore`**, of which the repo currently has none, and put the engine and
      any fetched binary in a location it covers. "Decide where it lives so it is never
      committed" is a decision with no teeth until something enforces it.
- [ ] Establish a **repeatable install** recorded in the repo — a pinned version, not
      `latest` — so the book rebuilds identically on another machine in ten years. The
      mechanism is unspecified on purpose; pick what is simplest to reproduce.
- [ ] **Provision font candidates; do not choose one.** The typeface decision belongs to
      [Choose the typeface and the type scale](06-typeface-and-type-scale.md), informed by
      [Render font candidates and compare them in the PDF](05-font-rendering-prototype.md).
      Install:
      - **EB Garamond** (SIL OFL, redistributable, true italic, complete French coverage) —
        the strongest candidate, fetched over the network.
      - **TeX Gyre Pagella** — already installed locally, a Palatino-class old-style serif.
      - **TeX Gyre Schola** — already installed locally, a Century-class old-style serif.

      Two notes, both load-bearing. **There is no `Libertinus Serif` on this machine** — an
      earlier draft of this ticket named it as a fallback and was wrong. And `Apple Garamond`
      is installed but is a **licensed Apple font**: not redistributable, and it lacks `€`,
      narrow no-break space and `U+2116`. Do not build on it.

- [ ] Decide **how the font reaches the build reproducibly**: either commit the OFL-licensed
      OTF into the repository, or fetch it from a pinned URL with a checksum check. This is
      the difference between a build that reproduces in ten years and one that silently
      changes. Do not leave it implicit.
- [ ] Prove **French renders correctly**: accented capitals (`É`, `À`, `Ç`), `œ` and `Œ`,
      guillemets with correct spacing, and **French hyphenation rather than English** —
      hyphenation is the load-bearing one, not the glyphs. Note that the ODT has **zero**
      `fo:language` attributes, so its text carries no French tagging; this must be supplied
      at build time, and doing so is metadata, not an alteration of the source text.
- [ ] Confirm the build can place a JPEG by path and scale it without re-encoding loss, and
      report the effective dpi of a sample placement, so the resolution ceiling in the map's
      Notes is confirmed rather than assumed.
- [ ] Decide **who owns colour management**, and record the finding either way. Typst cannot
      emit PDF/X or CMYK — its only print option is PDF 1.7 with a bleed box — and this
      machine has no Ghostscript and no package manager to obtain one. The question is
      whether a Ghostscript pass is installable here at all, or whether the print shop owns
      colour outright. **This currently has no owner**, and if it is forgotten the book
      ships as a file no shop accepts, discovered after all the design work is done.

## Answer

_Not yet resolved._