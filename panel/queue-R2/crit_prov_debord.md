Verdict: OBJECT

Anchor used: The Society of the Spectacle, on the image standing in for the claim.

Observed: Captures at 390, 651, 900, 1050, 1280, forced 651, Tab stops; committed web/index.html line 44; web/what/index.html #finish, which backs the hero sentence.

Findings:
F1 [defect] At 1050 the summary row breaks as "Five outputs · 52 seats ·", the separator stranded at the line end.
F2 [claim] Captures are written after each press (tools/tab_probe.py line 45), so stop-06 is the seventh press; 12 captures do not show "13 stops".
F3 [claim] The R1 "finished" wording appears in no capture; HEAD and the before images show the committed "checks hold" sentence.
F4 [defect] Debord F3 is deferred, not resolved: the verdict link, the only proof behind the headline, is one 13 px mono line.

Requested change:
F1: attach each separator to the item after it; recapture 1050.
F2: restate as "stop-06, after the seventh press"; drop "13 stops".
F3: capture the R1 state at 651, or drop the "old wording" premise.
F4: set the verdict link at body size on its own row, 651 to 1280; recapture both.
