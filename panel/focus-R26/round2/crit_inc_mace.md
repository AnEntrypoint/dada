Anchor used: Mace, Principles of Universal Design: focus perceivable and targets operable in every mode. Checked: style.css 44, 96, 106, 107, 157, 321, 402 to 404; index.html 42 to 46; evidence-r26.md. No re-measurement.

F1 [claim] PASS: CTA reaches opacity 1 after a real Tab press at 651 and 375 px (evidence, Keyboard witnesses). Rule: style.css:402.
F2 [claim] PASS: blur no longer restarts the reveal; CTA opacity 1 after blur (evidence, Blur table).
F3 [claim] PASS: style.css:404 reveals the summary and "checks" links through their beat40 parents (style.css:106, 157; index.html:44, 46). hero-description holds no link (index.html:42).
F4 [claim] PASS: links 44 px tall (style.css:44), 16 px column gap (style.css:96), one row at 744 to 788 (evidence, Layout). WCAG 2.5.8 holds.
F5 [claim] PASS: no base opacity:0 rule outside keyframes (grep), so reduced motion leaves text visible.
F6 [premise] OBJECT: no forced-colours witness for the revealed CTA. Its bordered pill at 651 to 1000 px (style.css:44) is not in the list at style.css:321, and evidence checked only the outline.

Verdict: OBJECT on F6; F1 to F5 PASS.
Requested change: forced-colors emulation at 651 and 800 px, CTA border and focus outline visible.
