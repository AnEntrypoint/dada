### Panel, WHOLE, max-R19b (artifact examined: https://anentrypoint.github.io/dada/ at 03a8301)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Usability (Krug) | Don't Make Me Think: five-second test, next action visible | CTA "See what your agent gets" inside both folds (375: top 351, bottom 395; 1280: top 437, bottom 481). Picture 241 px at 375 and 672 px at 1280. Phone void below caption 174 px (was 216). Summary still reads "52 seats arguing from books", "Anchor graph", "Panel R16 verdict". | OBJECT | Reword the summary jargon at web/index.html:48 and :51. Bring .hero-detail (top 880 at 375) inside the 812 fold. |

Findings:
F1 [claim] Five-second test passes at 375x812 and 1280x800. The eyebrow, H1 "Critics who push back." and CTA sit above the picture; ctaInFold is true at 375, 390, 900, 1001 and 1280.
F2 [defect] Jargon still forces decoding before action: web/index.html:48 "52 seats arguing from books", "Anchor graph"; web/index.html:51 "PANEL R16 VERDICT" (desktop caption). index.html is not in commit 03a8301, so the R19 request was not applied.
F3 [defect] Phone gap: caption bottom 638, .hero-detail top 880 at 375. That 242 px of blank pushes the detail and the jump links below the fold. Void below caption: 174 (375), 199 (390), 186 (1280), measured with the fold script under reduced motion.
F4 [claim] Needless words: the hero description opens with two negations ("Not a prompt pack ... and not the generic skill"). State what DADA does in one positive sentence.
F5 [premise] My earlier void figures (33 at 375, 71 at 1280) came from the judged-state table. The restored widths match it exactly (241, 251, 524, 672 px), but the live void does not reach those figures, so width alone does not produce them. CTA position does not depend on picture width.

Hero size: I judge 241 px at 375 and 672 px at 1280 correct. At 177 px (49% of client) the picture left a 216 px void. At 241 px (67%) it fills the phone fold and the void drops to 174 px. The CTA is at the same place at either width, so this is a balance call, not a reachability one. At 900 the picture is 805 px, its bottom at 1131, and the CTA sits in the fold at 534 to 578, so the test still passes there.

Previous requested changes:
- Restore the judged hero size (6acccc5): MET for width (241, 251, 524, 672 px, exact). NOT MET for the void it was argued from (174 at 375 against 33 claimed; 186 at 1280 against 71).
- Reword the hero summary jargon: NOT MET (web/index.html:48 and :51 unchanged).

Andon pulled: no. The first action is visible at every named fold, and cross total is 0 at 375, 390, 900 and 1001.
