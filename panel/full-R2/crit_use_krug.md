R2 Critic: Usability (Krug): OBJECT

Q1: PASS. Q2: PASS. Q3: OBJECT.

F1 [defect] OBJECT: The first screen says one claim twice: index.html:42 ("revises until its checks hold, or says plainly they do not") and index.html:44 ("remakes until its checks hold, or says so"), both visible at 390 (cta-R2-390.png). Cut one.

F2 [claim] PASS: The CTA reads as a control at every checked width. Light hover (style.css:154) is 15.7:1. Dark hover (style.css:396) rests on computed values only. The two-line label at 651 (cta-R2-651.png) is legible: cosmetic. Evidence: "Known trade-off".

F3 [claim] PASS: tools/tab_probe.py --sequence 60 at 360 to 1920 px (11 widths, my run) gives the same 13 stops in DOM order. Apart from the probe's wrap to the skip link, the only upward step is 12 px at 700 ("Five outputs" above "checks"), within one band. Evidence: Tab order paragraph.

F4 [premise] OBJECT: Q3 cites "critics who each cite their own sources" to SKILL.md:211. No such text exists there; it is index.html:42. Correct the citation.

F5 [claim] PASS: "or says plainly they do not" matches SKILL.md:18 and SKILL.md:22.
