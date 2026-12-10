**Anchor used:** Bringhurst, *The Elements of Typographic Style* — as type shrinks, tracking tightens less and leading relaxes; display lines keep clear separation.

**Observed:** My `tools/measure.py` @390 (four pages): home 37.6px, 1.04, −.03em; what 42.3px, 1.04, −.021em; range 37.6px, 1.04, −.021em; install 47px/48.88px = 1.04, −1.41px (−.03em), matching evidence R3/R4. CSS `web/style.css:386` sets ≤650px 1.04 on subpage and install h1s.

**Findings:**
- F1 [claim] Stands: h1 *em*s remain in the Georgia display family; hierarchy unchanged since R2.
- F2 [defect] Discharged: install h1 now ≤650px −.03em/1.04 (was −.055em/.97); what/range multi-line h1s now 1.04 (≥1.02 requested).

**Verdict:** PASS

**Requested change:** F1 none. F2 none.
