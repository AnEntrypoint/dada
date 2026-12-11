# Critic: Evidence (Cairo, visualization truth) — max3 R7 WHOLE

Basis: runs/dada-gh-pages-max3/evidence-r7.md audited against the handed r6-*.png rasters (my own PIL convert-RGB full-resolution recount, no resize, 1280x800 / 375x812 as assumed), web/style.css bytes/gzip/braces, tools/measure.py (--delay 2500, --fold 812) geometry probes at 375, and a contrast-preset run on what/index.html under the fixed selector.

## R6 Andon F1 — discharged

R6 OBJECT was: the printed paper percentages reproduced only under the unstated integer-truncated mean ((r+g+b)//3>230), falsifying "reproduces exactly" under the printed literal mean>230. R7 evidence now states the definition exactly — integer-truncated mean m=(r+g+b)//3, paper m>230, dark m<80, red literal channels r>150 and g<110 and b<90 — AND gives the literal float-mean paper series alongside. I reproduced both series independently on the handed r6-*.png files:

Integer-truncated series (paper/red/dark %, mine vs claimed):
- home-1280: mine 51.77/2.16/5.65 vs claimed 51.77/2.16/5.65 (530,161 / 22,165 / 57,857 px of 1,024,000) — exact
- home-375: mine 85.59/1.03/3.32 vs claimed 85.59/1.03/3.32 (260,636 / 3,144 / 10,122 px of 304,500) — exact
- range-1280: mine 12.99/0.66/3.82 vs claimed 12.99/0.66/3.82 (133,016 / 6,709 / 39,148 px) — exact
- range-375: mine 10.12/1.03/4.29 vs claimed 10.12/1.03/4.29 (30,807 / 3,130 / 13,065 px) — exact
- what-1280: mine 27.82/0.22/66.85 vs claimed 27.82/0.22/66.85 (284,835 / 2,254 / 684,586 px) — exact
- install-1280: mine 12.48/0.16/81.53 vs claimed 12.48/0.16/81.53 (127,808 / 1,667 / 834,874 px) — exact

Literal float-mean paper series (mine vs claimed, paper %):
- home-1280: mine 55.40 vs claimed 55.40 (567,335 px; gap band r+g+b=691-692 = 37,174 px, as in R6)
- home-375: mine 86.19 vs claimed 86.19 (262,463 px; gap 1,827 px)
- range-1280: mine 13.80 vs claimed 13.80 (141,274 px; gap 8,258 px)
- range-375: mine 10.81 vs claimed 10.81 (32,918 px; gap 2,111 px)
- what-1280: mine 27.85 vs claimed 27.85 (285,186 px; gap 351 px)
- install-1280: mine 12.48 vs claimed 12.48 (127,842 px; gap 34 px — rounds to the same 12.48 at 2dp, so the two series coincide in print on this file only)

Red/dark identical under both definitions, as claimed: red is channel-literal in both, and dark gap band (r+g+b=240-241) contains 0 px on all six files, so integer and float dark counts are identical (verified: gapDarkPx=0 everywhere). Under either stated definition every printed value now reproduces exactly. No Andon: the R6 falsehood was the unstated definition; R7 states both definitions and both series, and both check out.

## Verified true (my measurements)

Bytes: web/style.css 41,286 B raw, 8,496 B via system gzip -c, 783 brace pairs (783 open / 783 close) — exact as claimed.

Geometry spot-checks (--delay 2500, fold 812, @375):
- install pre (install/index.html): mine top 730.1, bottom 789.3 vs claimed bottom 789.27 (22.7px clear of the 812px fold) — exact.
- hero-detail (index.html): mine top 838.03 vs claimed 838.03 (26.0px below fold) — exact.

Tooling fix: tools/measure.py contrast preset selector now includes b (querySelectorAll list gains `b`; git diff shows the single-token addition). Evidence correctly flags that R4-onward "n=0" claims did not cover <b> — a provenance caveat now discharged, not a live falsehood. My contrast-preset run on what/index.html (the page carrying the fragment <b> relation words) now returns n=0, fails=[] at both 1280 and 375 under the fixed selector, and the cited computed pair #b83220 on #f2efe6 = 5.20:1 reproduces by WCAG luminance calculation (mine 5.20:1).

## Notes (no objection)

Note 1: On install-1280 the float and integer paper series print identically (12.48) despite a real 34px gap band; the evidence stating both series remains the right practice — the coincidence is a rounding artefact of that one file, disclosed by the counts above.

## Verdict: PASS

PASS. Both paper series reproduce exactly from the handed r6-*.png files under their stated definitions (integer-truncated as primary, literal float as Cairo's R6 recount), red/dark reproduce exactly and are definition-invariant on these files, bytes 41,286 / 8,496 / 783 are exact, both geometry spot-checks (install pre bottom 789.3 @375; hero-detail top 838.03 @375) reproduce exactly, and the measure.py <b> selector fix is in place with the fragment contrast (5.20:1, preset n=0 on what at both widths) verified. The R6 Andon is discharged with an evidence-text correction only; no site change required.
