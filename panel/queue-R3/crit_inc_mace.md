Anchor used: the hero summary row at 1001 to 1280 px (.hero-summary links, 24 px boxes, a:focus-visible 3 px ring, 5 px offset), read against the Tab captures and the forced-colors block at 2d92dd5.

Observed: stop-07-1280.png and stop-10-1280.png show a clear red ring on "Five outputs" and "Read a real critic verdict". r3-after-1050.png shows line 2 opening with "·" before "How they connect". Evidence table: 1050 boxes 24 px tall, 2 px row gap. style.css forced-colors block: outline 3px Highlight on a:focus-visible; border CanvasText on .pill and .hero-cta.

Findings:
F1 [premise]: forced-colours is neither captured nor measured in the evidence; this check rests on the CSS block alone.
F2 [claim]: WCAG 2.5.8 holds at 1001 to 1280 px: 24 px targets, 26 px pitch; the 24 px spacing circle clears the next box by 2 px.
F3 [defect]: the 1050 capture shows a dangling separator opening line 2, so the evidence's "separators sit with their links" fix does not remove the visible problem.
F4 [defect]: at 1001 to 1099 px the 8 px ring reaches 6 px into the next row's box across the 2 px gap; no Tab capture at 1050 shows it clear.
F5 [defect]: range/index.html dark "DADA" span is 3.03:1 at 390 px, failing "in every mode" (pre-existing, outside the queue).

Verdict: OBJECT

Requested change:
F1: capture forced-colors at 390 and 1280 after a real Tab press.
F2: none.
F3: stop the separator from leading a wrapped line; recapture 1050.
F4: capture a Tab press on "Five outputs" at 1050; raise the row gap to 8 px or use the 44 px target used at 651 to 1000 px.
F5: pass 4.5:1 in dark, or record the exception.
