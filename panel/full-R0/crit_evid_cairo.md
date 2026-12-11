Verdict, crit_evid_cairo, R0

F1 [claim] PASS: the hero CTA is not the strongest action at 1280 or 390. CTA row 1280 (text only, pill 6135); cta-R0-1280.png.

F2 [claim] OBJECT: "not strongest" at 651 rests on the index. Ink x contrast ignores type weight (CTA 600, pill 400); cta-R0-651.png shows near parity.

F3 [premise] OBJECT: no source says the CTA should outrank the install pill; the evidence assumes it.

F4 [claim] PASS: accept C1 over C2. C1 beats the pill at all four widths; 5.44:1 reproduces with #f7f4ee. C2 is unmeasured against the headline.

F5 [defect] PASS: the Tab inversion is real at 651 and 900. Tab table; cta-R0-651.png; index.html lines 46 and 48.

F6 [premise] PASS: no order declaration was removed since f5c790c.

F7 [defect] OBJECT: the Tab figures cannot be reproduced from 0235333; tools/tab_probe.py is uncommitted and HEAD's copy lacks --sequence.

F8 [claim] PASS: accept T10 over T2e. T10 keeps every stop in order and in the fold; T2e leaves about 230 px blank.

F9 [claim] OBJECT: the Tab sweep omits the 1000 and 1001 px band edge.

Requested change: commit the --sequence mode; sweep 1000 and 1001 px; confirm the intended primary action before M44.
