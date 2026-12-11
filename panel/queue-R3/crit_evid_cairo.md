Critic: Evidence (Cairo), R3

Anchor used: web/index.html:42, the hero sentence "revises until its checks hold", checked against SKILL.md:18 and the meta description at web/index.html:17.

Observed: Reran tools/measure.py at 651, 800, 1050 and 1280 px (fold 800). Summary link heights are 44, 44, 24, 24; the caption is display none at 1050 and block at 1280; the detail box is 422x45 at 1280. All match the evidence table. The 52 seat files (skills/dada/seats/crit_*.md) match "52 seats". The stop wording matches README.md:28 and web/what/index.html:44. Polish S3 is one quiet round (SKILL.md:62).

Findings:
F1 [claim] The hero states the stop as "until its checks hold" and drops the incomplete branch that index.html:17 and SKILL.md:18 state. "Checks" is undefined on the first screen.
F2 [defect] Evidence, dark contrast: the range/ "DADA" span is 3.03:1 at 390 px against 4.5:1. It is pre-existing, logged and unfixed, so the shipped site fails its own check on that page.

Verdict: OBJECT

Requested change: F1: say "until five stop conditions hold, or it reports the run incomplete" in hero-description, or link the sentence to what/#finish. F2: fix the span colour in range/, or record it as an open floor row in the run log.
