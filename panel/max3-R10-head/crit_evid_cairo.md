Anchor used: the range page's poster specimen (range/index.html:51, caption "the home hero plate at poster size") and the what page's measured-figure claim ("drawn at 1107 CSS px and 1245 CSS px").

Observed:
- tools/measure.py, range/index.html, 1280 and 1440, fold 800, DPR 1: poster box 1107x440 and 1245x440, object-fit cover, max-height 440px (web/style.css:282).
- Screenshot at 1280 (scratchpad range-poster-1280b.png): MAKE and BREAK show, REMAKE is cut off.
- Source make-break-remake-v2-1536.webp is 1536x1024; at 1107 px wide the 440 px box shows about 60% of it.
- evidence-r10b.md has no range poster measurement.

Findings:
F1 [defect] Range poster crops REMAKE out of frame (style.css:282), yet the caption calls it "the home hero plate at poster size"; home shows the full plate.
F2 [claim] "drawn at 1107 CSS px" reproduces at DPR 1, but the drawn box is 1107x440, a crop, and the sentence states width only.
F3 [premise] "serves its 1536px source" holds at DPR 1 only; at DPR 2 it is an upscale of about 1.44x. Not measured here.
F4 [claim] The cited re-measurements (R20c, R21) are not in evidence-r10b.md, my only basis.
F5 [premise] Cross preset at 375: detail word over 4116 px of ink, worst 1.28:1 at first visible instant; "no visible violation" rests on stride-2 sampling (41 instants).
F6 [claim] The 34 px caption margin matches evidence (778 of 812). Its stated method "with reduced motion" differs from evidence's animation finish(); the number holds.

Verdict: OBJECT

Requested change:
- F1: show the full plate (uncropped), or relabel the caption as a crop.
- F2: state the drawn box as 1107x440.
- F3: state DPR 1, or measure at DPR 2.
- F4: cite the R20c/R21 measurement or drop the round references.
- F5: run cross at stride 1 at 375, or print the sampling limit beside the claim.
- F6: correct the method wording.