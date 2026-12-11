Anchor used: The Principles of Universal Design (Ronald Mace et al.): equitable use, perceptible information, tolerance for error, low physical effort, size and space for approach and use.
Observed: My measure.py runs: mobile/targets clean all four pages (under44/tiny/under24 n=0, 360-430px); focused nav link computes 3px solid rgb(184,50,32) and matches :focus-visible. But at 375px nav gaps are 7-8px (1280px: 29-31px); what/ is 4,083px tall at 1280px, 7,989px at 375px.
Findings:
F1 [defect] Size/space: 375px masthead nav targets are 44px high but only 7-8px apart on all pages, inviting tremor mis-taps with no undo.
F2 [defect] Low effort/equitable use: what/ forces 7,989px scrolling and Tabbing past 38 focusable controls at 375px; evidence lists ids only main/what/what-title, so no jump to graph/seat sections.
F3 [defect] Perceptible information: install.css sets .install-small, step numbers and copy buttons at 11px, code at 12px; home .hero-summary is 12px mono (evidence).
F4 [defect] Tolerance for error: install copy buttons are hidden until script.js unhides them; without JS, or on clipboard failure (script.js:21), users must select text and issue a second copy command, risking transcription errors in the long $dada brief.
F5 [defect] Size/space: inline targets measure below 24px high - home "five stop conditions" 137x20px at both widths; what/ "Krug" 31x20px, "Cairo" 37x20px - even though targets preset reports under24 [].
Verdict: OBJECT
Requested change: F1 widen phone nav gaps to at least 24px; F2 add section ids and jump links on what/; F3 raise 11px text to at least 13px; F4 provide a no-JS copy path; F5 pad inline targets to at least 24px height.
