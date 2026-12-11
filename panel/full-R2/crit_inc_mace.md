R2 Critic: Inclusion (Mace): OBJECT

Q1: OBJECT. Q2: PASS. Q3: OBJECT.

F1 [defect] OBJECT: The focus check is not a real Tab press. Evidence item 6 sets focus({focusVisible: true}), and no focused-state capture exists among the cta-R2 files. The outline rule (style.css line 2: 3px #b83220, offset 5px) is declared, not shown on a keypress. Change: Tab to the CTA and verdict link at 390 and 1280, capture the outline.

F2 [claim] PASS: CTA contrast and size hold. #f2efe6 on #b83220 is 5.2:1 (evidence, final-state figures); 344x48 at 390 (cta-R2-390.png). Forced-colours border visible in cta-R2-forced-651.png (style.css line 316).

F3 [claim] PASS: Dark hover rests on computed values only, as the evidence says. style.css line 396 overrides lines 154 and 186. No dark rendering is relied on.

F4 [premise] OBJECT: The 24 px spacing duty (WCAG 2.5.8) is unmeasured for the summary and verdict links. style.css line 44 sets 44 px height; gaps at lines 96 and 387 are 14 to 16 px; no link-box geometry is in the evidence. Change: measure link boxes at 390 and 800.

F5 [premise] OBJECT (Q3): The cited copy line is wrong. "critics who each cite their own sources" and "or says plainly they do not" sit in web/index.html line 42, not SKILL.md line 211. The supporting rules are SKILL.md lines 211 and 320. Change: correct the pointer.

F6 [claim] PASS (Q2): Tab order matches visual order at 390, 651, 800 and 1280 (cta-R2-*.png): CTA, checks link, summary links, verdict link. Phone reordering (style.css lines 319, 387) keeps DOM and visual order aligned.
