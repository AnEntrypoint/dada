### Panel, WHOLE, max-R18 (artifact examined: https://anentrypoint.github.io/dada/)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Formalist (Arnheim) | Art and Visual Perception: visual weight, balance, eye path and rest | 1280 path runs headline, red wedge, red RE, red CTA. 375 fold rests on a 216 px void (y596 to 812); summary sits at y922 to 1071 (evidence 375 column; index.html:48) | OBJECT | F1, F2, F3, F6, F7 |

Findings:
F1 [defect] 375: the caption closes at y596, so 216 px (27%) of the 812 px fold is empty. Summary (y922 to 1071) and detail (y838 to 908) sit below the fold. Tension dies in the void. Change: bring the summary or a larger artwork into the phone fold.
F2 [defect] 375: text is flush-left at x22, the artwork is centred at x91 to 269 (axis x180) and 178 px wide. Two axes; the artwork reads as a thumbnail. Change: one picture rule on the text axis at 60% of content width or more, replacing the stacked overrides at style.css:97 to 169.
F3 [defect] 1280: text column ends at x483, artwork box starts at x500 (17 px gutter). Artwork box ends at x1126, while the pill and top label end at x1208, so the right edge registers to no margin. Change: register the figure to the 57 px left and 1208 px right margins, with a gutter of at least 40 px.
F4 [claim] 1280: the directed path holds. Headline (x54 to 483, y177 to 315), red "push back.", the red wedge rising above the art top (y155), down through BREAK to red RE (x505 to 740, y425 to 540), which shares the CTA band (x57 to 234, y426 to 470). Keep it.
F5 [premise] Image placement is set by about 25 stacked overrides (style.css:33, 345 to 351, 366, 380, 388). This is why the evidence provenance table shows the artwork moving between commits (672 to 626 px). Change: one rule per breakpoint.
F6 [defect] 375: .hero-top (y61 to 82) starts on the masthead rule (y61). Change: top margin of 8 px or more.
F7 [defect] Motion cross, evidence file: at 375 the CTA is visible at u=0.425 while the sink still crosses it (visBad 416 px, ratio 1.57 against floor 4.5). Change: start the CTA beat after the sink ends, then re-run the cross.

Statements of meaning: at 1280 the headline and the artwork share one red accent and read as one system. At 375 the page reads as headline, thumbnail, then nothing.
Opinions: the phone artwork is under-scaled, not over-tall. The fix is scale and axis, not more copy above the fold.
Andon pulled: no (andon is not defined in my seat briefing; F7 is the item to weigh if floor failures stop the line).
