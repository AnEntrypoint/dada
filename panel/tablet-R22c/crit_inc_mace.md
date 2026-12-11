Critic: Inclusion (Mace), R22c tablet band

- Anchor used: Mace et al., Principles of Universal Design: Principle 7 (size and space for approach and use) and Principle 4 (perceptible information).
- Observed: style.css:44 sets .hero .hero-summary a to min-height 44px in the band; both rules at lines 96 and 249 (24px) lose to it. Focus rule is solid 3px var(--red-deep) at offset 5px (a:focus-visible); #b83220 on #f2efe6 is about 5.2:1 by my arithmetic. r22c-651.png and r22c-900.png show the summary links with a second channel (underline), and the CTA with an underline and an arrow. Neither screenshot shows a focused state.
- Findings:
F1 [claim] My R2 target-size defect is fixed in the band: 44 px links, with the 2 px row gap irrelevant at that size.
F2 [claim] "Ring ends 8 px before the next link's text": horizontally yes (16 px gap minus 8 px). Vertically, 2 px gap plus about 12 px text inset minus 8 px gives about 6 px by the artifact's own numbers. Still clear of the text, but not 8.
F3 [premise] Forced colours: rules are declared (lines 321, 333) and not witnessed. I do not certify this.
F4 [premise] No Tab-press capture of the ring exists. Declared, not seen, and the evidence says so.
F5 [defect, minor] The caption link in the band has no min-height (only at 1001 px and up, line 214). It is inline text, so the 2.5.8 inline exception applies, but it is below 44 px.
- Verdict: PASS, with F3 and F4 open and honestly disclosed.
- Requested change: F2 correct the figure in the log. F3 and F4 are a forced-colours and Tab capture next run. F5 optional.