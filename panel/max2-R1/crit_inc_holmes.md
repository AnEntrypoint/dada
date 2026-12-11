Anchor used: Mismatch: How Inclusion Shapes Design (Kat Holmes) — a mismatch between person and design, not a user fault; fixing it for one group extends to many.

Observed: My tools/measure.py probe @375x812: what/ #outputs, #graph, #seats present, jump-links 44px high, 13px. Install --nojs: both copy buttons display:none, command visible, noscript instruction under it, brief visible. Range under --force-prefers-reduced-motion: motion spans static, opacity 1, all three words shown. Contrarily, summary links measure 24px high, the chip is display:none, and 12px leaf texts persist (home/range 4, what/ 46, install 11).

Findings:
F1 [defect] 12px remains for nav links, footer Source, what/ spec spans and install code (computed probe @375), despite the 13px rule at web/style.css:238 — low-vision readers are still mismatched.
F2 [defect] Home .hero-summary links are 24px high @375 (web/style.css:402; row-gap:0 at <=650px, :437), unlike what/ jump-links at 44px — a phone/motor mismatch.
F3 [defect] "OPEN SOURCE EDITION" chip is display:none at <=650px (web/style.css:437); zoom/phone users lose that hero label, the footer carrying only "Open source".

Verdict: OBJECT

Requested change: F1 computed >=13px for every visible leaf text on all four pages. F2 restore >=44px summary-link height at phone. F3 give the edition label a phone equivalent, in hero or footer verbatim.
