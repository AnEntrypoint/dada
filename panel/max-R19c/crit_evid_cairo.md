### Panel, WHOLE, max-R19c (artifact examined: https://anentrypoint.github.io/dada/ at 7fb286d)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Evidence (Cairo) | How Charts Lie (Alberto Cairo): every figure reproducible | Live web/ = 7fb286d. Folds (reduced motion): 1280x800 image 672 px, bottom 594, caption 614, void 186; 375x812 image 241, bottom 561, caption 638, void 174; 390x844 image 251; 1001x800 image 524; 900x800 image 805, bottom 1106. Cross total 0 at 375, 390, 900, 1001. Overflow 0 at 375, 390, 1280; floor 0 at 360, 390, 430. | OBJECT | Correct the 900 figures in evidence-r19.md (F1). Nothing on the page needs to change for evidence. |

Findings:
F1 [defect] evidence-r19.md, "Declined or overruled" (900 entry), still gives top 594, 206 px in the fold and a 309 px threshold width. At 7fb286d the picture top is 569 (web/index.html:44 and :46 copy shortened), so 231 px show, and the threshold is about 347 px (h = 0.667 w). The decline's conclusion holds: a 524 px cap, tested on the copy with --expr, puts the bottom at 918, 118 px below the 800 fold.
F2 [claim] index.html:46 says "five stop conditions hold". SKILL.md:269 also requires walk_certificate.py exit 0 "in addition to S1 to S5". The miscount is gone; the omitted gate is optional wording.
F3 [claim] Captions differ by viewport (index.html:51 "A real verdict from round 16"; mobile "Panel R16 verdict"), both linking panel/max-R16/crit_formal_arnheim.md, which exists. Accurate.
F4 [premise] 52 seats reproduce: 52 crit_ files, all 52 with a literature field (seats/*.md). "Critics who each cite their own sources" holds.
F5 [claim] Anchors what/#outputs, #seats, #graph and SKILL.md "#step-4-stop-test-and-close" resolve.

Previous requested changes:
- Restore judged hero size (R19b F2/restore): MET. 672, 241, 251, 524 px, the judged widths.
- Label judged voids 71 and 33 as unreproduced: MET (evidence-r19.md "NOT REPRODUCED"). Live voids 186 and 174.
- Cap 900 picture at about 524 px: DECLINED-WITH-MEASUREMENT. Cap test: bottom 918, 118 px below the fold; the fold shows 231 px of the picture at any width. The stated figures are stale (F1).
- Correct "five checks" at index.html:46: MET (line 46 now names only the stop conditions).
- F4 52 seats: holds, no change.

Andon pulled: no.
