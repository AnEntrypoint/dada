### Panel, WHOLE, max-R19c (artifact examined: https://anentrypoint.github.io/dada/ at 7fb286d)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Usability (Krug) | Don't Make Me Think: five-second test, next action visible, needless words | CTA inside both folds (375: 351 to 395; 1280: 437 to 481). .hero-detail 654 to 701 at 375 (was 880). Phone caption still "Panel R16 verdict" (index.html:51). Summary separators float at 375 (dot rect top 718 against text line 730). | OBJECT | index.html:51 phone span reworded to match the desktop span; .hero-summary separators kept with the link they follow at phone widths |

Findings:
F1 [claim] Five-second test passes. H1 at 113 to 195 and the CTA sit above the fold at 375x812, 390x844, 900x800, 1001x800 and 1280x800 (fold.js, reduced motion). Cross total 0 at 375, 390, 900, 1001.
F2 [defect] index.html:51, span.cap-mobile (display block at 375, none at 1280): "Illustration, not a run record. Panel R16 verdict ↗". The desktop span was reworded; the phone span was not. Visible in r19c-375.png.
F3 [defect] .hero-summary at 375 and 390 wraps the "·" separators onto their own lines: dot rect top 718 against "Five outputs" at 730, and 770 against "52 seats arguing from books" at 782. In r19c-375.png they read as stray dots (about x 138, y 722 and x 257, y 777).
F4 [claim] index.html:48 still says "52 seats arguing from books". "Seats" is DADA's term and is not decoded by the visitor. Not a fold failure, so not an objection on its own.

Previous requested changes:
- Reword summary jargon at index.html:48 and :51: NOT MET. Desktop caption and "Anchor graph" are reworded (MET); the phone caption (F2) and "52 seats" are unchanged.
- Bring .hero-detail inside the 812 fold: MET. Top 654, bottom 701 at 375 (was 880).
- Restore judged hero size (6acccc5): MET for width (241 px at 375, 672 px at 1280). The void figure I argued from (33 and 71) was not reproduced; I withdraw that argument.

Andon pulled: no. The first action is visible at every named fold and cross total is 0; F2 and F3 are small and measured, not blocking.
