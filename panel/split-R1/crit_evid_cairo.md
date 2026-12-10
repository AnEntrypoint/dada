Anchor used: *How Charts Lie* (Alberto Cairo) — every printed figure must be reproducible by a reader from its stated source and scope, with no case silently omitted.

Observed: Re-ran tools/measure.py per page, check_floor.py (4 pages), check_links.py, and counted graph/seat files. Evidence matched; no prompt fact contradicted.

Findings:
- F1 [claim] True: cross total:0 @1280/375; contrast n:0 @390/1280 on all four pages (dark what n:0); overflow past:[] all; install state hidden:0; floor PASS 12/12 @360/390/430 all pages; check_links OK: 4 pages.
- F2 [claim] True: hero img bottom 708, caption/summary 728 @1280; caption 779, margin 33px @375x812 (scope printed web/what/index.html:89). Counts reproduce: 52 critic nodes/files, 50 distinct authorities (Pater, Shklovsky twice), 12 canon works, 7 sources in 10 blocks, 16 of 52 seat spans, 4 of 19 compliance rows (SKILL.md).
- F3 [defect] Range unreachable: zero internal links to range/ from the other three pages; every masthead (web/range/index.html:32) links only What and Install — reachable denominator 3 of 4 pages.
- F4 [defect] Range h1 (web/range/index.html:39) enumerates four kinds, omitting Editorial, included in its own meta (:17) and body list (:46) as fifth — truncated set reads exhaustive.

Verdict: OBJECT

Requested change: F1-F2 none. F3 add Range to every masthead nav. F4 add Editorial to the h1 enumeration (or mark it non-exhaustive).
