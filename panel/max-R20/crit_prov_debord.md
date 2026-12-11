### Panel, WHOLE, max-R20 (artifact examined: https://anentrypoint.github.io/dada/ at f274559)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Provocateur (Debord) | The Society of the Spectacle: an image standing in for a relation the thing does not have | First-screen promise holds in a real window with a classic scrollbar: 1280 picture bottom 710, caption 730 (fold 800); 375 caption 638, summary bottom 804 (fold 812). Counts back: 52 critic seat files, five outputs (SKILL.md:10-14). | OBJECT | F1, F2, F3 |

Findings:
F1 [defect] At 375 and 390 the summary's middle separator ends line 1: "52 critics" then "·" at x 234-242, and "How they connect" wraps to line 2 at x 23 (index.html:48). Refutes the MET status "phone summary inline so separators do not hang". Change: group each separator with the link after it (nowrap) so no separator ends a line; re-measure at 375 and 390.

F2 [claim] "five stop conditions" (index.html:46, linked to SKILL Step 4) and "five checks before it may finish" (what/index.html:44) count S1-S5 only. SKILL.md:269 adds the walk certificate, which must exit 0 "in addition to S1-S5", and SKILL.md:20 makes it a finish gate. Change: "five stop conditions and the graph's walk certificate" on both pages.

F3 [defect] At 1280 the picture box is 879 px inside a 822 px figure (.hero-art scrollWidth 879; picture margin-right -57.6px). Its right edge sits at 1266 against a 1265 px client width, a 1 px sideways overflow, and at 1440 it is 1426 against 1425. Likely cause of the horizontal scrollbar in r20-1280.png. Change: remove the negative right margin; re-measure scrollWidth equal to clientWidth at 1280 and 1440.

F4 [premise] Instrument: tools/measure.py:74 renders its frame with scrolling="no", so it drops the 15 px classic scrollbar. Its 375 figures (picture 251, summary bottom 810) differ from a real window (241, 804), which match evidence-r20.md. r20-375.png shows a horizontal scrollbar that the real-window probe does not reproduce (0 px). Re-capture before the panel relies on it.

F5 [premise] Legibility probe (SKILL.md:43), from the screenshots only: at 1280 and 375 MAKE, BREAK and REMAKE read, but the K of BREAK sits under the grey tape at both widths. The figure touches no site topic; its only link is the round-16 verdict (index.html:51). The five outputs and 52 critics appear as text in the summary row. Acceptable for Polish; a Landing run would fail the summary rule here.

Statuses: "phone summary inline so separators do not hang (MET)" is refuted by F1 (375: separator x 234-242 ends line 1; 390: x 235-243). None other repeated.

Andon pulled: no. The first-screen promise holds at both widths; F1 and F3 are local CSS fixes.
