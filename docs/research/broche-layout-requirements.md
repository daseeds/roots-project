# What a perfect-bound A5 book physically requires

Research for `.scratch/livre-famille/issues/01-broche-layout-requirements.md`.
Settled 2026-10-10. Sources are print-shop spec sheets, ISO/PDF standards
documentation and the Typst reference — no blogs, no calculators.

**One correction up front.** The ticket's framing mentions "ISO 12830". ISO 12830 is
*Paper, board and pulps — Determination of acid-soluble magnesium, calcium,
manganese, iron, copper, sodium and potassium* — a paper-chemistry standard (2011
edition withdrawn, superseded by ISO 12830:2019), not a prepress or layout
standard. It has nothing to say about margins or PDF. The standards that matter here
are **ISO 15930** (PDF/X) and **ISO 12647** (process control). If paper permanence
ever becomes a question, ISO 12830 is a paper test, and the right question to ask the
printer is which permanence-classified stock they are quoting.

---

## 1. Answers, one per bullet

### Cover geometry — how much the cover wraps past the trim

**3 mm past the trim on the three outer edges, and 3 mm past on the spine-side edges
of the cover panels too.** The cover is one sheet: back cover + spine + front cover,
sized `(2 × trim width + spine) + 2 × bleed` by `trim height + 2 × bleed`.

For A5 with 3 mm bleed, before the spine is known:

| | mm |
| --- | --- |
| back cover | 148 |
| spine | *S* |
| front cover | 148 |
| cover file width, with 3 mm bleed at each outer end | **302 + S** |
| cover file height, with 3 mm bleed top and bottom | **216** |

Sources: Pumbo (*fond perdu de 3 mm*, cover = *quatrième de couverture à gauche, dos au
milieu, première de couverture à droite sur une seule page PDF*); Printworld
(`Fond perdu : au moins 2 mm`, but the same shop supplies 3 mm templates and describes
the bleed as extending 3 mm beyond trim on all sides); Presence Graphique
(*largeur = deux fois la largeur du livre fini + l'épaisseur du dos + fonds perdus de
3 mm à droite et à gauche*); KDP cover bleed = 0.125 in / 3.2 mm; Blurb cover bleed =
0.125 in / 3.175 mm. **3 mm is the consensus figure**; 2 mm is the smallest any source
quotes.

Cover *content* sits further in than the bleed: Blurb's safe boundary is **1/4 in
(6.35 mm)** from the trim on all four cover edges; PrintNumeric suggests
**15 mm outside, 20 mm at the gutter**; Presence Graphique suggests 10–15 mm head/foot
and ~20 mm inside/outside. For a spine and a title, plan **≥ 10 mm**.

### Spine width from page count and caliper

**Spine = page count × per-page thickness**, where per-page thickness is either the
printer's published factor or half the mill's sheet caliper:
`S = (pages ÷ 2) × caliper`.

Published per-page factors (KDP, the only vendor that publishes them):

| stock | factor | per page in mm |
| --- | --- | --- |
| black on white / standard colour on white | 0.002252 in | 0.0572 mm |
| black on cream | 0.0025 in | 0.0635 mm |
| premium colour on white | 0.002347 in | 0.0596 mm |

Resulting spines:

| pages | white | cream | premium colour |
| --- | --- | --- | --- |
| 96 | 5.5 mm | 6.1 mm | 5.7 mm |
| 112 | 6.4 mm | 7.1 mm | 6.7 mm |
| 128 | 7.3 mm | 8.1 mm | 7.6 mm |
| 160 | 9.2 mm | 10.2 mm | 9.5 mm |
| 200 | 11.4 mm | 12.7 mm | 11.9 mm |

Do **not** compute from gsm or lb — caliper and basis weight diverge (Printing Partners:
80# gloss 0.0037 in vs 50# offset 0.0039 in). Several printers add a glue or milling
allowance to the measured block; Printing Partners explicitly does not. **The printer's
own number wins**, always.

### Page-count range

Perfect binding is bounded by **thickness, not page count**.

- Floor for a *dos carré collé* at trade sizes: **~40–48 pages** (Welye: 40–800+,
  multiple of 2; another French shop: *dès ~48 pages*). Print-on-demand floors vary
  more: KDP 24, Vervante 70 (*35 sheets*), Blurb per-size.
- Below a **1/8 in (3.2 mm)** spine a book opens better saddle-stitched (Printing
  Partners), which at 0.057 mm/page is ~56 pages.
- Ceiling: **828 pages** (KDP), **800 pages / 400 sheets** (Vervante), **2.56 in**
  (65 mm) block on a Production Partners Horizon BQ-470 — roughly 1,300 pages on thin
  stock.
- **Spine lettering**: KDP allows it only above 79 pages and then demands 0.0625 in
  (1.6 mm) clearance from each fold; Lulu says omit it at 80 pages or fewer and wants
  0.125 in (3.175 mm) per side; PrintNumeric says print nothing on the spine — and
  print no contrasting colour band — if the spine is under **7 mm**, because the
  binder has ±1 mm centring tolerance.

This book lands around 110–160 pages, so: spine ≈ **6–10 mm**, comfortably bindable,
and **no type on the spine** (it sits at or under the 7 mm threshold).

### Gutter — the real floor

**The floor is 9.6 mm, and the honest working figure is 15 mm.**

KDP's minimum inside (gutter) margin by page count — the only published table:

| page count | minimum gutter |
| --- | --- |
| 24–150 | **9.6 mm** (0.375 in) |
| 151–300 | **12.7 mm** (0.5 in) |
| 301–500 | **15.9 mm** (0.625 in) |
| 501–700 | **19.1 mm** (0.75 in) |
| 701–828 | **22.3 mm** (0.875 in) |

The French and Belgian shops ask for more. Welye: **15 mm from the binding edge**.
A French *dos carré collé* instruction sheet: content at least **15 mm from the binding
edges**, and 5 mm from the outer edges. PrintNumeric: **20 mm gutter**, 15 mm outside.
Presence Graphique: ~20 mm left/right of the text block. Print O Clock: 5 mm technical
margin on the spine side of an A5 *dos carré collé* sheet — the most permissive figure
of all, and it is a *technical* margin, not a comfort margin.

So sources disagree, and the disagreement is real rather than rhetorical: **9.6 mm is
the enforceability floor, 15 mm is the smallest figure that every source in this set
would accept, 20 mm is what French offset shops recommend.** 15 mm is the only value
that is safe under all of them and is not at the edge of any one of them.

Your reading is right that a perfect-bound book sits flush to the spine and can run
tighter than a case-bound one — that is exactly why the floor is 9.6 mm rather than the
~20–25 mm a sewn binding needs. It is not zero: the leaves fan, the block is milled,
and text in the gutter is lost.

**Mirror margins: yes, mandatory.** Inside/outside must alternate. KDP: *"Select
Custom Margins … Select Mirror margins"*; the French Word instructions repeat it in
French. Typst does it natively with `margin: (inside: …, outside: …)`.

### Head, foot, fore-edge

**No, none of them has to clear the binding.** Only the gutter varies with the binding;
head, foot and fore-edge are identical on recto and verso.

Minimums, and they are trim-tolerance minimums, not binding ones:

| | no bleed | with bleed |
| --- | --- | --- |
| top, bottom, fore-edge | **6.4 mm** (0.25 in) | **9.6 mm** (0.375 in) |

Blurb adds the reason the numbers are not smaller: trim *fluctuates by up to 1/16 in
(1.6 mm)* on any edge, so critical content should stay **at least 1/4 in (6.35 mm)**
from trim. Presence Graphique and Printworld both state 5 mm as the absolute minimum
safe distance. KDP's own cover rule is 0.25 in from the *bleed* line, i.e. 0.375 in
from trim.

Two things at head and foot do need extra room that has nothing to do with binding:
running heads sit in the head margin, and the folio sits in the foot margin. Make the
foot deeper than the head.

**The one binding-related exception is the first and last interior page.** The glue
lands there. Pumbo: if the first or last interior page of a *livre broché* is to print
to the edge, keep a **5 mm white strip on its inside edge** because the cover glue
deposits there. Printworld: the adhesive zone is **7 mm** wide on the spine edge of the
first and last interior page, and elements running to that edge must overshoot
**2–3 mm** into it. CPI Books: pull the image area **4 mm out of the spine on the first
or last leaf, 2 mm on other pages**, wherever a spread crosses the spine.

### Bleed on interior pages

**Not required unless something runs off the edge — and if you use it, it goes on three
edges, never at the spine.** 3 mm.

- KDP: extend 0.125 in (**3.2 mm**) past trim at top, bottom and outer edges; page
  becomes trim width + 3.2 mm by trim height + 6.4 mm. And: *"Even if just one page in
  your interior requires bleed, then your entire file should be set up with bleed."*
- Blurb: inner bleed on the pages file is **0**; top, bottom and outer bleed take the
  spec-tool value. Same rule stated a third time in Blurb's Affinity instructions.
- Pumbo, Printworld, Print O Clock, CPI: **3 mm** (Printworld's floor is 2 mm).

Consequence worth knowing before you choose: with bleed, the required outside/head/foot
margin rises from 6.4 mm to 9.6 mm. On a 148 mm trim that is 6.4 mm of measure given
back for nothing if no art reaches the edge.

### The file — accepted vs preferred

**Accepted.** Anything reasonable that preflights: "Adobe PDF (Print)" at 1:1, embedded
fonts, CMYK (SM1); PDF/X-1a:2001 or PDF/X-3 or PDF/X-4 (Printworld); `pdfwrite` output
meeting ISO 15930-4 or -7 (Print O Clock). Crop marks are the one thing that splits the
industry in two:

- Print-on-demand shops **forbid** them. Blurb: *"Do not add crop marks, registration
  marks, or any other printer marks to your PDF. Blurb adds any required marks during
  production. Marks included in your file will appear in your printed book."*
- Traditional offset houses **ask** for them: crop marks offset 4 mm (CPI), 10 mm (SM1),
  with a 3 mm gap at intersections (Presence Graphique). These shops will also accept a
  bare PDF with a TrimBox and add the marks themselves — Printworld's proofing screen
  literally inserts them: *"des repères de coupe semblables à ceux du format de page
  commandé ont été insérés."*

**Preferred.** **PDF/X-4** — ISO 15930-7:2010, PDF 1.6. Printworld: *"PDF/X-1a,
PDF/X-3 ou de préférence PDF/X-4."* ISO/TC 130's own guidance for using print production
standards: *"artwork should preferably be delivered as PDF/X compliant to ISO 15930-7
or later."*

**What the difference actually is.** PDF/X-1a (ISO 15930-1:2001, PDF 1.3; or
15930-4:2003, PDF 1.4) permits only CMYK, greyscale and spot print elements — no RGB,
no Lab, no ICC-based colour spaces — and forbids transparency and layers. That is what
makes it "blind": it must print correctly with no colour correction by the receiver.
PDF/X-4 (PDF 1.6) lifts all of that: transparency, layers, JPEG2000, OpenType, 16-bit
images, and RGB/Lab/ICC colour spaces — but it *requires* the output-intent ICC profile
to be embedded. Both require fonts embedded and ban encryption, annotations and
JavaScript.

**Fonts: embed, never outline.** Every source in this set says so without exception
(Print O Clock, CPI, Printworld, Presence Graphique, the French *dos carré collé*
instruction sheet). One of them even says it explicitly against the alternative:
*"Toutes les polices doivent être intégrées au PDF. Évitez de les convertir en courbes"*
— "avoid converting them to outlines". Outlining also breaks text extraction and copy.

**Colour.** CMYK with an output intent. The profiles French and Benelux shops name:
**PSOcoated_v3.icc** for coated stock, **PSOuncoated_v3_FOGRA52.icc** for uncoated
(Printworld); **Coated FOGRA39** (Presence Graphique). The ISO table for a specific
printing condition is ISO 12647-2 (coated) / -3 (uncoated) offset lithography. Blurb
accepts CMYK *or* sRGB. Rich black only for large solids: Blurb's 60/50/50/100 for
large areas, 100 K for all body text and line art.

**Structure, every source agrees on all of it**: single pages, not imposed spreads;
**even page count**; page 1 is a recto; interior and cover as two separate PDFs
(Blurb also accepts one combined file, page 1 = front cover, last page = back cover).

### Text block vs cover

**The interior does not shift. The cover does, and it cannot be finalised until the
page count is.**

The interior is trimmed square, exactly 148 × 210, on both leaves of a spread — there
is no spine compensation in the interior file at all. The spine appears only in the
cover, as the width of the centre panel of a single cover-spread page.

Every shop says the same thing about *when*: Blurb, *"Create the cover last after your
final page count is known"* and *"Do not create your cover template from the plug-in
until you have the exact page count"*; KDP generates the cover template from the
uploaded interior's page count; Pumbo, CPI and Presence Graphique all produce a
cover template on request. Printworld states the reason outright: *"L'épaisseur du dos
peut varier et dépend du nombre de pages et du papier utilisé."*

In the file it is expressed as: one page, `(302 + S) × 216 mm`, laid out
back cover / spine / front cover with fold guides at `148` and `148 + S`. Allow for
fold placement error: PrintNumeric gives the binding machine **±1 mm** tolerance and
asks for **2 mm** clearance from each fold edge for spine type; Pumbo warns that a
**1–2 mm** discrepancy at the fold is always possible and can leave a visible band of
colour on the spine.

---

## 2. Practical defaults

A5 portrait *livre broché*, one PDF from Typst, handed to an unknown printer. Every
figure is stated in millimetres and is defensible against at least one French printer
and one international POD shop.

### Page geometry

| | mm | why this number |
| --- | --- | --- |
| Trim size | **148.0 × 210.0** | ISO 216 A5. Typst's `paper: "a5"` is exactly 148.0 × 210.0 mm. |
| Inside margin (gutter) | **15** | clears KDP's 12.7 mm up to 300 pages and equals the 15 mm French figure for *dos carré collé*. Stays valid to 300 pp without rework. |
| Outside margin (fore-edge) | **13** | clears the 9.6 mm with-bleed minimum and Blurb's 6.35 mm safe boundary, with room to spare. |
| Head margin | **15** | same. |
| Foot margin | **17** | deeper than the head, because the folio lives there. |
| **Text block** | **120 × 178** | 148 − 15 − 13 by 210 − 15 − 17. |

The 15 mm gutter buys 2.3 mm over the stricter KDP requirement while costing 2.3 mm of
measure against the 20 mm some French houses prefer — a good trade, because measure is
the scarce resource on a 148 mm trim and 20 mm would cut it to 113 mm.

### Mirror margins

Required. Typst:

```typ
#set page(
  "a5",
  binding: left,               // French is LTR; inside sits on the left of recto pages
  margin: (inside: 15mm, outside: 13mm, top: 15mm, bottom: 17mm),
  bleed: (top: 3mm, bottom: 3mm, outside: 3mm, inside: 0pt),
)
```

`bleed` on three edges, never at the spine — Blurb and KDP both require inner bleed to
be zero. With a non-zero bleed Typst writes a `TrimBox` into the PDF, which is what the
offset houses ask for. Result: **MediaBox 151 × 216 mm, TrimBox 148 × 210 mm**.

If the shop quotes the POD no-bleed spec instead, delete the `bleed` line: the page
becomes 148 × 210 exactly, and KDP's outside minimum drops back to 6.4 mm.

### What the text block gives you

120 mm = 340 pt. Against Typst's own guidance (45–75 characters) and ticket 05's target
of 65–75, and **estimated, not measured** — measure it in ticket 05, do not trust this:
EB Garamond averages roughly 0.46 em per character in French prose, giving about
**70 characters at 10.5 pt**, 67 at 11 pt, 74 at 10 pt. At 10.5/13.5 pt leading the
178 mm column holds about **37 lines**. One column at full width, no outside white
column — but that is ticket 05's call, and these numbers tell it what it can afford.

### Spine, and when to compute it

**S = final page count × 0.0572 mm** (KDP white-stock factor) as the working estimate;
recompute from the printer's own number before the cover is drawn.

| pages | S (white) | S (cream) |
| --- | --- | --- |
| 112 | 6.4 mm | 7.1 mm |
| 128 | 7.3 mm | 8.1 mm |
| 160 | 9.2 mm | 10.2 mm |

**No spine lettering, and no colour band that changes at the fold.** At 6–8 mm the
spine is at or under the 7 mm threshold PrintNumeric gives for a safe spine, and the
binding machine's ±1 mm tolerance makes a centred type visibly off-centre. Carry a
background colour *through* the fold instead — Pumbo's advice exactly: have the front
cover art continue across the spine and onto the back cover, because a colour that
stops at the fold will show a sliver at the join.

Cover file, once S is known: **one page, `(302 + S) × 216 mm`**, laid out
back cover (148) / spine (S) / front cover (148). Keep type ≥ 10 mm from trim on the
covers, ≥ 15 mm from each fold on the spine, and leave the spine ± 5 mm of its own
width blank on the *inside* of the cover if it is printed at all — that is the glue
area (Printworld: spine plus 5 mm each side stays white).

### First and last interior page

Keep an extra **5 mm** of white at the spine edge of the first and last interior page
if anything on them runs toward the edge, because the cover glue lands there. If a
full-bleed photograph is ever planned there, overshoot it **2–3 mm** into the adhesive
zone rather than stopping at the trim. For any spread that crosses the spine, keep
critical content 2 mm out of the spine — 4 mm on the first and last leaf.

### The PDF we hand over

Two files, because that is what every European and French shop wants and Blurb accepts:

1. **`interieur.pdf`** — all interior pages, single pages, 1:1, even page count,
   page 1 a recto. Fonts embedded as subsets (Typst does this automatically — 0.12.0
   added the improved subsetting).
2. **`couverture.pdf`** — the single cover-spread page at `(302 + S) × 216 mm`.

Both: **no crop marks, no slug, no printer marks.** TrimBox present. CMYK conversion
and output intent are the printer's job or a downstream Ghostscript pass — see the gap
below.

---

## 3. Sources

**Print shops**

- KDP, *Set Trim Size, Bleed, and Margins* — https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6
  — the full gutter-by-page-count table, 0.125 in bleed on three edges, no inner bleed,
  mirror margins, min page count by trim size.
- KDP (FR) — https://kdp.amazon.com/fr_FR/help/topic/GVBQ3CMEQW3W2VL6 — same table in
  French (*petit fond*), confirming the gutter figures survive translation.
- KDP, *Fix Paperback and Hardcover Formatting Issues* — https://kdp.amazon.com/help/topic/G201834260
  — mirror margins step-by-step; cover file must have bleed and no surrounding white.
- Blurb, *PDF to Book specifications and checklist* — https://support.blurb.com/hc/en-us/articles/207792946-PDF-to-Book-specifications-and-checklist
  — even page count, single pages not spreads, **no printer marks**, cover built last,
  100 K text, no spot colours.
- Blurb, *Understanding the Templates* — https://www.blurb.com/downloads/pdf_to_book/UnderstandTemplates.pdf
  — safe text boundary 1/4 in; trim fluctuates up to 1/16 in; softcover is 10 pt stock
  with overlaminate.
- Blurb, *Book dimensions* — https://www.blurb.com/book-dimensions — 1/4 in from trim,
  bleed 0.125 in.
- Blurb, *Affinity Publisher PDF files* — https://support.blurb.com/hc/en-us/articles/360044955872-Affinity-Publisher-PDF-files
  — **inner bleed must be 0**; the cover's bleed is uniform, the pages' is not.
- Pumbo, *Consignes d'envoi pour les graphistes* — https://www.pumbo.fr/aide/graphiste
  — French. 3 mm bleed, content 5 mm from the edge, **5 mm white strip at the inside
  edge of the first/last interior page of a *livre broché***, cover layout as one page,
  1–2 mm fold error, spine art should run through the fold.
- Printworld (BE), *Brochure avec reliure par encollage, couverture souple, A5* — https://www.printworld.com/be-fr/brochure-avec-reliure-par-encollage-a5-portrait.pdf
  — **PDF/X-1a, X-3, or preferably X-4**; PSOcoated_v3 / PSOuncoated_v3_FOGRA52;
  embed all fonts; bleed ≥ 2 mm; safe margin ≥ 5 mm; **7 mm adhesive zone** on the first
  and last interior page with 2–3 mm overshoot; **they insert the crop marks themselves**.
- Presence Graphique (FR), *Guide d'impression* — https://presence-graphique.fr/wp-content/uploads/2023/10/PG-Guide-dimpression.pdf
  — interior and cover as two PDFs; page (single) not plate; cover
  `2 × width + spine + 3 mm each side` by `height + 3 mm each side`; ~20 mm inside the
  text block; 10–15 mm head/foot on the cover; Coated FOGRA39; crop marks with 3 mm
  intersections.
- Print O Clock, *Spécifications techniques* — https://www.printoclock.com/technical-specs-html/63
  — **ISO 15930-4 (X-1a) or ISO 15930-7 (X-4)**; bleeds 3–5 mm; all fonts embedded;
  A5 *dos carré collé* technical margin 5 mm.
- CPI Books (UK), *Digital File Specification 2024* — https://www.cpi-print.co.uk/wp-content/uploads/2024/11/CPI-Books-UK-Digital-File-Specification-2024-v1.1.pdf
  — crop marks offset 4 mm; **TrimBox required on every page, identical on all pages**;
  minimum 3 mm bleed; **pull image area 4 mm out of the spine on the first/last leaf,
  2 mm on other pages**; spine type clearance scales with spine width.
- SM1 Print (UK), *PUR Books Guide* — https://sm1print.co.uk/wp-content/uploads/2024/01/PUR-Books-Guide.pdf
  — 3 mm bleed; crop marks offset 10 mm; *"Ideally: PDF/X-1a: 2001"*; cover exported as
  a **spread**, interior as **pages**.
- BPG-USA, *Digital File Submission* — https://www.bpg-usa.com/fileadmin/user_upload/File_Submission_Guidelines.pdf
  — flattened PDF/X-1a; crop marks 0.5 pt in registration colour; interior bleed 1/8 in.
- PrintNumeric (FR), *Mode d'emploi* — https://www.print-numeric.com/img/cms/PRINTNUMERIC-modedemploi.pdf
  — **15 mm outer, 20 mm gutter**; **no spine type and no colour break at the fold if the
  spine is under 7 mm**; binder ±1 mm tolerance; 2 mm from each fold.
- Vervante, *Perfect Bound Books* — https://store.vervante.com/download/PerfectBoundBooks.pdf
  — page-count bounds 35 sheets (70 pp) to 400 sheets (800 pp); crop marks and 0.125 in
  bleed required.
- Printing Partners, *Perfect Bound Spine Calculator* — https://www.printingpartners.net/perfect-bound-spine-calculator/
  — `S = (pages ÷ 2) × caliper`; caliper ≠ basis weight, with mill spec sheets; binder
  range 0.015–2.560 in; under 1/8 in reads better saddle-stitched; cover template =
  `(2 × trim width + spine + 0.125 in, trim height + 0.125 in)`.
- Welye (FR), *Guide des brochures* — https://welye.com/impression/guide-brochures/
  — 3 mm bleed; **15 mm from the binding edge**, 5 mm from outer edges; *dos carré
  collé* from 40 pages, multiple of 2.
- Print O Clock / NPI-style *dos carré collé* instruction sheet — https://cms.cloudinary.vpsvc.com/image/upload/v1773405005/Site%20Creative%20Media/NPIB-80904-Printinstructions-perfectBoundBooklets_fr-fr.pdf
  — 3 mm bleed; **content 15 mm from the binding edges**; **embed fonts, do not convert
  to outlines**; Fogra 39.
- Biddles, *Creating print ready PDFs from InDesign* — https://www.biddles.co.uk/creating-print-ready-pdfs-from-adobe-indesign/
  — the print-shop convention of **PDF/X-1a:2001 for digitally printed work, PDF/X-4:2008
  for offset**.

**Standards**

- ISO 15930-7:2010 (PDF/X-4, PDF/X-4p) — https://www.iso.org/standard/55843.html —
  PDF 1.6; allows transparency and optional content; the embedded output-intent ICC
  profile is what separates X-4 from X-4p.
- ISO 15930-1:2001 / 15930-4:2003 (PDF/X-1a) — https://www.iso.org/ics/37.100.99.html
  and the EVS preview of ISO 15930-4 — https://www.evs.ee/et/StandardDownload/DownloadPreview?language=EnglishLanguage&productId=59631
  — CMYK and spot only, no transparency, no prior knowledge of the receiver required.
- ISO/TC 130, *Guidelines for using print production standards* (Jan 2024) — https://committee.iso.org/files/live/sites/tc130/files/Resources/Guidelines%20for%20using%20print%20production%20standards%20v2%20Jan%202024.pdf
  — *"artwork should preferably be delivered as PDF/X compliant to ISO 15930-7 or
  later"*; the ISO 12647 part per process (‑2 coated, ‑3 uncoated offset).
- PDF Association, *Technical side and requirements of PDF/X* — https://pdfa.org/technical-side-and-requirements-of-pdfx/
  — the X-1a "no prior colour correction" rule and exactly which colour spaces each
  level permits.
- PDF Association, *PDF/X in a Nutshell* (PDF) — https://pdfa.org/wp-content/uploads/2017/05/PDFX-in-a-Nutshell.pdf
  — the conformance-level table and why printers still ask for X-1a.
- PDF Association, *ISO 15930 – PDF/X* — https://pdfa.org/resource/iso-15930-pdfx/ — the
  same table, as maintained by the association.
- Ghent Workgroup, *GWG on PDF/X-1a and -4* (v3, Jan 2024) — https://gwg.org/wp-content/uploads/2024/04/GWG-on-PDFX-1a-and-4-v3.pdf
  — what flattening a transparency actually costs; RIP capability as the deciding factor.
- Library of Congress, *PDF/X Format Family* — https://www.loc.gov/preservation/digital/formats/fdd/fdd000124.shtml
  — the version-by-version history, including why X-1a:2001 stuck.
- ISO 12830:2011 — https://www.iso.org/standard/51848.html — **the standard the ticket
  named**, and it is a paper-chemistry test, withdrawn in 2019 and replaced by
  ISO 12830:2019 (https://www.iso.org/standard/73535.html).

**Build**

- Typst, `page` element reference — https://typst.app/docs/reference/layout/page/ —
  `"a5"` is 148.0 × 210.0 mm; `margin` accepts `inside`/`outside`; `bleed` accepts
  per-side values and *"In PDF export, if the bleed is non-zero, a TrimBox is defined
  for the page"*; `binding` left/right.
- Typst, *Page Setup Guide* — https://typst.app/docs/guides/page-setup/ — inside/outside
  margins, and the 45–75 character guidance.
- Typst 0.12.0 changelog — https://typst.app/docs/changelog/0.12.0/ — `--pdf-standard
  a-2b`; *"Added initial support for PDF/A. For now, only the PDF/A-2b profile is
  supported"*; improved font subsetting.

---

## 4. Confidence and gaps

**High confidence** — margin minimums, bleed amounts, mirror-margin requirement,
page-count bounds, PDF/X level definitions, the no-marks/no-spreads/even-count rules.
These are printed in printer spec sheets and ISO abstracts, and where several printers
agree they agree exactly, to the millimetre.

**Deliberately unresolved: the inside margin.** Nine sources, four numbers (5, 9.6, 15,
20 mm). I have recommended 15 mm because it is the smallest value no source in this set
would reject, but I could not find *why* any of them chose their figure — whether 20 mm
is a comfort rule or a hard reject is not stated anywhere, and the difference matters:
20 mm costs 5 mm of measure, and on a 148 mm trim that is the difference between a
120 mm measure and a 115 mm one. Worth one email to a French shop before ticket 05
locks the type size.

**Not determined: what "A5" means to the printer.** ISO 216 A5 is 148 × 210 mm and
Typst's `a5` matches it, but PrintNumeric's own mode d'emploi gives A5 as
**148.5 × 210 mm**, and the A5 spreads in that same instruction sheet give a bleed
version of 154.5 × 216 mm. Half a millimetre is a different sheet size at the mill.
Ask, or state 148.0 explicitly in the order.

**Not determined: the actual spine caliper of French trade stock.** Every published
per-page factor I found (KDP's four) is from an American POD platform. No French or
Benelux printer publishes one; they all publish a template generator and ask you to
take the spine from *them*. The 0.0572 mm/page used in the tables above is a plausible
substitute for planning only. **The cover cannot be finalised without the printer's
number** — this is not a gap I can close, only defer to whoever is chosen.

**Not determined: whether Typst can produce a conformant PDF/X-4 at all.** Typst 0.12.0
added `--pdf-standard a-2b` and the 0.12.0 changelog says only PDF/A-2b is supported;
there is no PDF/X option anywhere in the reference documentation, and no CMYK or
output-intent control either. So the realistic pipeline is: Typst writes an RGB PDF
with fonts subsetted, embedded, a TrimBox and no marks, and **the printer or a
Ghostscript pass** applies the output intent. I did not verify Ghostscript's current
`pdfwrite` PDF/X behaviour against a current shop's requirement — that is a build
decision for ticket 02, not a research finding.

**Not determined: the glue allowance.** Whether the printer adds milling or adhesive
allowance to the measured block before printing the cover spine, or uses the measured
block as-is. Printing Partners says it adds none; Lulu's formula adds 0.06 in to
`(pages ÷ 444)`. These are not reconcilable without asking a shop.

**Not investigated: print-run economics and whether a French offset shop is even the
right destination** for a family book of this length. The map puts choosing a printer
out of scope, and so did I — but note that every French source above is an *offset*
shop's sheet, and the PDF/X-4 / Fogra-39 / PSOcoated_v3 advice assumes coated offset
stock. A short-run *numérique* shop will ask for different things, and which one this
becomes changes the file.

**Not investigated:** whether the head and foot must clear the binding in any sense
beyond trim tolerance. I found no source claiming they must, and Blurb's template
applies a uniform 1/4 in safe boundary on every edge including the binding edge, which
implies the binding edge is treated like any other edge plus the gutter. If a French
shop turns out to want the head cleared for the *mors* (spine shoulder) — Pumbo
mentions *le milieu du mors est situé à 8 mm du dos* for bound books — that is a
hardcover figure and should not apply to a *livre broché*, but it is worth one
confirming sentence.

**Not estimated: the book's final page count.** The spine tables above are keyed to
page count because that is what the geometry depends on; estimating the count here
would be guesswork that the build settles. The margins recommended above are chosen to
stay valid for anything up to **300 pages**, which is a wide enough band that the
rebuild loop is unlikely to be needed.
