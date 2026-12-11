R2 Critic: Evidence (Cairo): OBJECT

Q1: PASS. Q2: OBJECT. Q3: PASS.

F1 [premise] OBJECT: Correction 1 holds at 651 (cta-R1-stale-651.png shows a stray dot before the verdict link; cta-R2-651.png does not). But cta-R1-stale-390.png and cta-R1-stale-1280.png are byte-identical to cta-R2-390.png and cta-R2-1280.png (md5 4dd076a0..., 801972fe...). The stale label is wrong at those widths.

F2 [defect] OBJECT: Q2 "no stop moves up the page" fails. tab_probe.py --sequence 60 at 651 and 800: "checks" (y 688 / 678) then "Five outputs" (y 676 / 666), a 12 px rise. 390, 1001 and 1280 show none.

F3 [claim] PASS: computed CTA at 390, 651, 800 and 1280 matches the evidence table (bg rgb(184,50,32), text rgb(242,239,230), border-bottom none; 651 box 213x68; 651 summary bottom 765); verdict hidden at 390 (style.css:395).

F4 [claim] PASS: light hover #f2efe6 on #101623 is 15.7:1 (style.css:154). Dark hover is PASS on computed rules only: style.css:396 overrides :186 at equal specificity, later in source. No dark render.

F5 [claim] PASS: "each cite their own sources" rests on SKILL.md:210-211; "or says plainly they do not" rests on SKILL.md:22 and :215.

F6 [claim] PASS: focus outline (style.css:2) #b83220 on #f2efe6 is 5.19:1; "52 seats" matches 52 seats/crit_*.md files.
