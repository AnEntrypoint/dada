Anchor used: Mismatch: How Inclusion Shapes Design (Kat Holmes) — exclusion is a mismatch between person and design, not a user fault; fixing it for one extends to many.

Observed: Own tools/measure.py probe @375x812 (--fold 812), probe-small own-text leaves: computed <13px n=0 on home, what/, range/ and install/. Home: .hero-summary links 44px high, row-gap 8px, summary height 97px; .build-chip 1x1px, position:absolute, clip-path:inset(50%), overflow:hidden, display:flex, 13px; .hero-detail computed 15px; footer p visible (317x69, 15px) with "AnEntrypoint / Open source edition" (web/index.html:59).

Findings:
F1 [claim] R1 sub-13px text defect discharged: n=0 on all four pages at 375px.
F2 [claim] R1 24px phone summary links discharged: 44px high with 8px row-gap at 375px.
F3 [claim] R1 hidden edition chip discharged: sr-only (not display:none) at phone for screen-reader users, visible footer "Open source edition" for sighted phone users; hero-detail verifies 15px at phone.

Verdict: PASS

Requested change: none.
