# Critic: Usability (Krug), max-R20b

Anchor used: Krug, Don't Make Me Think. Five-second test and trunk test, read at 375 x 812 with the 231 px picture (reduced motion, measured).

Observed at 375: CTA 351-395; detail 411-457; summary 471-568; picture 574-805; fold 812. Nav links read "What" and "Range" (44 px boxes, the nouns hidden: index.html:32, style.css:331). The 375 PNG draws classic scrollbars, so its pixels are about 360 wide; I used the measured 375 boxes.

Five-second test: PASS. The site is named (DADA wordmark, index.html:29). What it is sits in the caption "A GRAPHIC DESIGN SKILL FOR AI AGENTS" (index.html:37) and the audience line (index.html:44). Three things show on the fold: five outputs, 52 critics, how they connect (index.html:48).

Findings:
F1 [defect] Phone nav drops its nouns: "What" and "Range" alone (index.html:32; style.css:331 hides .nav-long at 650px and under). The trunk test fails: "What" does not say what it holds. Change: keep a noun on phone (for example "Outputs" and "Uses"), or show "What you get" in full.
F2 [defect] The visitor must decode before acting: "walk certificate" (index.html:46) is never defined on the page; the stop conditions are defined only on GitHub. Change: "It revises until its checks pass, or says it is incomplete." Keep two lines; the caption has 7 px to spare inside the fold.
F3 [defect] Legibility probe breaks at the text. MAKE, BREAK, REMAKE reads at 231 px, but no line on the fold says BREAK is the critics, and the caption calls the picture "Illustration, not a run record" (index.html:51). The trace stops at MAKE and REMAKE. Change: name the three steps in the detail line (index.html:46), for example "It makes, critics break it, and it remakes until its five stop conditions ↗ hold.", kept to two lines (detail box is 47 px now).
F4 [claim] The one line that says what it is is the 11 px caption (style.css:37, .hero-top at 650px and under). Change: 13 px, the size of the summary row.
F5 [claim] Phone order passes. "How they connect" (524-568) sits 6 px above the picture, which is not the graph it links to (index.html:48). Change: none.

Round 1 status, this seat: Krug F1 (order) resolved, measured. Krug F2 (inline link box 154 x 20) overruled, the sentence-link exemption accepted. Krug F3 (arrow on the detail link) resolved at index.html:46. Krug F4 (caption wording) resolved at index.html:51.

Verdict: OBJECT (F1 to F4). The order and the 805 px caption bottom are sound.
