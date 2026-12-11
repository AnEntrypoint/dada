Critic: Evidence (Cairo) — R1 (WHOLE, after M36–M42), max3.

Anchor used: How Charts Lie (Alberto Cairo) — every figure traceable to a stated source; a number no reader can reproduce is not evidence.

Observed (my own runs, not evidence-r1's): PIL palette with the published method (evidence-r1:9) reproduces all six figures exactly — home-1280 53.6/2.0/5.5, home-375 57.1/1.0/10.6, range-1280 10.1/0.4/0.8, range-375 7.8/0.0/0.7, what-1280 13.5/0.0/72.5, install-1280 10.0/0.1/82.0. probe-r1 via tools/measure.py reproduces evidence geometry at 1280 exactly (caption bottom 687; specimens 617–764, poster top 816; hover dx −11 dy +1; dx −9 dy +5 at 375) and poster renderedW 1094 with currentSrc make-break-remake-v2-1536.webp. File sizes on disk match: style.css 48,975 B, hero avifs 36,328/28,996 B. Counts reproduced: 20 SKILL checklist rows (SKILL.md:281–300, indented `- [ ]`), 52 crit_*.md seat files, 12 `:::canon`, 16 `.auth` spans, 13 `:::lens` in graph vs 2 lens blocks shown on what/, motion 148px/2.8s/180px (style.css:441–443), all 22 spot-checked graph line-ids match anchor-graph.md, @media print and forced-colors each grep-count 1.

R0 fixes verified: F1 "4 of 20" now printed with the four rows named (what/index.html:85), matching SKILL rows 282/285/291/296. F2 evidence now scopes "largest image request" (no largest-claim on artifact). F3 palette method published and exact (above). F4 poster srcset/sizes serve 1536.webp at 1094px rendered — no upscale (file VP8X canvas is 1536×1024; probe img.naturalWidth reads 1100, fresh Image() 1536; either way ≥1094). F5 legend rescoped: "2 FROM OUTSIDE THE WESTERN CANON AMONG THE LENS BLOCKS SHOWN" (what:128).

F1 [claim] Anchor: a printed final-state figure must re-measure at the final state. Observed: what/index.html:159 prints "Caption now sits 31px above the fold at 375×812 (caption bottom 781, 812−781)". 781 is the pre-M36 R0 state. My probe at 375/fold 812: caption bottom 697 (115px clear); evidence-r1 itself reports 720 (92px clear). Neither reproduces 781/31px. Requested change: re-measure settled and print the current margin (and update the data-caption-margin span), or label 31px as the superseded R0 reading.

F2 [claim] Anchor: the served source is checkable in currentSrc. Observed: what/index.html:47 "a 1080px source serves now (M38)". My probe: currentSrc is make-break-remake-v2-1536.webp, rendered 1094px. The 1080 candidate exists in srcset (range:51) but is not the serving source at the 1100px slot/DPR 1 — and at 1094px rendered it would itself be a slight upscale. Requested change: print "a 1536px source serves now" (or name the srcset addition without claiming it serves).

F3 [claim] Anchor: same figure, same stated method. Observed: evidence-r1:8 "13,318 B gzip" names no tool/level; system `gzip -c` (default level) reproduces 13,318 exactly, Python gzip gives 13,356 at levels 8–9. Requested change: name tool and level beside the figure, or drop the gzip number. (Raw 48,975 B reproduces exactly.)

VERDICT: OBJECT
Andon pulled: yes
