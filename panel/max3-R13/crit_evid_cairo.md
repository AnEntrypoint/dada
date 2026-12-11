Anchor used: the range poster specimen and the /what/ callout that prints its CSS-pixel size (Cairo: enlarging a figure beyond its source misleads by scale; each printed figure must reproduce from its stated procedure).

Observed:
- what/index.html callout: "where the browser loads a 1100 x 733 variant, drawn 1107 px wide". Live at 1280, DPR 1 (tools/measure.py): currentSrc is make-break-remake-v2-1536.webp, decoded 1536 x 1024 (PIL). 1100 x 733 is only naturalWidth from srcset w-descriptors with sizes="1100px"; no such file exists. Box 1106.6 x 440 (style.css:282).
- Verified: 1440 box 1244.9 px (printed 1245); 52 seat files; 12 canon nodes; 20 compliance rows; S1-S5 (SKILL.md:274-275); Lite (SKILL.md:18); motion figures (style.css:288-290); anchor line numbers; Arnheim quote.
- /what/ run-excerpt: "34px ... (caption bottom 778)", typed into a span. Live (--widths 375 --fold 812 --delay 6000): figcaption 678 to 755, i.e. 57px.
- evidence-r13.md hero image at 375 "548-702"; live 524-678.

Findings:
F1 [defect] Callout names a file the page does not load; it loads the 1536 x 1024 file, drawn 1107 CSS px. The evidence's "correction" reversed a correct statement.
F2 [defect] "34px ... caption bottom 778" does not reproduce from the procedure it cites; live box ends at 755.
F3 [defect] Evidence hero-at-375 figures (548-702) do not reproduce (524-678).
F4 [premise] At DPR 2, sizes="1100px" selects the 1536 px file drawn at about 2214 device px, a ~1.44x upscale the page never discloses. measure.py pins DPR 1; unmeasured.
F5 [claim] Interfaces caption "drawn at phone and desktop widths": the specimen is one fixed three-bar strip (style.css:303-307) and shows no width.

Verdict: OBJECT

Requested change:
F1: "the browser loads the 1536 x 1024 file and draws it 1107 CSS px wide, cropped to 440 px high"; fix the evidence sentence.
F2: print a value a live run reproduces (57 if confirmed), or drop the typed number and "778".
F3: re-measure hero at 375; correct evidence-r13.md.
F4: measure at device-scale-factor 2 and disclose the upscale, or fit the sizes slot.
F5: caption what is shown, or show two widths.
