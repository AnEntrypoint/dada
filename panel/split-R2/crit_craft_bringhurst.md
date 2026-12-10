**Anchor used:** Bringhurst, *The Elements of Typographic Style* — emphasis stays within the family; leading and tracking relax as size falls; proportional faces for continuous reading.

**Observed:** My measure.py runs (@390/@1280, four pages): every h1 *em* computes Georgia 600 (home @390: 37.6px ink, 30.08px red; subpages at h1 size). Excerpt: DM Sans 15px/24.75px, 564px max. Phone h1 leading/tracking: home 1.04/−.03em, what and range 1.00/−.021em, install .97/−.055em. Evidence: floor PASS 12/12, contrast n=0.

**Findings:**
- F1 [defect] Discharged on family; size overrule accepted. Bodoni emphasis is gone (web/style.css:378); measured trade — 1em wrapped “Go further.” and broke datum 728–826, .8em keeps it. Size hierarchy inside one family is lawful.
- F2 [defect] Adapted, residual open. Phone tracking eased (hero −.065→−.03em, subpages −.055→−.021em) and hero leading is 1.04; but what/range leading stays 1.00 and install h1 keeps −.055em/.97 @390, so evidence's “eased per F2” overclaims there.
- F3 [defect] Discharged: excerpt is DM Sans 15/1.65 within 55ch, at the end of what/.
- F4 [claim] Stands: body measure and hierarchy sound, unchanged.

**Verdict:** OBJECT

**Requested change:** F1 none — trade accepted. F2: extend the ≤650px easing to install h1, and leading ≥1.02 on multi-line subpage h1s. F3/F4: none.