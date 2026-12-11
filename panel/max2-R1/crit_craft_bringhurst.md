Anchor used: The Elements of Typographic Style (Robert Bringhurst) — size, leading and emphasis serve reading at the actual scale; type honours content, it does not perform.
Observed: Own measure.py probe (1280/375, fold 800, computed own-text <13px): home 6, install 13, what 64 at both widths; range 6 at 1280. Eyebrow, masthead-caption and specimen captions compute 13px.
Findings:
F1 [defect] Nav is 12px DM Sans on all four pages (pill 600 at 375); footer p computes 12px mono — a later `footer p{font-size:12px!important}` beats the 13px!important label list.
F2 [defect] Install code is 12px ui-monospace x6 (inline leading 20.4px, pre 22.2px) and h2.install-success-h 12px mono: the command the page exists to give is set smallest.
F3 [defect] What carries 40 mono spans, 16 mono-italic em citations and 2 showcase-links at 12px; the evidence's overridden-to-13 claim covers labels, not these text-bearing elements.
F4 [claim] Specimen setting passes: figcaption 13px/1.6 mono muted, b 13px/600 ink; ui-link/ui-pill 13px, ed-col 15px/1.65, chips 30px Georgia. Captions rank below specimens, coherently.
F5 [defect] Home emphasis still splits: "Question." Georgia italic 600 ink 1em (73.7px at 1280) vs "Go further." .8em red (59px) — same rank, two voices (family/weight now unify elsewhere).
F6 [premise] Grain legibility rests on a flat strip (stdev 0.614->0.826, contrast n=0 per evidence); no small-type pixel measure is printed.
Verdict: OBJECT
Requested change: Set nav, install code/success heading, what mono spans/citations and footer p to >=13px computed; give home h1 ems one voice; measure grain over small-type pixels.
