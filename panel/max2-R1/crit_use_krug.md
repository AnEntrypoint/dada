Anchor used: Don't Make Me Think (Steve Krug) — five-second test, trunk test, one obvious action, obviously clickable things.
Observed: evidence-r1.md; my tools/measure.py probes at 1280/375, fold 800; web/index.html:46-49, web/range/index.html:39-53, web/install/index.html:32,38-43.
Findings:
F1 [claim] Home passes five-second: "A GRAPHIC DESIGN SKILL FOR AI AGENTS" and description name site/topic; filled CTA 48px @1280 (top 550), 44px @375 (top 339); summary now 3 underlined links (evidence: 0→3), subordinate to pill.
F2 [defect] Home first screen still has two ink pills — nav "Install the skill" and hero CTA, to different destinations — so no single obvious action.
F3 [claim] Range passes trunk/action: internal CTA ../install/ 44px, top 447 @1280 / 571 @375; 5 specimens, .range-uses 0, first specimen top 556 @1280, in fold.
F4 [defect] Install desktop CTA is below fold: top 1085 @1280 vs 449 @375; the only pill in desktop first screen is nav span.pill aria-current, a non-link that looks clickable.
F5 [defect] Install trunk topic fails: eyebrow "TAKE THE WORK FURTHER" + h1 "Bring your own ambition" name neither install nor DADA with masthead covered.
F6 [claim] Install Copy buttons revealed: my probe hidden=false, "Copy setup/Copy brief" at 1280/375; noscript copy path printed (evidence).
Verdict: OBJECT
Requested change: F2 demote home nav pill to a text link; F4 pull install CTA into desktop first viewport and stop styling current nav item as a pill-button; F5 make eyebrow/h1 say "Install DADA".
