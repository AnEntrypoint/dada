### Panel, WHOLE, max-R19c (artifact examined: https://anentrypoint.github.io/dada/ at 7fb286d)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Provocateur (Debord) | The Society of the Spectacle: is the claim backed, or an image of one | Live 1280x800: picture 672 px, bottom 594, caption 614. 375x812: picture 241 px, caption 638. 900x800: picture 805 px (91% of client), top 569, bottom 1106, caption 1139. Cross total 0 at 375, 390, 900, 1001, 1280. Copy claims backed (F3). | OBJECT | At 651 to 1000 px, size the picture so its bottom sits inside 800 (at most 231 px tall, about 346 px wide), or narrow the skill's "complete on the first screen" (SKILL.md:3) to the two measured widths. Run the legibility probe (SKILL.md:43) at 375 with 241 px and with 177 px before keeping the 375 width. |

Findings:
F1 [claim] SKILL.md:3 promises a Landing graphic "complete on the first screen"; SKILL.md:39 measures only 1280 and 375. At 900 the picture shows 231 of its 537 px, and the caption (1139) is below the fold. The promise is not kept at 900.
F2 [defect] At 900 the picture is 805 px, 91% of client, against 53% at 1001 and 1280 (the hero-art sizes attribute gives "(max-width:1000px) 89vw"). The peak of the spectacle sits in the band no rule measures.
F3 [claim] Backed: 52 crit_ seat files; all 52 carry a literature field; five stop conditions S1 to S5 (SKILL.md:271 to 275); five items in what/index.html #outputs; the R16 verdict file exists (panel/max-R16/crit_formal_arnheim.md); the caption reads "Illustration, not a run record" (index.html:51).
F4 [premise] The 375 and 1280 decline (evidence-r19.md, "Declined or overruled after round b") rests on the wording "large enough to read as the page's subject". The legibility probe that SKILL.md:43 sets for this exact first screen is not recorded in the evidence. The decline is untested.

Previous requested changes:
- Revert 1280 and 375 to the be705fb sizes (626 and 177 px): NOT MET. Live 672 and 241 px. The decline is by rule wording, not by measurement (F4).
- At 900, picture bottom and caption inside 800: NOT MET (deferred in b, not measured-and-declined). Live bottom 1106, caption 1139.

Andon pulled: no. Cross total is 0 at all five widths, and scrollW equals clientW at every width measured. The open items are the size and the scope of the promise, not broken output.