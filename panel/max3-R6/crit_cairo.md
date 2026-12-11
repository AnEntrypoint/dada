# Critic: Evidence (Cairo, visualization truth) — max3 R6 WHOLE

Basis: runs/dada-gh-pages-max3/evidence-r6.md audited against the handed r6-*.png rasters (my own PIL convert-RGB full-resolution recount, no resize, thresholds as printed: paper mean>230, red r>150/g<110/b<90, dark mean<80, mean = (r+g+b)/3), web/style.css bytes/gzip/braces, and my own tools/measure.py probe (--delay 2500, --fold 812, --web web --page install/index.html) for one geometry figure.

## Andon F1 — R6 palette paper values do not reproduce under the printed threshold; "reproduces exactly" is false as written
Claim: evidence-r6 restates the palette as FULL-RES classification on the handed r6-*.png (no resize; paper mean>230, red r>150&g<110&b<90, dark mean<80) and asserts "Any recount with these thresholds on these files reproduces them exactly".
Measured (my full-res recount, literal mean>230, paper/red/dark %):
- home-1280: mine 55.40/2.16/5.65 vs claimed 51.77/2.16/5.65 (paper +3.63pp)
- home-375: mine 86.19/1.03/3.32 vs claimed 85.59/1.03/3.32 (paper +0.60pp)
- range-1280: mine 13.80/0.66/3.82 vs claimed 12.99/0.66/3.82 (paper +0.81pp)
- range-375: mine 10.81/1.03/4.29 vs claimed 10.12/1.03/4.29 (paper +0.69pp)
- what-1280: mine 27.85/0.22/66.85 vs claimed 27.82/0.22/66.85 (paper +0.03pp)
- install-1280: mine 12.48/0.16/81.53 vs claimed 12.48/0.16/81.53 (exact)
Red and dark reproduce exactly on all six files (12/12 values), and the rasters are 1280x800 / 375x812 as assumed — so the files and the full-res/no-resize provenance are right, and this is not the R5 failure (wrong source pixels). The divergence is confined to the paper boundary: the claimed paper counts are exactly the integer-truncated-mean counts, (r+g+b)//3>230 (equivalently r+g+b>=693), on every file (home-1280 530,161 px = 51.77%; home-375 260,636 = 85.59%; range-1280 133,016 = 12.99%; range-375 30,807 = 10.12%; what-1280 284,835 = 27.82%; install-1280 127,808 = 12.48%). The pixels in the gap (r+g+b = 691 or 692, mean 230.33-230.67) number 37,174 / 1,827 / 8,258 / 2,111 / 351 / 34 respectively — that band alone is the whole discrepancy. As printed ("mean>230" + "reproduces exactly (no resampling ambiguity)"), a reader applying the ordinary arithmetic mean gets different paper percentages on five of six files, up to 3.63pp, so the exact-reproduction claim does not hold under its own stated definition.
Correction demanded (evidence-text only, no site change): either (a) amend the printed definition to the integer mean actually used — paper (r+g+b)//3>230, i.e. r+g+b>=693 (mean>=231) — under which all 18 claimed values reproduce exactly, or (b) keep literal mean>230 and replace the six paper values with 55.40 / 86.19 / 13.80 / 10.81 / 27.85 / 12.48. Graded Andon because the sentence asserts exact reproduction under the stated thresholds and that assertion is falsified on the handed files, though the underlying counts are a genuine recount of those files under the truncated-mean convention and no site conclusion rests on the paper percentages.

## Verified true (my measurements)
Bytes: web/style.css 41,286 B raw, 8,496 B via system gzip -c, 783 brace pairs (783 open / 783 close) — exact as claimed.
Geometry spot-check: install pre @375 (--delay 2500, fold 812) top 730.1, bottom 789.3 — mine 789.3, exactly the claimed 789.3 (22.7px clear of the 812px fold).
Red/dark palette: all twelve red and dark percentages reproduce exactly under the printed thresholds at full resolution (listed in F1).
R5 provenance correction otherwise holds: the R6 values are recounts of the handed r6-*.png files (full-res, no resize), not of an unnamed capture — under the integer-mean convention every claimed value matches to 0.01pp.

## Verdict: OBJECT
OBJECT on Andon F1 only: the printed R6 paper percentages reproduce on the handed r6 files only with an unstated integer-truncated mean ((r+g+b)//3>230); under the printed literal mean>230 they are wrong on five of six files (up to +3.63pp on home-1280), falsifying the "reproduces exactly" claim as written. Bytes (41,286 / 8,496 / 783), the install-pre geometry spot-check (789.3 @375), and all red/dark values reproduce exactly. Fix the paper definition or the paper values in evidence text and this passes with no site change.
