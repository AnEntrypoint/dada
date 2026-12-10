Anchor used: *Don't Make Me Think* (Steve Krug) — five-second test: "What is this, and what do I do next?" Make clickables obvious; name link destinations; omit needless words.

Observed: R13 rendered: CTA bottom 598px@1280 in fold; caption 779px@375, 33px above fold; contrast n=0; floor PASS 12/12. Source: `.hero .hero-cta` filled red-deep; caption spans link to Panel R1 Arnheim, now naming "PANEL R1 OBJECTION."

Findings:
- F1 [claim] Five-second test passes: eyebrow/description identify a designer-plus-AI-agent skill; one filled CTA is the obvious next step.
- F2 [claim] M22 closes the colour-only links: EOF `.artifact-note a` and `footer>a:last-child` underlined, beating `a{text-decoration:none}`, no later override.
- F3 [claim] Caption destination named on desktop and phone, replacing vague "SEE THE OBJECTION."
- F4 [premise] `cross total:0` covers five scored words only; hero-detail is unscored. R14 §4 states that scope — not whole-hero proof.
- F5 [premise] Shim blocks re-render (quoted in r14). Acceptable only here: R13 base was rendered; underlines are cascade-deterministic; ~619px estimated label < 730px caption@1100; no new figures.

Verdict: PASS

Requested change: F1–F3, F5 none. F4: keep scoped cross wording wherever cited.
