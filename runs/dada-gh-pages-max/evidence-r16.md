# Evidence max-R16 (resume: rendered re-verification of M22/M23) — Arnheim + Debord

Chromium works again in this environment (shim refusal lifted; measure.py
returned the page title). tools/measure.py cross preset now also scores
.hero-detail (word list gained ['.hero-detail','detail'], null-guarded) and
extract() surfaces chrome path + stderr tail on load failure (unit-verified).

## Folds, settled (reduced motion, fold.js) — M23 state rendered
- 1001x800: img w524 bottom 731; caption bottom = summary bottom = 750 (datum exact);
  caption box w663; hero bottom 870.
- 1100: img w577 bottom 704; caption = summary = 723; hero 843.
- 1280: img w672 bottom 708; caption = summary = 728; hero 848.
- 375x812: img x60 w241 bottom 723; caption bottom 779 (33px above fold); hero 854.
Desktop caption is one line (h19 in box terms: caption bottom - img bottom = 20px
at 1280/1100, 19px at 1001 incl. margins) at every width incl. 1001 — the
extrapolated width from max-R15 F2 is now measured: 663px box, datum exact.

## Cross preset (motion on, 41 steps) — six scored words present on this page
description, detail, chip, cta, headline, caption. (The preset WORDS list also
names .hero-bottom strip#1/strip#2, which match nothing on the current page and
are filtered out — corrected per Debord max-R16 F2.)
- total 0 at 375/390/1001/1100/1440.
- detail: firstVisible 0.425 at 375/390, 0.175 at 1001/1100/1440; visBad 0 at all
  widths (crossed px while invisible at phones: 57,312 / 91,656 — held, not read).

## Other presets at final state
- contrast n=0 at 1440/390; overflow past [] at 1440/390; state hidden:0 at 390.
- check_floor.py PASS 12/12 at 360/390/430.
- Screenshots: fold-1280-r16.png, fold-375-r16.png (settled, reduced motion).

## Your max-R15 requested changes
- Arnheim: re-run fold at 1001/1100/1280/375, confirm caption one line + datum;
  include hero-detail in motion cross or plate it. -> Done above (fold + cross).
- Debord: re-run final state in working Chromium, publish rendered deltas;
  measure caption line-break rendered at 1001/1100/1280. -> Done above.
Excerpt figure unchanged: caption bottom still 779 at 375 (33px printed on page).
