# Family tree — register prototype (throwaway)

The current experiment is **Variant G**, a register grouped by parent family.
The source data in `tree-data.typ` is transcribed from `.scratch/livre-famille/spec.md`
(`Arbre Genealogique`). The goal is quick legibility: identify each parent unit,
then see that unit's children together as siblings, with no connector lines.

    ./render.sh        # renders the measurement sheets and Variant G to PNG

## Register structure

- Every parent couple has its own pale block.
- Each parent is on a separate, consistently aligned line with their date at the
  right. This avoids the wrapped, misaligned first-generation couple.
- Their children are listed immediately below the rule, with branch markers and
  aligned dates. Children in one block are the sibling set.
- A family block is kept together across page breaks, so a parent heading is
  never separated from its children.
- `xx`, missing dates, and Nicolas's adoption note are retained from the spec.
- An empty children list means no descendants: the block simply ends after the
  parent lines, with no explanatory text or placeholder.

Variant G renders as a five-page A5 register. Inspect `out-g-family-register-1.png`
through `out-g-family-register-5.png`.

## Other experiments

A, B, D and E now render **measurements only**. Their full diagrams exceed the
100 × 178 mm text area and were being clipped; those unreadable drawing pages
have been removed rather than presented as candidates.

C (flat generation bands) and F (diagram plus register) are superseded
experiments. They are kept as source history but are not rendered by the default
script; their old output images have been removed.

The current measurement sheets report:

| variant | result |
|---|---|
| A, full vertical tree | 178.7 mm high and 288.6 mm at the widest generation |
| B, descendancy crop | still 288.6 mm wide |
| D, horizontal tree | 963.4 mm wide |
| E, three units per row | 413.1 mm high |

## Data boundaries

- The two ancestral branches converge through Christiane GUIMONNEAU (1918–2008)
  and Marcel LETESSIER (1913–1978).
- Catherine and Charlotte each have two separate unions in the spec, so they
  appear in two family blocks.
- The current spec includes Bernadette × Louis MALLE, Catherine × Arnaud and
  Vincent × Aurélie with their newly listed descendants; the register follows
  those updates.
- Names, dates, spellings, and `xx` partners follow the current spec; no further
  relationships are inferred.

This is a visual prototype, not production book source. All PNGs are disposable;
run `./render.sh` to regenerate them.
