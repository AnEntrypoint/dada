# Evidence max-R13 (WHOLE, after M17-M21) — final state, Step 2g re-measure

Procedures: staged copy of web/ via tools/measure.py; folds settled under
CHROME_ARGS=--force-prefers-reduced-motion; cross with motion on. Client widths:
360 at 375, 1265 at 1280, 1085 at 1100. Screenshots: fold-1280-max.png, fold-375-max.png.

## First screens (settled)
- 1280x800: img x575 w672 bottom 708 right 1248; caption bottom = summary bottom = 728
  (shared datum, exact); hero bottom 848 (navy band wholly below fold); h1 73.728px
  (step*.9 after M21; was step*.82, h1 height 191->210px); CTA bottom 598 (in fold);
  detail bottom 691 (in fold).
- 1100: img w577 bottom 704; caption = summary = 723; hero 843.
- 375x812: img x60 w241 bottom 723 right 300; caption bottom 779 = 33px above fold;
  hero bottom 854 (band below fold); summary bottom 550.
- Slots vs sizes string (64vw<=420 / 65vw<=650 / 89vw<=1000 / 53vw): 241/375=64.3%,
  672/1280=52.5%, 577/1100=52.5% — sizes unchanged and still true.

## M17 phone asset (measured delta, process_asset.py)
Cream opaque pixels (lum>200, sat<45; 372,268 px): mean RGB before [237.6,223.7,206.6],
after [198.8,185.0,166.7]. Relative luminance vs hero ground #f2efe6 (0.8632):
before 0.7576 (WCAG ratio 1.13:1), after 0.4958 (WCAG ratio 1.67:1). Interior edges inked (76,849 px);
baked shadow alpha*0.42 blurred, offset (10,14) at full res. Phone sources only
(media<=650px): v3-phone-720 avif 29K/webp 54K, v3-phone-1080 avif 63K/webp 116K.
Desktop asset untouched.

## Presets at final state
- check_floor.py PASS 12/12 at 360/390/430.
- cross total 0 at 375/390/1100/1440 (41 steps, motion on). Caveat: the preset's word
  list is description/chip/cta/headline/caption; hero-detail is not scored by it.
  hero-detail carries the description's own beats (beat40 <=1000px, beat 1001-1699px).
- contrast preset n=0 at 1440/390; overflow past [] at 1440/390; state hidden:0 at 390.

## Printed figures re-derived at final state
- 52 critic seats (52 crit_*.md in skills/dada/seats/); 50 distinct authorities.
- 12 canon works (12 :::canon nodes in anchor-graph.md).
- 26 mark-link anchors, 16 node-id anchors in web/index.html (unchanged counts);
  figcaption now 2 anchors total (1 desktop + 1 phone, one visible per width).
- "33px above the fold": 812-779, settled reduced-motion at 375x812 (printed on page
  with datum, tool and arithmetic in the excerpt itself).
- Graph-art tint contrast (paper #f2efe6 / small #d8dfed on tinted navy grounds):
  rules 8.99/7.73, break 8.94/7.68, welcome 8.89/7.64, lens 8.82/7.58 (WCAG ratio).
- Red-deep CTA text #f2efe6 on #b83220: red-deep/paper pair 5.20:1 (computed).

## Cluster key for M20 (graph-art boxes in order)
Kandinsky RULES, Dondis RULES, Samara BREAK, Müller-Brockmann RULES, Loewy WELCOME,
Samara BREAK, Tanizaki LENSES, Müller-Brockmann RULES, Escobar LENSES, Samara BREAK.
Bar colours are the anchor-graph classDef stroke colours; legend prints the key.

## Frozen affordance checklist audit (self-measure; seats re-judge)
1. One filled hero action: hero-cta filled red-deep; masthead pill outline at all widths.
2. Every clickable underlined or filled: node-id now underlined at rest; wordmark exempt (recorded).
3. Caption one link per width-class, destination named (Panel R1 objection).
4. Figures carry basis: excerpt prints datum/tool/arithmetic; 2g figures above in this file.
