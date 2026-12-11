Anchor used: The Society of the Spectacle, Thesis 4 (the image must stand for a lived relation, not for itself).
Observed: evidence-r26.md, "Keyboard witnesses", "Parents at focus", "Animation clock" and "The void under the caption"; web/style.css:402-404; index.html hero summary; 52 crit_*.md files in skills/dada/seats (counted with ls). Browser figures not re-measured.

Findings:
F1 [claim] PASS: focus reveal is witnessed by real Tab keys, not element.focus(); evidence "Keyboard witnesses": opacity 1 at focus, three runs at 651 and 375 px.
F2 [claim] PASS: focus-within holds for the parents, not only the links; evidence "Parents at focus, 651 px": .hero-summary 0 to 1, .hero-detail 0 to 1.
F3 [premise] PASS: the 680 ms window is the animation's own clock (evidence "Animation clock"; style.css:22 --fall .68s), which resolves round 1's 1.3 s contradiction.
F4 [claim] PASS: "52 seats" in the hero summary matches the 52 crit_*.md files in skills/dada/seats.
F5 [defect] OBJECT, non-blocking: the 223 px blank above the summary links at 651 px is left open ("not a fix", evidence "The void under the caption"); the band still shows a gap under its caption.

Verdict: PASS, with F5 recorded. Requested change: none blocking; name F5 in the report.
