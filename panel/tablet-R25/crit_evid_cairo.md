Critic: Evidence (Cairo), R25

- Anchor used: Cairo, How Charts Lie, ch. on "how to read a chart" and sources: a number is only honest if a reader can reproduce it and its scope (what was measured, what was not) is stated.
- Observed: evidence-r25.md table against style.css line 44 (max-width:182px, display:block at 800 px and below) and index.html; r25-651.png (button 29 to 211 px, 58 px tall, matches 182 x 58); r25-forced-651.png; tab order in index.html (skip link, wordmark, What, Range, Install pill, CTA = sixth press, matches). Gaps 8, 55, 10, 40 px follow from the table's own edges. "52 seats" matches web/what/index.html line 128 (not recounted here).
- Findings:
F1 [claim] "Caption moves down 23 px at every band width": 760 px has no "was" value and 801 none either; the claim covers four measured widths (651, 800, 900, 1000).
F2 [claim] Forced colours: line 321 boxes .pill and the figcaption span, plus .build-chip; it names no "masthead nav". The screenshot shows the Install pill and OPEN SOURCE EDITION boxed.
F3 [claim] "The caption link keeps its outline": in r25-forced-651.png the link is underlined, not outlined; line 321's outline applies only to :focus-visible, which that capture does not show.
F4 [premise] "Focus overlap none" is a box measurement of a hover/focus transform at reduced motion; the scope is stated, no change needed.
- Verdict: PASS
- Requested change: F1 say "at the four measured widths"; F2 name the pill and the build chip; F3 say "underlined; outline only when focused".