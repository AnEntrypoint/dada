Anchor used: *The Principles of Universal Design* (Ronald Mace et al.) — Principle 4, Perceptible Information (redundant coding; never colour alone), and Principle 7, Size and Space for Approach and Use.

Observed: Named check `focus-visibility-Tab`: `web/style.css:2` gives a,button:focus-visible a 3px solid outline, 5px offset (colour overridden `web/style.css:184,335` only); reduced-motion rule `web/style.css:96` unchanged. Own `tools/measure.py` run: home targets @1280 under24=[]; caption link 403.95×24px; what-page first 10 graph blocks compute distinct border-left colours (rules rgb(154,167,184), break rgb(240,143,192), welcome rgb(240,160,90), lens rgb(232,121,249)).

Findings:
F1 [defect] R1 cluster-colour defect discharged: specificity fix `web/style.css:362-365` (.graph-art .graph-row>div.cl-*), and each block's small line prints its cluster as text (e.g. `web/what/index.html:96,102,108,114,120` · RULES/BREAK/WELCOME/LENS), so coding survives forced colours.
F2 [defect] R1 caption-target defect discharged: `web/style.css:366` min-height:24px at ≥1001px; own measure 403.95×24px @1280, targets under24=[].

Verdict: PASS

Requested change:
F1: none. F2: none.
