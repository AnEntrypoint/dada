Anchor used: How Charts Lie (Cairo): every figure traceable, reproducible by a reader, no scale or omission that misleads.

Observed: re-ran tools/measure.py --web /config/dada/web myself. Folds, overflow, contrast and dark simulation under CHROME_ARGS=--force-prefers-reduced-motion; cross without it; classic scrollbar with --scrollbar --fold 800.

Findings:
F1 [claim] Reproduces. Fold rows (image width / image bottom / caption bottom / void): 360x740 222/722/799/-59; 375x812 231/728/805/+7; 390x844 240/711/788/+56; 430x932 265/728/805/+127; 900x800 819/1115/1148/-348; 1001x800 532/616/636/+164; 1280x800 680/715/735/+65; 1440x900 765/772/792/+108. Document scroll equals client in all eight.
F2 [claim] Reproduces. Overflow 0 at 360, 375, 390, 430, 900, 1001, 1280, 1440. Classic scrollbar: 1280 scroll/client 1265/1265; 1440 1425/1425.
F3 [claim] Reproduces, to rounding. At 1280 with the scrollbar the picture box right edge is 1265.7 against client 1265; .hero is overflow-x: clip (style.css .hero rule), so no sideways scroll.
F4 [claim] Light contrast reproduces: fails [] at 375 and 1280; the #9a9a9a fixture on .hero-detail gives n 2 at 2.45:1. The phrase "dark rules rewritten under @media all" matches nothing: no "media all" in web/. The dark rules sit under @media (prefers-color-scheme: dark) (style.css:177, 192, 195, 248, 320). Applying those 19 rules by script (no flag switches the scheme here) gives fails [] at 375 and 1280.
F5 [claim] Cross without reduced motion: total 0 at 375, 390, 900, 1001. Reproduces.
F6 [defect] The 70% phone rule is on the img, not the picture: .hero-art picture is 330 px (style.css:390, width 100%; img 231 px). The 15 earlier phone picture-width declarations (style.css:97, 98, 101, 103, 120, 121, 123, 125, 127, 133, 135, 167, 168, 169, 367) never apply. The "24 to 7" count holds for img (7 rules), but picture still has 25 rules.
F7 [claim] what/index.html:159 "7px inside the fold, caption bottom 805": reproduces (812 minus 805).

Verdict: OBJECT. Every figure reproduces; two traceability fixes remain.

Requested change: (1) In evidence-r20c.md and the run record, replace "@media all" with "@media (prefers-color-scheme: dark)" and say dark was checked by applying those rules, not by a flag. (2) Delete the 15 dead phone picture-width declarations listed in F6, or name style.css:390 as the rule in the record; the folds do not change.