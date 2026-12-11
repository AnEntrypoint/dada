Critic: Evidence (Cairo) — R2 (WHOLE, after M43/M44/M46), max3.

Anchor used: How Charts Lie (Alberto Cairo) — every figure traceable to a stated source; a number no reader can reproduce is not evidence.

Observed (my own runs, not evidence-r2's): tools/measure.py probe-r2.js reproduces the printed 375 caption exactly — bottom 679 at --delay 1200 and at 3000 (133px clear of fold 812, what/index.html:159). Palette with the published method (PIL BOX 160x100, paper mean>230, red r>150/g<110/b<90, dark mean<80) reproduces all six R2 figures exactly: home-1280 49.8/1.9/4.5, home-375 67.5/1.1/2.5, range-1280 9.6/0.1/0.8, range-375 8.2/0.6/1.3, what-1280 16.0/0.0/67.2, install-1280 10.0/0.1/82.0. Poster currentSrc is make-break-remake-v2-1536.webp at 1094px rendered (what:47 "1536px source serves" is true). Motion caption (range:54, 104px/2.8s/150px field) matches style.css:288-290 (height:150px; planeFall translateY(104px), 2.8s). seat-argue 512-698@1280 and 626-1026@375 exact; install box left 654 with matrix(-0.0209 sin) exact; overlap 44px and hover dx-53/dy-12/dw+54/dh+44/area+63,592@1280 exact. check_floor.py --web web: PASS 12/12 at 360/390/430 (my run). Presets @1280: overflow ovf=0, contrast n=0, targets under24=[], dupIds=[], imgsNoAlt=0, cross total=1 as disclosed. Hero avifs on disk unchanged: 36,328/28,996 B. R1's three findings are fixed on the artifact.

F1 [claim] Anchor: a figure must re-measure as stated. Observed: evidence-r2:4 range identity 851-997 and poster 1049+ @1280; my probe gives identity 841-987, poster top 1039, identical at --delay 1200 and 3000 (motion 523-797 matches exactly). The +10px basis is unstated and not printed on the artifact. Requested change: correct evidence-r2's tops or state the basis that yields them.

F2 [claim] Anchor: same figure, same stated method, current file. Observed: evidence-r2:5 "37,701 B; gzip 7,951 B (system gzip -c, default); braces 706" — the named gzip method is right, but on the current file I get 37,800 B raw, 7,962 B by `gzip -c`, and 712 brace pairs (the disclosed post-shot nav fix explains the drift; the figures as printed describe a superseded file). Requested change: re-issue the three numbers measured on the current style.css.

F3 [claim] Anchor: "settled" must settle under the stated settings. Observed: evidence-r2:2,4 claim --delay 1200 settled and caption bottom 687@1280; at 1200 I measure 662, and 687 only at --delay 2500 (font swap moves it 25px). The printed 375 figure is unaffected (679 at both delays), so the excerpt stands; the 1280 evidence figure's basis is mislabelled. Requested change: state the delay the 687 figure actually used, or drop it.

F4 [defect] Anchor: a proof must show what it claims to prove. Observed: r2-what-print-p1-1.png — intro and seat-argue print near-black, but deliverable body copy ("The order the work is taken in…") prints pale tan (ink-pixel mean RGB 115,112,106 in that band vs 83,83,83 for the intro). style.css:316 print rule sets body #000, so the proof raster and the CSS disagree somewhere unexplained. Requested change: re-render the print proof and explain or fix the pale body text.

VERDICT: OBJECT
Andon pulled: yes
