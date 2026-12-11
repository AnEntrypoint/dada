Anchor used: the Interfaces specimen on /range/ ("drawn at phone and desktop widths"), checked as an image against the markup and captures, plus the Cairo callout on /what/.

Observed:
- range/index.html, figure.specimen--interface: one .trav-bars element (spans at 55/75/95%). r13-range-1280.png and r13-range-375.png show that one figure.
- what/index.html, Cairo callout: "1245 × 440 CSS px at 1440". evidence-r13 measures 1280 only; the 1245 figure comes from evidence-r12.md line 15.
- install/index.html, step 01: "records the install in skills-lock.json ... so it can be removed cleanly later". No repo doc names skills-lock.json; grep hits are panel reports only.
- r13-range-poster-1280-full.png, about y 1620-1660: the poster caption bar sits over the foot of BREAK.
- what/index.html callout calls the hero "sculpture"; the hero caption reads "ILLUSTRATION, NOT A RUN RECORD".

Findings:
F1 [claim] "drawn at phone and desktop widths" names two drawings; the page holds one.
F2 [claim] "1245 × 440 at 1440" is carried from R12 and not re-measured in R13, against the page's own compliance row.
F3 [claim] The skills-lock.json removal promise has no source in the evidence or repo docs.
F4 [defect] The poster caption hides part of the image it captions.
F5 [premise] "Then posters, editorial, interfaces and motion" asserts applicability; each is a specimen built for the page ("not run records"), so none shows a run.
F6 [claim] "sculpture" in the callout against "ILLUSTRATION" on the hero. The Debord attribution is not in evidence-r13, and I did not open the cited file.

Verified, not objected: motion figures (translateY 104px, 2.8s, 150px field, style.css line 26); "four anchors"; "4 of 20 rows" (SKILL.md has 20); the five stop conditions match S1-S5; 52 seats (52 crit_ files).

Verdict: OBJECT

Requested change:
F1: reword to "drawn once, by one rule at each width", or add the phone and desktop drawings.
F2: re-measure 1440 this round, or drop the figure.
F3: cite the install tool's source, or soften to what the tool is expected to write.
F4: move the caption below the image, or reposition so BREAK is whole.
F5: change "applies" to "is drawn for", or show one run output per kind.
F6: use "illustration" in the callout, matching the caption.