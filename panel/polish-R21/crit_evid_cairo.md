Critic: Evidence (Cairo), R21

Anchor used: Cairo, How Charts Lie: a figure is honest only if the reader can reproduce it; check scale and omission.

Observed: Fold table arithmetic (fold minus caption) reproduces in all 8 rows; tablet deltas are each +128 (1066-938, 1136-1008, 1211-1083). naturalWidth 1100 reconciles: range/index.html:51 has sizes="(max-width:1000px) 89vw, 1100px" with 720w/1080w/1536w, so the browser reports 1536w as 1100. r21-800.png shows the summary row (table: 569) and the picture (table: 618) absent, though style.css:26 stops animations under reduced motion and 375, 900 and 1280 show both.

Findings:
F1 [defect] Fold table row 900x800 (caption 1083, void -283) is the pre-change figure; the tablet table gives the after-change picture bottom 1211, so void is -411.
F2 [defect] r21-800.png does not witness the state it is cited for; the summary and the picture art are not drawn there. Recapture.
F3 [claim] "at 800 the text is in the fold, the picture is not": the picture top is 618, inside the 800 fold; say "partly".
F4 [claim] what/ "now serves a 1536px source" holds only above 1000px (below, 720/1080 are served; sizes 1100px under-declares 1107); add the limit.
F5 [claim] "33 px void judged in R20c" and "191 px picture" are not in the evidence file; this state measures +34.

Verdict: OBJECT

Requested change: F1 restate the 900 row; F2 recapture 800; F3 reword; F4 qualify the width; F5 cite or drop.
