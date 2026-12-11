Critic: Inclusion (Mace), R23 tablet band 651 to 1000 px

- Anchor used: Mace et al., The Principles of Universal Design: Principle 7 (Size and Space for Approach and Use: reach and operate whatever the mode) and Principle 5 (Tolerance for Error: minimise unintended consequences of an action).
- Observed: style.css line 44 puts CTA (row 2) and summary links (row 5, min-height 44) in column 1 and the picture in column 2, now bleeding to the viewport edge. Line 314: `.hero-art:hover picture,.hero-art:focus-within picture` moves the picture translate(-26px,10px), rotate, scale(1.05); only prefers-reduced-motion cancels it (line 315). Line 321 sets a 3px Highlight outline in forced colours. In light mode the ring is red-deep, 3px, offset 5 (the #ff6a4d override at line 184 is in the dark block).
- Findings:
F1 [defect] The picture grew 17% and moved beside the CTA column, but the focus-within shift (about 36px left with scale) was not re-measured. Focusing the caption link may slide the picture over CTA or summary links at 651 px. The evidence holds no measurement of this.
F2 [premise] The evidence calls the focus-jump check "0", which is a DOM-order check. My named focus-visibility check after a real Tab press is unverified (caveat 5), so no ring is shown to be visible.
F3 [claim] Forced colours is covered only by the CSS at line 321. No capture exists.
F4 [claim] The caption link has no 24 px target rule in the band (line 214 starts at 1001 px). The evidence gives no measured size or spacing for it.
- Verdict: OBJECT
- Requested change: F1 measure the picture box against the CTA and links with the caption link focused at 651, 800 and 1000 px. Cancel the focus-within transform in the band if they overlap. F2 and F3 capture a real Tab press and a forced-colours render. F4 measure the caption link, and set min-height 24 in the band if it is under that.