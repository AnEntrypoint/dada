# Critic: Evidence (Cairo, visualization truth) — max3 R8 WHOLE

Basis: runs/dada-gh-pages-max3/evidence-r8.md audited against the handed r8-*.png rasters (my own PIL convert-RGB full-resolution recount, no resize, 1280x800 / 375x812), web/style.css bytes/gzip/braces, and tools/measure.py probes (geometry at delay 2500 with folds 800/812; cross preset at delay 1200, repeated, including a fresh-profile run and a 58%-only copy under --web).

## R8 Andon F1 — cross total=1 @1280 and the 58% rejection rationale do not reproduce

Severity: Andon (falsehood in the printed evidence). Claimed: cross home total=1 @1280 and total=1 @375 at 65% width (delay 1200), with the calibration note that 58% gave total=10 @1280 and was rejected for that reason.

Mine on the handed web/ as it stands (style.css unchanged during audit, 42,007 B):
- @1280, 65%, delay 1200, fold 800: total=10 — repeated 9 times (including delay 2500 x2, --h 800, and a fresh Chromium profile via --user-data-dir), all total=10. Violations (stable across the warm runs): headline u=0 ratio 1.24, headline u=0.025 ratio 1.12, description u=0.175 ratio 1.11, detail u=0.3 ratio 1.24, detail u=0.325/0.35/0.375/0.45/0.475/0.525 ratio 1.11. Without --fold (3000px iframe): total=7, also not 1.
- @375, 65%, delay 1200: total=1 — reproduced twice (cta u=0.425 ratio 1.55). This half of the claim is exact.
- 58% copy (only change: appended `.hero .hero-art img{width:65%}` -> `width:58%}` on a /tmp copy measured with --web; computed img width 504.5px confirms the swap applied): total=10 @1280 in 3 runs (2x delay 1200/fold 800, 1x delay 2500), violations headline x2 + description x1 + detail x7. So the "58% gave 10" half reproduces, but the contrast the evidence draws collapses: 58% and the shipped 65% both measure total=10 @1280, so 58% was not measurably worse and its rejection rationale is false as printed.

Disclosure of an anomaly in my own runs: my first two cross invocations this session (1280+375 together, then the first 58% copy run) returned total=1 @1280 with description/detail crossed=0. Every subsequent run (9x @1280 at 65%, 3x at 58%, across delays 1200/2500, folds 800/812/default, default and fresh profiles) returned total=10 @1280 (7 without fold). Total=1 @1280 is therefore not a stable property of the handed file at 65% — at best it was an artefact of an early cold state — and cannot be printed as the measured cross result discharging the Trout R7 condition. The @375 total=1 is stable and exact.

No other Andon. Everything else handed to me reproduces exactly (below).

## Verified true (my measurements)

Palette FULL-RES integer-mean ((r+g+b)//3; paper m>230, dark m<80, red literal r>150/g<110/b<90), mine vs claimed (paper/red/dark %):
- home-1280: mine 51.85/1.84/5.03 vs claimed 51.85/1.84/5.03 (530,899 / 18,885 / 51,520 px of 1,024,000) — exact
- home-375: mine 85.59/1.03/3.32 vs claimed 85.59/1.03/3.32 (260,636 / 3,144 / 10,122 px of 304,500) — exact
- range-1280: mine 12.99/0.66/3.82 vs claimed 12.99/0.66/3.82 (133,016 / 6,709 / 39,148 px) — exact
- range-375: mine 10.12/1.03/4.29 vs claimed 10.12/1.03/4.29 (30,807 / 3,130 / 13,065 px) — exact
- what-1280: mine 27.82/0.22/66.85 vs claimed 27.82/0.22/66.85 (284,835 / 2,254 / 684,586 px) — exact
- install-1280: mine 12.62/0.18/80.86 vs claimed 12.62/0.18/80.86 (129,254 / 1,834 / 828,012 px) — exact

Bytes: web/style.css 42,007 B raw, 8,584 B via system gzip -c, 796 brace pairs (796 open / 796 close) — exact as claimed.

Geometry (delay 2500):
- Caption (.hero-art figcaption) bottom @1280, fold 800: mine 592.9 vs claimed 592.9 on this capture — exact (207.1px clear of the 800 fold; computed img width 565.4px at the shipped 65%).
- Install pre (.install-steps pre) bottom @375, fold 812: mine top 728.7, bottom 787.8 vs claimed 787.8 (24.2px clear of 812) — exact.
- M52 install facts on the live page @375: H1 text "Install DADA for this kind of work.", title "DADA: Critics who push back. Install", slogan element is a <p class="install-slogan"> reading "Bring your own ambition." (non-H1, as claimed); og:title in source matches the title string.

Cascade check: the appended `@media(min-width:1001px){.hero .hero-art img{width:65%}}` sits at char 40,503 of 42,007, after the earlier 72% rule (char 39,023) and with higher specificity (.hero .hero-art img over .hero-art img), and no later min-width:1001 width rule overrides it — the shipped 65% is the effective width, as claimed.

## Notes (no objection)

Note 1: The 58% probe was authors'. I reproduced it independently on a copy (total=10, above) — the number itself is right; only its use as a contrast against a total=1 at 65% fails, because 65% also measures 10.

Note 2: Cross @1280 is state-sensitive in a way the evidence does not state: two early cold runs in this session returned total=1 with crossed=0 on description/detail, after which the result pinned at total=10 across delays, folds and a fresh profile. If the author re-runs and still gets 1, the discriminating state (what differed in those first runs) needs naming in the evidence; as printed, "total=1 @1280" is not reproducible by a fresh auditor on the handed file.

## Verdict: OBJECT

OBJECT. Palette series (all six exact), bytes 42,007 / 8,584 / 796, caption 592.9 @1280, install pre bottom 787.8 @375, and cross total=1 @375 all reproduce exactly. But the load-bearing cross claim total=1 @1280 at 65% does not: mine is total=10 @1280 (9 repeats, delays 1200/2500, fresh profile included; 7 without fold), and the 58% copy also measures total=10, so the printed calibration rationale for rejecting 58% and shipping 65% is false. Correct the cross figures/calibration note in evidence-r8 (or name the state that yields 1 and show it reproduces) before this round can pass on evidence.
