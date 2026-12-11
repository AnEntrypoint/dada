Verification re-seat, R28 (Debord). Objections judged: F2 only.

F2 [defect] PASS: web/style.css line 44 now reads .hero-content>.hero-art{grid-column:2;margin-top:0}. The align-self:start declaration that was dead there is gone (HEAD line 44 had it), and no align-self:start on the figure remains anywhere in the file.

Evidence check: evidence-r27.md has no body sentence that claims figure align-self:start is in effect. Line 16 is rejected alternative D; line 23 is the shipped rule, which sets align-self:end on the figure.

Verdict: PASS (F2 resolved; no other findings re-judged).
