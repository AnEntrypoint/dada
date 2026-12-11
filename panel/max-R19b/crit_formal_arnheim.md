### Panel, WHOLE, max-R19b (artifact examined: https://anentrypoint.github.io/dada/ at 03a8301)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Formalist (Arnheim) | Art and Visual Perception: visual weight of the picture against the field it must close; figure and ground | 1280x800 (fold 800): picture 500-1173 x, 146-594 y; caption bottom 614; 186 px inert below it. 375x812 (fold 812): picture 241 px wide (60-300 x, 401-561 y); caption bottom 638; 174 px inert. | OBJECT | Lower the picture so the void matches the judged state: caption bottom at or below 729 at 1280 (void 71) and at or below 779 at 375 (void 33), caption still above the fold. Collapse the stacked .hero-art img rules into one per breakpoint. |

Findings:
F1 [defect] Restoring the width did not close the field. Void below caption is 186 px at 1280 and 174 px at 375, against 71 and 33 in the judged state (evidence-r19.md, hero table, 6acccc5 rows). Source: style.css:324 (phone order) and the vertical alignment rules at lines 103 and 141.
F2 [defect] At 1280 the fold cuts the next section's label mid-line at about y 775-797 (screenshot r19b-1280.png); hero bottom measured at 734.
F3 [claim] At 375 the text column is flush left at x 22 while the picture is centred at x 180 (60-300). Two axes persist.
F4 [claim] Headline to description gap is 6 px at 1280 (h1 bottom 326, desc top 332) and 24 px at 375 (195 to 219).
F5 [premise] At 900 the picture is 805 px wide and runs y 594-1131 through the 812 fold. The judged state is identical here, so this is not a regression, and the named-fold rule does not cover 900.

Eye path, 1280 fold: enters the headline (x 54, y 187); travels down to the red "push back." (y 260-326); crosses the 17 px gutter (483 to 500) into the picture; rests on the caption (590-614). Below it, 186 px of ground and then the fold.

Hero size judged correct: 672 px at 1280 (53.1% of client) and 241 px at 375 (66.9%). These are the judged figures. The 177 px state left a thumbnail beside the headline. The size is right; its vertical placement is not yet.

Previous requested changes:
- Restore judged size (6acccc5): MET. 1280 = 672 px; 375 = 241 px; 390 = 251 px; 1001 = 524 px.
- Collapse stacked .hero-art img rules (style.css:33, 345-351, 366, 380, 388): NOT MET. 24 .hero-art img declarations remain, including lines 33, 345, 347, 349, 350, 351, 366, 380, 388, 390, 391.

Andon pulled: no. The first-screen rule passes at both named folds (picture and caption above the fold). The defects are weight and fold edge, not breakage.
