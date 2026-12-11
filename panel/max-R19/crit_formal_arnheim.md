### Panel, WHOLE, max-R19 (artifact examined: https://anentrypoint.github.io/dada/ at be705fb)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Formalist (Arnheim) | Art and Visual Perception: balance of masses in the frame; figure and ground | 1280x800: picture 500-1126 x, 155-573 y; headline 177-315 y; caption bottom 593; 207 px empty to the fold. 375x812: picture 177 px wide (49% of 360), 401-519 y; caption bottom 596; 216 px empty. | OBJECT | Restore the judged size (6acccc5): picture 672 px at 1280 (53.1%), 241 px at 375 (66.9%). Collapse the stacked `.hero-art img` rules (web/style.css:33, 345-351, 366, 380, 388) into one rule per breakpoint. |

F1 [defect] Both named folds leave their lower fifth inert: 207 px at 1280 and 216 px at 375 below the caption, against 71 and 33 px in the judged state (evidence-r19.md, hero table). The picture is the only mass able to close that field, and it is at its smallest.
F2 [defect] At 1280 the fold ends on a cropped next-section heading (hero bottom 713, heading from about 755, cut by the fold at 800; web/index.html:36 hero section).
F3 [claim] At 375 the text column is flush left at x=22 while the picture is centred (x 91-269, centre 180): two structural axes in one column.
F4 [claim] Headline to description gap is 6 px at 1280 (315 to 321) and 24 px at 375 (195 to 219). The tension between headline and body is set by breakpoint, not by a rule I could name.
F5 [premise] The rule names only 1280 and 375. At 900 the picture sits below the fold in both trees (evidence-r19.md); that width is unjudged here.

Eye path, 1280 fold: enters at the top-left headline (x 54, y 177); travels to the red "push back." (y about 260-320), the only red in the text; crosses the 17 px gutter (text right 483, picture left 500) to the red plane whose apex sits near (975, 155); rests on the caption line at 593, which matches the summary bottom at 593. Nothing then pulls the eye into the 207 px below.

Statements of meaning: none. Content truth lies outside this anchor and is left to the other seats.

Opinions: At 375 the picture covers about 7% of the fold area against about 13% in the judged state. That is a thumbnail, not a counterweight to the headline. Restoring the judged size is a judgement of visual weight, not a failed rule: both states keep the picture bottom above the fold.

Hero size: restore the judged size.

Andon pulled: no. The first-screen rule passes on both trees; the defects are weight and fold-edge, not breakage.
