### Panel, WHOLE, max-R18 (artifact examined: https://anentrypoint.github.io/dada/)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Evidence (Cairo) | How Charts Lie: every figure traceable, no misleading scale or omission | Cross preset reproduced: 375 total 1 (cta ratio 1.57 at u=0.425), 390 total 2 (cta 1.46 at u=0.425 and 0.45). Printed counts (52 seats, 50 authorities, five outputs, S1 to S5) check out. | OBJECT | Hold the CTA beat until the sink has cleared its box at 360 to 430 px; relabel or relink the run-record link; re-seat the hero measures on the shipped art size. |

F1 [defect] Motion cross fails the 4.5:1 floor at phone widths. Reproduced at 375 (`cta` visBad 416 px) and 390; evidence-r18.md "Motion cross" section matches. The CTA becomes visible while `.hero-art img` still crosses it.

F2 [defect] "THIS SITE'S RUN RECORD" (web/index.html:51, and the what/index.html jump link "This run's record") points to panel/max-R16/crit_formal_arnheim.md, 1267 bytes, one critic's note. DESIGN-LOG.md (8578 bytes) is the run log. Label and target disagree.

F3 [defect] The shipped hero is not the judged state. After ff7bb45 the phone art fell from 241 to 177 px wide and the hero bottom moved 1122 to 1146, with no panel round (evidence provenance table). Verdicts R12 to R17 describe a different picture.

F4 [claim] The scratch "live" copy (08:39) predates the repoint: it differs from web/ only in link hrefs (index.html and what/index.html). The current live index.html is byte-identical to web/index.html. Layout measures are unaffected.

F5 [claim] Checked and holding: five outputs (what/index.html ol, 5 items); 52 crit_*.md seats; 50 unique authorities (Pater and Shklovsky each twice); S1 to S5 at SKILL.md:265 onward; "1536px source serves at desktop width" (1536w webp chosen at 1280 and 1440).

F6 [claim] At 375 the summary and the "five stop conditions" line sit below the fold (summary bottom 1071, evidence table); the fold screenshot shows neither number.

Statements of meaning: Printed counts trace to source. The record link does not always deliver a record.

Opinions: The 177 px phone hero is a legible illustration, not a misleading scale. Its sizes attribute (65vw, web/index.html:50) overstates the drawn width (49%), so the browser fetches a larger file than needed; cosmetic.

Andon pulled: yes (F1: a floor failure on the live page at phone widths).
