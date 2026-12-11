Verdict: OBJECT on the current CTA; accept C1 with a forced-colours fix and T10 after a focus capture.

F1 [defect] OBJECT: The CTA is not the strongest action at 1280 or 390 (13px text-only, style.css line 327) beside the masthead pill. Table rows 1280, 390; cta-R0-1280.png, cta-R0-390.png.
F2 [claim] PASS: I accept C1; it beats the pill at all four widths. Correction: #f2efe6 on #b83220 is 5.20:1, not 5.44; both pass 4.5:1.
F3 [defect] OBJECT: C1 lacks a forced-colours fallback. The CTA is .text-action.hero-cta (index.html line 43), so the .pill rule (style.css line 321) misses it.
F4 [defect] PASS: The Tab inversion at 651 to 1000 px is real; cta-R0-651.png shows the verdict link above the summary, reached after it (Q2).
F5 [claim] OBJECT: T2e needs negative margins and leaves about 230 px blank. I accept T10: correct order at every width, all stops in the fold.
F6 [premise] OBJECT: No focus-ring check covers any stop. T10's second summary row sits 2 px away (style.css line 96), inside the focus ring reach (line 2). Capture focus at 651 and 900 first.
F7 [claim] PASS: CTA and summary links are 44 px minimum (style.css lines 96, 327), so WCAG 2.5.8 holds.
