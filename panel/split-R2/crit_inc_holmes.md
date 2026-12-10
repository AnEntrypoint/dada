Anchor used: *Mismatch: How Inclusion Shapes Design* (Kat Holmes) — exclusion is a person–design mismatch, often situational; a fix for one extends to many.

Observed: Own runs: `measure.py --preset mobile --page what/index.html` @390 tiny/under44 `n=0`; `--preset structure --page install/index.html` @390 headings H1,H2,H2,H2. Evidence: contrast `n=0` all pages, floor PASS 12/12.

Findings:
- F1 [defect] Discharged — every masthead now lists “Where it applies” (web/index.html:32, web/what/index.html:32); what/range/install mark the current page with an `aria-current="page"` span, no self-links.
- F2 [defect] Adapted, trade accepted — 42 graph links now carry “name — work (author), graph line N” aria-labels; visible surnames unchanged but sit under printed work titles. Residual duplicate labels (Samara ×3, Müller-Brockmann ×2) share identical hrefs, so the cost is redundant stops, not misdirection or meaningless names.
- F3 [defect] Discharged — Install 03 is now `<article><h2>` (web/install/index.html:70), restoring heading navigation to the success test.

Verdict: PASS

Requested change: none. (Optional later: collapse identical duplicate links.)
