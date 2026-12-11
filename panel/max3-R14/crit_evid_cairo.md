Anchor used: the "ONE OBJECTION, MEASURED: CRITIC EVIDENCE (CAIRO)" callout in web/what/index.html (line 46): the range-poster figures 1107 x 440 and 1245 x 440 CSS px, and the sentence that enlarging a figure beyond its data misleads by scale.

Observed: web/range/index.html line 51 (img, srcset, sizes 1100px); web/style.css line 278 (5% margin on the second specimen) and line 282 (aspect-ratio 16/10, object-fit cover, max-height 440px); runs/dada-gh-pages-max3/r14-what-1280.png and r14-range-poster-1280-full.png. My run of tools/measure.py on range/index.html (fold 800, animations finished): poster box 1106.6 x 440 at 1280 and 1244.9 x 440 at 1440, currentSrc the 1536 webp at DPR 1. check_floor.py --web web: PASS (360, 390, 430, 12/12 each). check_links.py: OK. Hero at 375: image 524-678, caption bottom 755 under an 812 fold; at 1280: image 262-715, caption 735. These match evidence-r14.md. 52 seats (52 crit_*.md) and 20 compliance rows (SKILL.md 281-300) match the page.

Findings:
F1 [defect]: 1107 x 440 and 1245 x 440 are printed, but evidence-r14.md records no measurement of the poster box and none at 1440; they are traceable only through the CSS arithmetic (style.css 278, 282).
F2 [defect]: evidence-r14.md withdraws "1100 x 733" as not reproduced, yet measure.py returns naturalWidth 1100 x 733 for the 1536 file at 1280, and 240 for a 720 avif at 375. The harness's naturalWidth tracks drawn size, so the withdrawal reason is wrong; 1536 x 1024 rests on file headers that the evidence does not cite.
F3 [claim]: the enlargement point is shown only at DPR 1, where the poster is reduced (1536 to 1107, 0.72x). At DPR 2 the same file fills 2214 device px, a 1.44x enlargement, and the callout omits it.
F4 [premise]: the objection concerns a figure beyond its data; the poster is an illustration with no encoded value (home screenshot: "ILLUSTRATION, NOT A RUN RECORD"), so there is no data for the scale to exceed.
F5 [claim]: what/index.html line 46 lists "two quiet rounds" as an unconditional stop condition; SKILL.md line 62 sets one quiet WHOLE round for Polish, Extend and Landing.

Verdict: OBJECT

Requested change:
F1: add the poster-box procedure and both widths to evidence-r14.md, or drop the two figures.
F2: correct the note: in this harness naturalWidth is the drawn size; cite the file headers (1536 x 1024) instead.
F3: state the DPR 2 case (1.44x) in the callout, or say the page does not enlarge at DPR 1.
F4: reword as an analogy (an image, not a data figure), or remove it from the Cairo objection.
F5: qualify "two quiet rounds" by run type, citing SKILL.md line 62.
