# Critic: Inclusion (Mace), R10-HEAD

- Anchor used: web/style.css focus and forced-colours rules (lines 2, 321, 333), and the 375 px cross-preset instant in evidence-r10b.md.
- Observed: Screenshots r10b-home-1280, r10b-home-375, r10b-what-1280, r10b-range-1280, r10b-install-375 read. Underlined links (home "checks", "Five outputs"), bold red "informs"/"basis of" with boxed RULES tags (what-1280), bold current-page nav (range-1280, install-1280). Copy buttons are hidden until JS runs (install/index.html); the commands stay as text.
- Findings:
F1 [premise] Named focus check: no real Tab-press capture is in the evidence. The CSS focus ring (3px solid #b83220, offset 5px) is 5.2:1 on paper by my arithmetic from the CSS values, but no focus stop was observed.
F2 [premise] Named forced-colours check: style.css:321 and :333 set CanvasText borders and Highlight outlines, but no forced-colours render is in the evidence.
F3 [claim] WCAG 2.5.8: evidence "under24 []" at both widths; mark-link min-height 44px and hero-summary links 24px. Spacing exception not needed on the measured set.
F4 [claim] Colour is never the only channel in the screenshots: underline, weight, boxed labels, text labels.
F5 [premise] At 375 the detail word enters over 4116 px of ink at 1.28:1 for one instant. The evidence says visBad 0 but does not define "visible". No reduced-motion cross run exists, although style.css:26 turns animations off.
F6 [premise] Evidence cites HEAD 0235333; HEAD is 8c1486c. web/ is unchanged between them (empty diff), so the artifact judged is the same.

- Verdict: OBJECT
- Requested change:
F1: capture a real Tab sequence at 1280 and 375 with an outline screenshot per stop.
F2: render forced colours for home and install and record it.
F5: define the visibility threshold and run the cross preset under reduced motion.
F6: correct the HEAD in evidence-r10b.md.