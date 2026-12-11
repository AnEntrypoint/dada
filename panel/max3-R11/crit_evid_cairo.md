# Critic: Evidence (Cairo), R11

- Anchor used: the range page poster specimen (web/range/index.html:51, the R11 caption edit "a crop of the home hero plate at poster size") and its crop rule (web/style.css:282), read against the what-page callout that prints the poster's "drawn at 1107 CSS px" figure (web/what/index.html:47).
- Observed: the poster is make-break-remake-v2 (1536x1024), shown with object-fit cover, max-height 440px. Rendered at 1280 with headless Chromium (virtual-time budget), the box runs about 1107 px wide and 440 px tall; only MAKE and BREA are visible, and the caption box covers the lower left. The alt text says "MAKE, BREAK and REMAKE". No screenshot named in evidence-r11.md shows the poster. Screenshot: /tmp/claude-1000/-data-workspace-dada/7ff5991f-c5bb-4586-9a21-5bed9553221e/scratchpad/cairo-range-1280-vt.png.

Findings:
F1 [defect]: The poster's alt text describes REMAKE, which the 440 px crop removes from view; the figure does not match its description.
F2 [defect]: The R11 caption change is unshown: no named screenshot contains the poster, so the change is asserted, not evidenced.
F3 [claim]: The what-page callout states "drawn at 1107 CSS px and 1245 CSS px" from R20c/R21 (runs/dada-gh-pages-max/evidence-r21.md:45), not re-measured this round, and it drops R21's open naturalWidth 1100 vs 1536 caveat.
F4 [premise]: The cross and contrast figures (11.95:1, total 0, 1.28:1, 4116 px) are identical to evidence-r10b.md:28-29 even though R11 change 5 altered the 375 beat; no R11 output file exists, and measure.py needs playwright, which is not installed here, so I could not reproduce them.
F5 [claim]: The motion caption (104 px, 2.8 s, 150 px field, reduced motion holds still) matches web/style.css:288-291; the "52 seats" figure matches skills/dada/references/anchor-graph.md:957. Both verified.

- Verdict: OBJECT
- Requested change: F1: correct the alt text to name only the visible letters, or change object-position or max-height so REMAKE shows. F2: add a range/ 1280 and 375 screenshot with the poster in evidence-r11.md. F3: re-measure the drawn widths this round, or cite them as R21 and drop the unreconciled figure. F4: save the R11 measure output to runs/dada-gh-pages-max3 and state which numbers changed. F5: none.
