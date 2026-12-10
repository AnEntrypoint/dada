- Anchor used: Alberto Cairo, *How Charts Lie* — every printed figure must be traceable under a stated procedure a reader can reproduce; no misleading claim by omission.
- Observed: Reproduced, settled (`CHROME_ARGS=--force-prefers-reduced-motion`, `tools/measure.py` staged copy), at 1280×800 and 375×812, against `evidence-r10.md:8-16` and `web/index.html:22-23,36`.
- Findings:
  F1 [claim] Folds reproduce exactly: 1280 img x648 w600 bottom664 right1247, caption=summary bottom683, description596, hero801.11; 375 img x72 w215 bottom682 right288, caption738, description443, hero813.03 (raw rects).
  F2 [claim] Identical `sizes` on `<source>` and `<img>` (`web/index.html:23`); measured slots 57.3/58.0/58.5/89.2/46.9% of nominal at 375/500/650/768/1280 match `evidence-r10.md:14-16`, rounding disclosed.
  F3 [claim] Excerpt quote (`web/index.html:36`) is verbatim-whole Arnheim R1 F2; Krug and Cairo glosses match R1 F5 (illegibility) and F6 (4px premise) respectively, correctly kept separate.
  F4 [claim] 74px claim verifies: 812−738.03=73.97→74, labelled "(settled measure)" at `web/index.html:36` under the procedure at `evidence-r10.md:3-5`.
  F5 [premise] "Navy band wholly below the fold" holds: the navy showcase (`web/style.css:183`) starts at hero-bottom 801.11/813.03, below folds 800/812.
- Verdict: PASS
- Requested change: none
