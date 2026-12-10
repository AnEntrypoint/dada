Anchor used: Art and Visual Perception (Arnheim) — balance is the interplay of visual weights about a structural skeleton; figure segregates from ground by directed tension, perceived, not computed.
Observed: Eye enters the large h1 (73.728px @1280), is pulled to the filled red CTA (bottom 598), travels right to the image mass (x575 w672 bottom 708), and rests on the shared caption/summary datum 728; navy ground waits wholly below fold. Phone: img x60 w241 bottom 723, caption 779. Order in source: h1, CTA, detail, figure, figcaption.
Findings:
F1 [claim] R13 rendered geometry balances: left headline/CTA mass offsets the right image; the exact 728/723 datum closes the skeleton.
F2 [defect] M22 caption one-line hold is char arithmetic only (~619px est. vs 730px @1100); rendered wrapping would break the datum and the rest point.
F3 [defect] Final state never rendered (Chromium refused, evidence-r14:3-6); the two new underlines (style.css EOF) and lengthened label have no perceived weight — my rendered eye-path duty is undischarged for M22.
Verdict: OBJECT
Requested change: F1 none. F2/F3 re-render M22 at 1100/1280/375 with motion on; confirm caption stays one line on datum 728/723 and underlines read as figure; then this seat passes.
