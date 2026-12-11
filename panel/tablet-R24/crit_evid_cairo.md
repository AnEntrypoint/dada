# Critic: Evidence (Cairo), round R24, tablet band 651 to 1000 px

- Anchor used: Alberto Cairo, How Charts Lie: a figure is honest only if the reader can reproduce it from stated sources. Applied to the evidence file's own numbers.
- Observed: evidence-r24.md against web/style.css line 44 and web/index.html lines 43-50. Re-derived, not re-measured:
  - CTA rule, 182 px cap to 800 px, dark #ff6a4d and caption-link rule are all on style.css line 44. The specificity claim holds: no !important on hero-cta.
  - Red-deep #b83220 on #101623 computes to 3.03:1, as stated. #ff6a4d computes to 6.39:1.
  - "52 seats" matches 52 persona entries in skills/dada/seats/personas.json.
  - The caption link target exists on origin/main.
- Findings:
  - F1 [claim] "The caption moves down 22 to 53 px": every row of the table gives 23 px (489 to 512, 551 to 574, 571 to 594, 612 to 635). 22 and 53 appear nowhere.
  - F2 [claim] "Closest: 801 px, 10 px" is contradicted by the file's own figures: at 651 px the button ends at 211 and the picture starts at 219, a gap of 8 px.
  - F3 [claim] Change item 3 mixes units: "213 px wide ... reaches 243 px". 213 is a width and 243 is a right edge (left edge about 29 px, not stated). A reader cannot reproduce it.
  - F4 [premise] The dark contrast gate (evidence caveat 3) runs on a rewritten copy; the live scheme is unmeasured. This is disclosed, so it is a limit, not a defect.
- Verdict: OBJECT (evidence wording only; the code claims hold)
- Requested change:
  - F1: write "23 px at every band width".
  - F2: write "closest 8 px at 651 px".
  - F3: state the left edge and give edges, or widths, consistently.
  - F4: none.
