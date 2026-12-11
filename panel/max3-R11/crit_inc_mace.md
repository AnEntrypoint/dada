# Critic: Inclusion (Mace), R11

- Anchor used: the focus-ring rule `a:focus-visible` (web/style.css:2, 3px #b83220, offset 5px) and its forced-colours override (style.css:321, 3px Highlight), tested on the home, what, range and install pages as changed in R11.
- Observed: r11-forced-home-1280.png keeps link underlines, boxes the build chip and caption, and keeps text legible. r11-home-375.png shows What, Range and Install at 44 px. r11-what-375.png boxes the RULES chips and sets "informs" in bold with an arrow. The focus ring is computed from the CSS hex values (about 5.2:1 on #f2efe6), not from a capture.

Findings:
F1 [defect] No focus ring was captured after a real Tab press: the evidence records 13 stop values and no per-stop screenshot at 1280 or 375, so visibility rests on the CSS rule alone.
F2 [defect] Forced colours were rendered for the home page at 1280 only; what, range and install (dark band, pre code block, trav-bars) were not shown in forced mode.
F3 [claim] Reduced motion is CSS-only (style.css:26 removes animations); no capture shows the beat-end content visible at once under it.
F4 [claim] WCAG 2.5.8: targets under24 is empty at both widths; the inline links in the hero text are exempt as inline text. This holds on the evidence's measure, which I did not re-run.
F5 [claim] Colour plus a second channel holds in the screenshots: the red "push back." keeps its italic and size, RULES chips are boxed, "informs" is bold with an arrow.

Verdict: OBJECT

Requested change:
- F1: capture a focus-ring screenshot for each of the 13 stops at 1280 and 375, including the stops on the dark band where the ring is #ffd49c.
- F2: capture forced-colours shots of what, range and install at 1280.
- F3: capture home at 375 with reduced motion emulated.
- F4, F5: none.
