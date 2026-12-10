- Anchor used: Alberto Cairo, *How Charts Lie* — printed numbers need traceable source, method and honest limits; an undefined range misleads.
- Observed: anchor-graph.md:236-287 holds 52 critic nodes, 108-119 holds 12 canon nodes, seats/ holds 52 crit_*.md; tools/measure.py overflow on a staged copy at 1440/390 returned ovf 0, past [], matching evidence-r1.md:13. All #L links in web/index.html:37-38 resolve to the named nodes.
- Findings:
  F1 [defect] "3–7 SIT PER RUN" (web/index.html:37) contradicts pick_panel.py:114-118: adaptive-full defaults to 8, autonomous-full to 9, polish/landing ≥4, --size unbounded; only lean floor is ≥3.
  F2 [claim] "12 CANON WORKS · 1 BY BLACK DESIGNERS" (web/index.html:37): 12 reproducible (anchor-graph.md:108-119), but "1 by Black designers" is stated nowhere; inferred from title/authors at line 115.
  F3 [premise] Link promises "Where the 12… and the one are counted" (web/index.html:37); anchor-graph.md:955-961 counts only seats/authorities/texts, defining neither rule.
  F4 [claim] "7 SOURCES SHOWN" (web/index.html:37) counts distinct sources; page displays 9 blocks with Samara/Müller-Brockmann repeated, denominator unstated.
  F5 [defect] FCP 928/668 ms, 168/69 KB (evidence-r1.md:15) state no throttle, device, repeats or image-candidate rule — irreproducible as printed.
  F6 [premise] Mobile in-fold PASS rests on 4px (evidence-r1.md:29; bottom 808/812); binary fold hides subpixel/scrollbar uncertainty.
  F7 [claim] Verified: 52/50 (web/index.html:37; anchor-graph.md:955-961), five stop conditions (web/index.html:22), absolute canonical/og with existing 1536×1024 PNG (web/index.html:6,23).
- Verdict: OBJECT
- Requested change: F1 replace 3–7 with code rule or delete; F2/F3 print counting rules or soften link; F4 say "7 distinct, 9 shown"; F5 add conditions; F6 print margin with PASS; F7 none.
