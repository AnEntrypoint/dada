Anchor used: The Principles of Universal Design (Ronald Mace et al.) — size/space for approach and use, perceptible information, tolerance for error.
Observed: Own measure.py at 375px: hero-summary links 98/152/98x44px, rows 461-505 and 513-557, rowGap 8px; build-chip 1x1px absolute, clip-path inset(50%), display flex (not none), text retained; nav links 44px high, gaps ~8px (rights 137/207/346). probe-small <13px: n=0 on home, what, range, install at 375px. HTML: ui-bar aria-hidden="true" (range/index.html:53); noscript brief instruction (install/index.html:66).
Findings:
F1 [claim] Phone summary size/space fixed: 44px targets, 8px row-gap (web/style.css:449), was 24px/0px at R1.
F2 [claim] Perceptible information: computed text <13px is 0 on all four pages at 375px (own run), was 6/64/6/13 at R1; evidence-r2.md:7 concurs.
F3 [claim] Equitable use: chip is screen-reader-only at phone widths, still visible 157x44px at 1280px; no information deleted.
F4 [claim] Tolerance for error / intuitive use: decorative ui-bar is aria-hidden with caption carrying meaning; no-JS brief path now printed.
F5 [premise] 24px edge-gap for phone nav remains unmet at ~8px, but premise refuted by recorded trade (DESIGN-LOG Resolutions R1: 2x24px gaps overflow the 360px content box by ~90px; 44px-high targets at 8px fit and floor passes).
Verdict: PASS
Requested change: none.
