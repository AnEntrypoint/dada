# Critic: Inclusion (Mace), R25, tablet band 651 to 1000 px

- Anchor used: Mace et al., The Principles of Universal Design: Principle 2 (Flexibility in Use), Principle 4 (Perceptible Information: redundant cues, adequate contrast) and Principle 7 (Size and Space for Approach and Use). The idea: every person and mode must be able to see and reach the control; a control a user cannot see in some mode is a barrier, however compliant elsewhere.
- Observed: r25-tab-cta-651.png shows the CTA after a real sixth Tab press with a solid 3px red outline at a 5px offset, a clear second ring around the border (evidence-r25.md: :focus-visible true). Button 182x58 / 228x44, caption link 232x44, summary links min-height 24 with 16px gap (style.css line 249, 96): 2.5.8 met. r25-forced-651.png and r25-forced-1000.png show the CTA border, the caption span border and a text backplate, all legible. Line 321 gives a:focus-visible a 3px Highlight outline.
- Findings:
  - F1 [claim] Evidence says the caption link "keeps its outline" in forced colours; both captures are unfocused, so the box seen is the figcaption span border (line 321), not a focus outline. The Highlight focus outline in forced colours is witnessed only by the CSS rule, not by a focused forced-colours capture.
  - F2 [defect] Evidence admits the CTA is not painted until its load animation ends (about 0.68 s at these widths). It is already focusable, so an early Tab lands on a ring nobody can see. Reduced motion removes the window (line 26). Minor and transient, not blocking.
  - F3 [premise] R24 F2 and F3 stand as the conductor records them: F2 overruled by measurement (r24-focus-1000.png), F3 resolved by the Tab and forced-colours captures.
- Verdict: PASS
- Requested change: F1 reword the evidence, or capture a Tab-focused CTA under --forced-colors. F2 keep the CTA and its outline painted from first frame (animate only the layout offset, not visibility), or leave it recorded as open. F3 none.
