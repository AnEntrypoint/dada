- Anchor used: Alberto Cairo, *How Charts Lie* — figures mislead by omission and untraceable sources; every printed number must be reproducible from its shown source, contexts and limits stated.
- Observed: evidence-r2.md:11-12,16-20,23-33 remeasured on staged copy via tools/measure.py; legend web/index.html:37 audited against skills/dada/references/anchor-graph.md:108-119,297-302 and skills/dada/scripts/pick_panel.py:82,114-119.
- Findings:
F1 [defect] Legend imprint "MIT PRESS 2023" (index.html:37) appears nowhere in linked graph line 115 (anchor-graph.md:115, title/editors only) — a reader following the link cannot reproduce it.
F2 [claim] "2 FROM OUTSIDE THE WESTERN CANON (TANIZAKI, ESCOBAR)" (index.html:37) is unmapped in graph tags (`:::lens`, anchor-graph.md:297-298); classification is asserted, not traceable.
F3 [claim] "PANEL SIZE SET BY pick_panel.py" is directionally true (pick_panel.py:114-119 derives size from mode/run-type/required seats or `--size`, pick_panel.py:82) but omits those governing inputs; no numeric bound is printed, as evidence-r2.md:29 states.
F4 [claim] Fold figures reproduced exactly on rerun: 1280 img 657/1175, caption 690/1208, hero 753; 375 img 707/281, caption 756 (evidence-r2.md:11-12); overflow 0 at 1440/390 and cross total 0 at 768/375 verified; perf 169/70 KB vs printed ~168/~69 KB (evidence-r2.md:20) — single-shot, conditions disclosed evidence-r2.md:5-8.
F5 [claim] Legend counts verify: 10 blocks, 7 distinct (Samara×3, Müller-Brockmann×2); 12 `:::canon` nodes anchor-graph.md:108-119, blackAnth :115; 52 seat files, 50 distinct authorities (Pater, Shklovsky twice); contrast tokens recompute 15.41, 15.33, 3.48, 5.20, 8.53:1 (evidence-r2.md:30-31).
- Verdict: OBJECT
- Requested change: F1 add MIT Press 2023 to anchor-graph.md:115 or remove imprint from legend; F2 tag/define "outside western canon" in graph or drop classification; F3 qualify panel-size line with mode/run-type inputs. F4-F5 none.
