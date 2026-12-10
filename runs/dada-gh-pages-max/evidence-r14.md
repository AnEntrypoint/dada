# Evidence max-R14 (verification of M22) — browser blocked, source-verified deltas

BLOCKER (environment, not the page): headless Chromium now refuses to launch.
Shim output (Dec 10 14:32): "chromium REFUSED: no open-source Chromium installed;
Google Chrome is not allowed" and "gpu-chrome REFUSED: ... use an open-source
Chromium". Browser extension (gm.Browser) did not answer. All R13 figures below
were browser-measured before the shim change (14:25 screenshots exist).
M22 introduces no new printed figures; its deltas are verified by source
inspection here. Seats: OBJECT if you judge browser-unverified unacceptable.

## M22 changes since R13 (source-verified)
1. web/style.css EOF: .artifact-note a{text-decoration:underline;text-underline-offset:3px}
   and footer>a:last-child{text-decoration:underline;text-underline-offset:3px}.
   Specificity beats base a{text-decoration:none}; no later rule overrides.
2. web/index.html figcaption desktop label now "...SEE THE PANEL R1 OBJECTION ↗"
   (was SEE THE OBJECTION). Same span/font/href. Text 86 chars mono 12px (~7.2px/char
   = ~619px) vs measured figcaption widths 851px@1280 / 730px@1100 — one line holds.
3. evidence-r13 ratio corrected to WCAG form: cream-vs-ground 1.13:1 -> 1.67:1
   ((L+0.05) ratios; L ground 0.8632, cream 0.7576 -> 0.4958). Cairo max-R13 F1.
4. Cross claim restated scoped wherever cited: total:0 over the preset's five
   scored words (description/chip/cta/headline/caption, 41 steps, motion on);
   hero-detail unscored by the preset, carries description's beats in CSS
   (beat40 <=1000px appended, beat 1001-1699px appended). Cairo max-R13 F2.

## Unchanged since R13 browser measures
Folds/datum (728@1280, 723@1100, caption 779@375), cross scoped claim above,
contrast n=0, overflow [], floor PASS 12/12, state hidden:0, counts 52/50/12,
26 mark-links, 16 node-ids, excerpt 33px basis text.
