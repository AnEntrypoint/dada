# Evidence final — DADA GitHub Pages, Step 2g re-measure at final state (after M16)

Procedures: folds settled under CHROME_ARGS=--force-prefers-reduced-motion (sink off), staged copy of
web/, local headless Chromium, one run per width; cross/overflow/contrast presets with motion on.
Slot percentages are of nominal iframe width; client widths after the 15px scrollbar: 360 at 375, 1265 at 1280.

## First screens (settled, reduced motion)
- 1280x800: img x575 y264 w672 bottom 664 right 1248 (52.5% of nominal 1280); caption bottom 683 =
  summary bottom 683 (shared datum); hero bottom 803 — navy band wholly below the fold.
- 1100: img x493 w577 bottom 662 right 1070; caption = summary = 681; hero 801.
- 375x812: img x60 w241 bottom 699 right 300 (64.2% of nominal 375; margins 60/59 of 360 client);
  caption bottom 755 = 57px above fold; hero bottom 830 — band wholly below fold.

## Presets at final state
- check_floor.py PASS 12/12 at 360/390/430 (Mobile Floor).
- cross total 0 at 375/390/1100/1440 (motion on; sculpture pixels composited under words at 41 steps).
- overflow past [] at 1440/390. contrast preset n=0 at 1440/390.

## Printed figures, re-derived
- 52 critic seats: 52 crit_*.md files in skills/dada/seats/ (54 .md minus README.md and witnesses.md).
- 50 authorities: distinct `authority:` values across those 52 seat files.
- 12 canon works: 12 `:::canon` nodes in skills/dada/references/anchor-graph.md.
- 26 mark-links and 16 node-id links in web/index.html, each resolving to its named authority line.
- Text contrast pairs (WCAG ratio, computed from palette tokens): ink/paper 15.33, muted/paper 6.85,
  red-deep/paper 5.20, paper/band 15.41, excerpt tint #d5ccbb on band 11.12, red/paper 3.48 (large text only).
- "57px above the fold" (excerpt): 812 − 755 = 57, settled reduced-motion measure at 375x812 above.
