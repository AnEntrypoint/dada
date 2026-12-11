Anchor used: The Elements of Typographic Style (Robert Bringhurst) — family, size, leading and emphasis as one serving system; type must honour content, not perform.
Observed: Own measure.py probe (1280/375, fold 800, computed): visible-text faces are DM Sans, Georgia and ui-monospace on each page; Bodoni Moda computes on 0 elements. Elements with own text under 13px: home 16, what 154, range 11, install 23.
Findings:
F1 [defect] Bodoni Moda is loaded on all four pages but computed on 0; h1-em rules setting --serif are overridden, and --display is a Georgia stack, so every h1 em computes Georgia first-face. The intended voice never sounds.
F2 [defect] Computed 12px carries text everywhere: home .hero-summary/.eyebrow/.masthead-caption; what .auth mono citations within 154 sub-13px elements; install code, buttons and .install-success-h.
F3 [defect] Display leading/tracking varies: home h1 0.94/−6.5% @1280, 1.04/−3% @375; what and range 1.00/−5.5%, 1.04/−2.1%; install 0.97/−5.5%, 1.04/−3%; .range-uses 1.25/−2% at 36–54px.
F4 [defect] Emphasis splits: home "Question." (.qi, 1em, ink) is Georgia italic 600 at 73.7px, "Go further." is 59px (.8em, red); what .auth em is oblique ui-monospace 12px/400 versus h1-em Georgia italic 600.
F5 [defect] Range sets its five kind-words twice on the first screen: 65.5px h1, then .range-uses spans 36–54px (Posters 600; Editorial/Motion italic). Size performs; it does not rank.
Verdict: OBJECT
Requested change: F1 remove Bodoni loading or make --serif compute; declare Georgia display. F2 set text-bearing type ≥13px. F3 one leading/tracking scale per breakpoint. F4/F5 one em voice; cut or subordinate the duplicate range list.
