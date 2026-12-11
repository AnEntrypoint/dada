# Critic: Evidence (Cairo), R23 tablet

- Anchor used: Cairo, How Charts Lie: a figure is honest only if the reader can reproduce it, and area encodings exaggerate against linear ones.
- Observed: evidence-r23.md table recomputed (all products and +17% correct); r23-651, r23-900 and r23-1000 screenshots (picture reaches the viewport edge; CTA under headline; caption states "ILLUSTRATION, NOT A RUN RECORD"); style.css lines 3, 44, 96, 153, 246, 327, 355; web/index.html hero.
- Findings:
1. [claim] Evidence item 2 says "later rules" at style.css 153, 167, 246 flatten the button form. They come before the rules that do: 327-328 (transparent, 13px, no radius) and 355 (weight 600, red-deep). Cause is mis-cited; no reader could reproduce it from those lines.
2. [claim] "+17%" is area; the picture's width grows about 8% (363 to 392 at 651). Area-only wording overstates the lever (Cairo, area exaggeration); state both.
3. [claim] "13 px text with underline, as on the rest of the site": 355 makes this link bold red, unlike the ink-coloured text-actions elsewhere.
4. [verified] "52 seats" is sourced at skills/dada/references/anchor-graph.md:957; the "checks hold, or says so" limit matches what/index.html:44; the verdict link target exists (panel/max-R16/crit_formal_arnheim.md).
- Verdict: PASS (artifact claims hold; the defects sit in the evidence prose).
- Requested change: F1 cite 327/355 as the cause; F2 give width delta beside area; F3 say "bold red link, 13 px".
