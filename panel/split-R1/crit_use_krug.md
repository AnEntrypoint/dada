Anchor used: Don't Make Me Think (Steve Krug) — five-second test, trunk test, obvious clickability, cut needless words.
Observed: Home passes five-second: eyebrow/description say graphic-design skill for AI agents; CTA and pill visible. My measure (install, 390x844, reduced motion): nav is What/Install only; "Explore…" at y446, npx command at y745. Href scan, all four pages: no link to range/.
Findings:
F1 [defect] Range is orphaned: no page links to it, its nav omits itself, no current-page signifier — trunk test fails.
F2 [defect] Install's first action distracts: invitation plus "Explore the open source skill" (GitHub) precede the npx command the visitor came for.
F3 [defect] What buries scanning: Panel-R1 excerpt interrupts the five outputs; seat-art links name and "line 327" to the same destination, ~50 links.
F4 [defect] Clickability must be decoded: a{text-decoration:none}; plain "What you get" nav text vs. pill button — not glance-obvious.
Verdict: OBJECT
Requested change: F1 — add Range to every masthead, mark current page. F2 — put command and Copy setup first. F3 — move excerpt out; one link per authority. F4 — give text nav obvious link styling.
