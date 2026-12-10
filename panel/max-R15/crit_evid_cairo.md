Anchor used: How Charts Lie (Alberto Cairo) — every figure must be traceable and reproducible; omitted scope misleads.
Observed: web/index.html:23 desktop caption is the 53-char "ILLUSTRATION, NOT A RUN RECORD — PANEL R1 OBJECTION ↗"; its alt begins "MAKE, BREAK, REMAKE." web/style.css:3,238 sets figcaption to 12px mono with letter-spacing .035em.
Findings:
F1 [claim] Arithmetic reproduces: 7.2+0.42=7.62px/char; 53×7.62=404px, below R13's browser-held 76 chars (~579px) in 851px@1280/730px@1100 boxes (evidence-r15:11-17). Shorter text in the same container cannot wrap where R13 did not.
F2 [claim] Deleted prefix is justified: alt carries MAKE/BREAK/REMAKE, and the mobile caption never carried it (web/index.html:23; evidence-r15:9-10).
F3 [premise] Chromium blocker is unchanged (evidence-r14:3-9; evidence-r15:3-5), but M23 is a length-only shortening against a browser-measured comparator; at 1001px the proportional box is ~665px (851×1001/1280), well above 404px (evidence-r15:17).
F4 [claim] Cross claim remains scoped to five scored words, hero-detail unscored, with no whole-hero cleanliness claim printed (evidence-r15:18-21).
Verdict: PASS
Requested change: F1 none. F2 none. F3 none for M23 (browser re-measure when the shim lifts). F4 none.
