### Panel, WHOLE, max-R18 (artifact examined: https://anentrypoint.github.io/dada/)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Provocateur (Debord) | The Society of the Spectacle, thesis 34: the spectacle is a social relation mediated by images | First screen labels a link "THIS SITE'S RUN RECORD" (web/index.html:51); it points to panel/max-R16/crit_formal_arnheim.md, a 1,267-byte single-seat file. The what page's "This run's record" (web/what/index.html:48) points there too. The motion cross fails at 375 and 390. The hero image shrank with no panel round. | OBJECT | Point the run-record label at the run's DESIGN-LOG, or relabel it as one seat's R16 verdict. Keep the CTA out of the image's path at 375 and 390, and rerun the cross preset to total 0. Restore the judged hero size, or re-judge it in a WHOLE round. |

F1 [defect] The "run record" label names one critic verdict. evidence-r18.md ("Link repoint") shows this run repointed the DESIGN-LOG links to crit_formal_arnheim.md, so the record promised is a single seat's file. Change: link the real log, or relabel.

F2 [claim] The hero copy says the tool "revises until its five stop conditions ... hold, or says plainly they do not" (web/index.html, hero paragraph). The page does not say that this round's open items F1 to F4 (evidence-r18.md, "Open for the panel") leave the stop conditions unmet. Change: state S1 to S5 for this run on the page, or cut the clause from the first screen.

F3 [defect] The CTA is overrun on entry at phone widths. evidence-r18.md (Motion cross): at 375 the CTA shows at u=0.425 with visBad 416 px while .hero-art img still sinks across it; 390 fails at two steps. Change: delay the CTA reveal until the image settles, then rerun the cross preset at 375 and 390 to total 0.

F4 [defect] The hero image shrank without a panel round: 241 to 177 px at 375 and 672 to 626 px at 1280 (evidence-r18.md, provenance, commit ff7bb45). In fold-375-live.png the image is a thumbnail; hero bottom is 1146 against summary bottom 1071. Change: restore the judged size or re-judge it.

F5 [defect] In fold-1280-live.png the hero's middle block reads "BREA" with a tape strip over the final letter, so the word the image illustrates is partly hidden on the first screen. Change: re-set the block so BREAK reads whole at 1280 x 800.

Statements of meaning: On this page the image is the claim. The record it cites is an image of one, and the CTA is the spectacle's entrance.

Opinions: "Illustration, not a run record" is the page's most honest line; keep it. The rest, F1 included, is what the spectacle is built on.

Andon pulled: yes. F1 is a shipped link that presents one seat file as the site's run record, and F3 is a CTA covered on phones. Both must be fixed before the page is treated as finished.