### Panel, WHOLE, max-R19b (artifact examined: https://anentrypoint.github.io/dada/ at 03a8301)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Evidence (Cairo) | How Charts Lie (Alberto Cairo): every figure reproducible | Live measure.py, reduced motion, fold per width: 1280x800 image 672 px (53.2%), caption bottom 614, void 186; 375x812 image 241 (66.9%), caption bottom 638, void 174; 390x844 image 251, void 199; 1001x800 image 524; 900x800 image 805 (91%), top 594, bottom 1131. Cross (no reduced motion) total 0 at 375, 390, 900, 1001. | OBJECT | Cap the 900 picture at the 1001 tier (about 524 px); correct the copy at web/index.html:46; state the judged voids as not reproduced |

Findings:
F1 [claim] The judged voids (71 at 1280, 33 at 375) are not reached: live 186 and 174. Widths reproduce exactly (672, 241), but the judged vertical positions do not (judged 1280 image bottom 710, caption 729; live 594, 614). Requested: label the judged vertical figures as unreproduced in evidence-r19.md.
F2 [defect] At 900 the picture is 805 px, 91% of client, against 524 px at 1001: a 1.54x jump across 101 px of viewport. Only 206 of 537 px show in the 800 fold (imgTop 594, imgBottom 1131); the caption top is 1143, below the fold. Requested: cap the 900 width at the 1001 proportion.
F3 [claim] web/index.html:46 still reads "five stop conditions, five checks before finishing". Unchanged since be705fb. The walk certificate (SKILL.md:20) is a separate non-zero exit gate. Requested: name it a sixth gate, or drop the second "five".
F4 [premise] "52 seats" (web/index.html:17, :48) reproduces: 52 crit_ files in skills/dada/seats. No objection.
F5 [claim] Overflow 0 at 375, 1280, 1440 (scrollWidth equals clientWidth); the mobile floor is 0 at 360, 390, 430. The horizontal bar in the 1280 screenshot is not overflow.

Hero size judged correct: 672 px at 1280 and 241 px at 375 (53% and 67% of client). Both pictures sit fully inside the fold (1280: y 146 to 594; 375: y 401 to 561), and these are the judged widths. The remaining void (186, 174) is vertical placement, not width.

Previous requested changes:
- Restore judged hero size: MET at 375 (241), 390 (251), 1001 (524), 1280 (672). PARTLY at 900: width 805 equals the judged 805, but bottom 1131 against the judged 1312.
- Define the void formula: MET (evidence-r19.md "Void formula": fold height minus caption bottom; reproduces 186 and 174).
- F2, void falls to 71 and 33: NOT MET (186 and 174; was 207 and 216).
- F3, copy at web/index.html:46: NOT MET (unchanged).
- F4: no change requested.

Andon pulled: no.
