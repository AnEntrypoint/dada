Anchor used: Debord's test of the spectacle: does the surface announce more than the thing can back? Worked on the "What your agent gets" page (H1, measured-evidence box) and the 375px hero, against the page body and evidence-r11.md.

Observed:
- what/index.html H1 line 1 "The record of a run." (r11-what-1280.png, r11-what-375.png) sits above the paragraph "they do not exhibit a run."
- what/index.html seat-argue box: "measured on range/ in round R20c, re-measured in round R21", "1107 CSS px and 1245 CSS px". evidence-r11.md contains no such measurement.
- style.css:405 (beat-end) at max-width 650 holds .hero-description, .hero-summary, .hero-detail at opacity 0 until the sink (style.css:8) ends; evidence: first visible at 1.0 at 375.
- range/index.html poster caption "a crop of the home hero plate" holds (style.css:282, 16/10 object-fit cover).
- range/index.html Interfaces caption "checked at phone and desktop widths": trav-bars is aria-hidden; no check is shown.

Findings:
F1 [claim] H1 "The record of a run." promises a record the same page says it does not show. This round's edit swapped one overstatement for another.
F2 [claim] The Cairo box states measurements from rounds R20c and R21. This run's evidence (R11) does not back them, and they are presented as current.
F3 [claim] "until its five stop conditions hold and the walk certificate closes" is stated as the agent's behaviour. evidence-r11.md does not back it, and the skill source was not in my inputs.
F4 [defect] At 375 the claim text (description, summary, detail) is invisible for the whole sink. The image takes the fold first and the words wait.
F5 [claim] "Checked at phone and desktop widths" names a check the page does not show. The bars are aria-hidden, so the check is an image of one.

Verdict: OBJECT

Requested change:
F1: retitle line 1 to something the page can back, or link the record it names.
F2: remove the R20c/R21 sentence, or re-measure in this run and state the procedure.
F3: cite the skill line for each stop condition and the walk certificate, or reword to what the page shows.
F4: let the first sentence of the description show at the fold start, or state the beat as deliberate on the page.
F5: reword to "drawn as three moves", or show the check.