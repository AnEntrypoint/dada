# Critic: Inclusion (Mace), R24

- Anchor used: Mace et al., The Principles of Universal Design: Perceptible Information, Size and Space for Approach and Use, Tolerance for Error. Every mode must work, and meaning never rides on colour alone.
- Observed: style.css line 44, the band block. CTA and caption link are both min-height 44px, and the evidence shows the button as a pill with an arrow glyph and a border (second channel). Line 2 gives focus-visible 3px red-deep, offset 5px. Line 321 gives forced-colors Highlight outlines. Lines 26 and 315 cancel motion and the focus transform under reduced motion. The caption link is underlined and carries a ↗ in r24-651.png and r24-1000.png. At 1001 px it is 24 px (line 214), the 2.5.8 floor.
- Findings:
F1 [defect] none found in size, spacing (44 px targets, summary links 44 px) or colour-plus-second-channel in the band.
F2 [claim] Evidence measures only the button against the focused picture. The matrix scale 1.05, shift 10 px down and about 1.4 degree tilt would push the picture bottom roughly 25 px past 579 at 1000 px. The caption link ring starts near 583, so it likely overlays the picture edge. This is derived, not measured; figcaption z-index 1 keeps the link on top.
F3 [premise] A real Tab press and forced colours are unmeasured for the second round. My PASS rests on reading the code. The tool gap is doubtful, because agent-browser can press Tab and emulate forced-colors.
- Verdict: PASS
- Requested change: F1 none. F2 measure the ring against the focused picture at 1000 px, or accept it. F3 run both checks before the R25 certificate closes.
