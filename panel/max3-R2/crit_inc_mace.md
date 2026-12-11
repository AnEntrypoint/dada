# Critic: Inclusion (Mace) (crit_inc_mace) — max3 R2 WHOLE (after M43/M44/M46)

Anchor used: *The Principles of Universal Design* (Ronald Mace et al.) — Principle 4, Perceptible Information (every mode); Principle 6, Size and Space; Principle 7, Tolerance for Error.

Named check — focus visibility, run myself (real Tab presses, headless Chrome via CDP; gm playwriter could not start here — snap Chromium exits 46 — so this fallback, stated per protocol): what/ @1280, 16 Tabs, every stop :focus-visible=true, solid 3px. Light: general rgb(184,50,32) offset 5px, showcase rgb(255,212,156). Dark (emulated): general rgb(255,106,77), showcase unchanged rgb(255,212,156). Forced-colors (CDP-emulated, forced-colors:active=true): all stops solid 3px rgba(5,0,73,0.8) (UA Highlight), showcase included. check_floor.py --web web re-run by me: PASS 12/12 at 360/390/430.

F1 [defect] Print is still illegible in the showcase body — M43 reset only the section and named install descendants (style.css:332). My raster r2-what-print-p1-1.png p1: 01/02 body rows in rgb(213,204,187) (#d5ccbb, .artifact-set p/.spec, style.css:70) = 1.59:1 on white; row numerals/labels #ff997e = 2.08:1; .art-label #d4c69f = 1.70:1. Headings and Cairo box are dark, links now underlined — but the rows themselves carry the content and stay pale because each descendant's own colour beats the inherited section reset. Requested change: print block resets all descendants (e.g. .showcase-section *,.install-section *{color:#111!important}), keep the underline, regenerate and view the rendered PDF proof for every page.

F2 [premise] R1 F2 closed: forced block now names .showcase-section :focus-visible,.install-section :focus-visible{outline:3px solid Highlight} (style.css:333, after the 0,2,0 rivals) — verified live above, not source-only. Footer/generic named at style.css:321.

F3 [premise] R1 F3 closed as stated limitation: evidence-r2 says forced-colours chips share one CanvasText border and ink/paper/red order rests on caption text alone.

F4 [premise] R1 F4 closed: evidence-r2 states the WCAG 2.5.8 inline-in-sentence exception beside under24=[]; phone nav source now min-width:44px;min-height:44px (style.css ≤650px block), matching the stated post-shot fix.

F5 [premise] Cross @1280 total=1 remains a disclosed transient during sink entrance; settled contrast n=0, reduced-motion run clean. Not blocking alone.

VERDICT: OBJECT
Andon pulled: yes — F1 print body text at 1.59:1 (same anchor as R1).
