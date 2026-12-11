# Critic: Evidence (Cairo), max-R20b

Anchor used: How Charts Lie (Cairo): every printed figure must be reproducible from the artifact.

Observed (re-measured on /config/dada/web with CHROME_ARGS=--force-prefers-reduced-motion, tools/measure.py):
- Folds reproduce exactly. 375x812: image 231, bottom 728, caption 805, void 7. 390x844: 240, 659, 736, 108. 900x800: 819, 1115, 1148, -348. 1001x800: 532, 616, 636, 164. 1280x800: 680, 715, 735, 65. 1440x900: 765, 772, 792, 108.
- Overflow 0 at 360, 375, 390, 430, 1001, 1280, 1440.
- Classic scrollbar (--scrollbar --fold 800): 1280 client and scroll 1265/1265; 1440 1425/1425; hero picture right edge 1266 at 1280. Reproduces.
- Contrast n=0 at 375 and 1280 in light. Dark rules rewrapped under @media all (20 rules) also n=0. Fixture (#9a9a9a on .hero-detail) gives 2 fails at 2.45:1. Reproduces.
- Cross preset total 0 at 375, 390, 900, 1001 without reduced motion. Reproduces. With the stated flag it errors ("no animation on .hero-art img") and cross_gate.py exits 1.
- check_floor.py: 12/12 hold at 360, 390, 430 (PASS). Summary is one row at 390 and 430; summary/picture overlap 0 at 375 and 390.

Findings:
F1 [claim] Evidence change 4 says the detail sentence "wraps to one line on a phone". Measured: two text lines at 375 and 390 (.hero-detail 47 px, two line boxes).
F2 [defect] The evidence basis says every figure runs with reduced motion, yet the cross figure cannot be reproduced under that flag (preset error, cross_gate exit 1).
F3 [claim] "Phone picture width 70%": style.css:390 sets .hero-art img to width 70% inside a 100% picture; 231 px is 70% of 330 px.
F4 [claim] "Stacked .hero-art img rules from 25 to 7": f274559 has 24 such rules; the working copy has 7.
F5 [premise] P_CONTRAST samples backgroundColor only, so the .hero radial-gradient is never read. The zero result covers flat backgrounds only.

Verdict: OBJECT

Requested change:
- F1: reword to "two lines", or shorten the sentence to one line and re-measure.
- F2: state that cross runs without the flag, or make the preset skip cleanly without animation.
- F3: reword to "image width 70%".
- F4: correct the count to 24.
- F5: state the limit in the evidence file.
- No CSS change is needed for the fold figures; they reproduce.
