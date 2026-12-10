# Evidence R12 (premortem) — DADA GitHub Pages at M16 state, inherited artifact

Procedures: staged copy of web/ via tools/measure.py; folds settled under
CHROME_ARGS=--force-prefers-reduced-motion; check_floor.py --web web.
Slot percentages are of nominal iframe width; client widths: 360 at 375, 1265 at 1280.

## Baseline reproduced this round (M16 state, git clean)
- check_floor.py PASS 12/12 at 360/390/430.
- overflow past [] at 1440/390; contrast preset n=0 at 1440/390.
- 375 fold (settled): caption bottom 755 (57px above 812 fold), hero bottom 830,
  summary bottom 526, h1 y138 h106, description y270 h173. Matches evidence-final.md.
- 1280 fold (settled, evidence-final.md): img x575 w672 bottom 664 right 1248;
  caption bottom = summary bottom = 683 (shared datum); hero bottom 803.

## Inherited open objections (panel/R11/, carry-forward items 1-3)
- Arnheim F2 OBJECT: phone cream fronts (w241) near page ground; CSS filters exhausted.
- Arnheim F3: artwork-internal red/tape thrusts die at picture right edge. OVERRULED last run.
- Krug F4-F8 OBJECT: two desktop caption links to one file; no dominant hero action;
  five-plus underlined choices compete; phone caption label names no destination;
  ~45-word lede precedes the action. F1-F3 PASS (five-second ID, underlines verified).
- Debord F1 OBJECT (overruled last run: Landing First Screen Rule); F3/F5 premise:
  "(settled measure)" basis and slot rounding not printed on the page.
- Cairo PASS: every figure reproduced exactly at R11.

## Asset facts
- web/assets/make-break-remake-v2.png 1536x1024 RGBA, 2.5MB (fallback/og only);
  opaque pixels at 256px sample: cream 9891, dark 9736, red 4531 of 65536.
- Served candidates: avif 720w 36K, 1080w 78K, 1536w 136K; webp 58K/124K/210K.
- Hero ground: linear #f7f4ee -> #eee9dc (cream); sculpture cream fronts near ground.

## Frozen affordance checklist (closing the R5-R11 oscillation, carry-forward amendment 1)
1. Exactly one filled dominant action in the hero (the CTA); masthead pill demoted.
2. Every clickable is underlined or filled-button styled; nothing disguised.
3. Desktop caption is ONE link; phone caption names its destination in plain words.
4. Printed figures carry their basis on the page or in the linked evidence file.
Seats audit against this checklist; new affordance demands need a measured defect.

## Planned moves (Decision Records M17-M21 in DESIGN-LOG.md)
- M17 phone asset re-render (interior value separation + baked shadow, phone sources only)
- M18 hero action frame swap (filled CTA after short lede; stop-condition detail below it;
  one caption link; de-emphasised in-text link kept traceable)
- M19 excerpt basis printed on page (reduced-motion settled, final margin figure)
- M20 graph-art cluster programme (box tint/bar = source-graph cluster) + h1 type voices
- M21 S4 push: desktop h1 scale up, datum re-met, cross/fold re-measured
