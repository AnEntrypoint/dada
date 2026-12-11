# Critic: Inclusion (Mace), max-R20b

Anchor used: The Principles of Universal Design (Mace et al.), checked against WCAG 1.3.2, 2.4.3, 2.5.3, 2.5.8 and 1.4.3.

Observed: DOM order is h1, description, CTA, detail, summary, figure (index.html:36-51). Reduced-motion probes: at 375, 390 and 430 visual order equals DOM order. At 700 and 800 it does not: the picture sits above the detail (doc y 545 against 1023 at 700; 555 against 1093 at 800) because style.css:324 gives the figure order 3 and the detail and summary orders 4 and 5. Real Tab presses at 700 x 812 run CTA (485), detail link (1025), summary links (1107), then the caption link (984), which is visually above the detail.

Findings:
F1 [defect] Band 651-1000px: visual order is CTA, picture, caption, detail, summary; DOM order is CTA, detail, summary, picture (style.css:324, measured at 700 and 800).
F2 [defect] Focus order follows the DOM, so the caption link "READ A REAL CRITIC VERDICT" is focused last although it sits above the detail link (real Tab at 700; same cause as F1).
F3 [claim] Phone order passes: DOM equals visual at 375-430 (style.css:397).
F4 [claim] Names pass: summary link "52 critics" has aria-label "52 critics: each arguing from its own books" (index.html:48), which contains the visible words (2.5.3). The hidden caption twin is display:none (style.css:127).
F5 [claim] Targets pass: nothing under 24 px at 375 or 1280. The only element under 44 px tall is the inline "five stop conditions" link, 154 x 20 (index.html:46), covered by the 2.5.8 inline exception. Desktop summary links are 24 px tall with 40 px gaps.
F6 [claim] Focus and contrast pass in both schemes: real Tab shows a 3 px solid ring on every hero link (5.2:1 light, 6.39:1 dark). Contrast preset n=0 at 375 and 1280, light and dark (dark on a scratch copy).
F7 [premise] Forced colours not verified: measure.py cannot emulate them; rules exist only at style.css:321 and :333.

Verdict: OBJECT

Requested change: delete the order declarations in the 1000px block (style.css:324) so the tablet band follows the DOM, as the phone block does (style.css:397). The picture then falls below the summary at 651-1000; the choreography owner must accept that. Re-run the order probe at 700, 800, 900 and a real Tab pass. Do not reorder the DOM: at 1001+ the figure is in the right column and must follow the left column.
