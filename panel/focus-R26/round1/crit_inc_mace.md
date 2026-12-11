Anchor used: Mace, The Principles of Universal Design: tolerance for error, perceptible in every mode.
Observed: web/style.css line 402 (CTA reveal); lines 44, 106, 157 (651 to 1000 px band).

F1 [defect] OBJECT: line 402 suspends the CTA's beat-settled animation only while :focus-visible matches. On blur, line 107 restarts it, so the CTA returns to opacity 0 for about 0.68 s. From the cascade; not run in a browser.
F2 [defect] OBJECT: the same invisible-focus gap remains for the "checks" link (line 157, beat40) and summary links (line 106, beat40). Their opacity sits on the parent, so a child rule cannot reveal them; a :focus-within rule on the parent is needed.
F3 [premise] OBJECT: focus was set by element.focus(); no real Tab press is witnessed (evidence, Changes 1).
F4 [claim] PASS: forced-colours ring intact; line 321 a:focus-visible outline Highlight untouched.
F5 [claim] PASS: targets 44 px (line 44); 16 px column gap (line 96); WCAG 2.5.8 holds without the spacing exception.
F6 [claim] PASS: DOM and focus order unchanged (index.html lines 43, 46).

Verdict: OBJECT (F1, F2, F3). Requested change: stop the blur restart, reveal focusable band links at parent level, witness with a real Tab press.
