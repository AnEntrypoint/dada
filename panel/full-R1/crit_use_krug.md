Anchor used: Krug, Don't Make Me Think (five-second test; first action visible).
Observed: hero CTA "See what your agent gets" (index.html line 43) is the only filled action on the first screen.
Verdict: OBJECT (evidence currency and hover wording; design passes).
F1 [claim] OBJECT: cta-R1-651.png and cta-R1-forced-651.png show a stray "·" before "Read a real critic verdict ↗". The working tree renders none (index.html line 46 has no separator; fresh measure.py render at 651 px confirms). Evidence line: "Screenshots".
F2 [claim] OBJECT: hover text #ff6a4d applies only under @media (prefers-color-scheme: dark) (style.css line 186). In light mode hover stays #f2efe6 on #101623, about 15.7:1. Evidence line: "Contrast and states", hover bullet.
F3 [defect] PASS: one solid pill with one label and one target at 390 and 1280. Evidence line: "Measured" table, CTA rows.
F4 [claim] PASS: #f2efe6 on #b83220 is 5.19:1, matching 5.20:1. Evidence line: "Contrast and states", first bullet.
Q1 (M44): PASS, subject to F2's wording.
Q2 (M45): PASS. The fresh 651 px render shows one visible verdict link in DOM order; F1 concerns only old screenshots.
Q3 (other objections): OBJECT, on F1 and F2. No finding rests on R0.
