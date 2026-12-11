### Panel, WHOLE, max-R19 (artifact examined: https://anentrypoint.github.io/dada/ at be705fb)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Evidence (Cairo) | How Charts Lie (Alberto Cairo): every figure reproducible | Re-ran measure.py (reduced motion) on web/ at 1280, 1001, 900, 375: every current figure in evidence-r19.md:8-12 reproduces exactly. Cross gate total 0 at 375, 390, 900. At 1280 the hero image is 626 px (49.5% of client), its caption ends at 593, leaving 207 px of the 800 fold empty. At 375 the image is 177 px with 216 px empty of 812. | OBJECT | Hero size: restore the judged size (commit 6acccc5 rules). Define the void column (F1). |

Findings:
F1 [defect] The "Void below caption" column (evidence-r19.md:7-14) has no stated formula. Its values equal fold height minus caption bottom (800-593=207; 812-596=216; 800-1163=-363), not hero bottom minus caption bottom (713-593=120). No reader can reproduce it from the file. Requested change: state the formula in evidence-r19.md.
F2 [claim] Restoring the judged sizing keeps the named first-screen rule. Judged at 1280 x 800: image bottom 710, caption 729. Judged at 375 x 812: image bottom 723, caption 779. Void falls from 207 to 71 and from 216 to 33. The rule does not name 900. There the image width is 805 in both trees, and only its vertical position moves (bottom 1131 to 1312).
F3 [claim] web/index.html:46 reads "five stop conditions, five checks before finishing". skills/dada/SKILL.md Step 4 (line 265 on) defines S1 to S5 only. The walk certificate is a further exit-0 gate ("in addition to S1-S5"). Requested change: name the certificate as a sixth gate, or drop the second "five".
F4 [premise] "52 seats" (web/index.html:17, :48) reproduces: skills/dada/seats holds 52 crit_ files. No objection.

Statements of meaning: The shipped hero passes both named folds but leaves about a quarter of each first screen empty below the caption. The judged sizing removed that band and kept both captions above the fold.

Opinions: The shrink comes from stacked overrides for .hero-art img and picture in web/style.css (lines 33, 96, 121, 148). That stacking is why the width moved between commits. One rule for the judged size would hold it. Judged figures come from evidence-r19.md and were not re-run; the current-state figures were.

Andon pulled: no. The live page passes cross and overflow; the defects are evidence wording and copy, not a broken page.

Verdict: OBJECT