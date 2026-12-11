# Critic: Evidence (Cairo), R22c, tablet band, WHOLE round 3

- Anchor used: Cairo, How Charts Lie: a printed range must be reproducible from its own table; omitting the case that breaks it misleads.
- Observed: style.css:44 holds the band block (44 px link, 40 px sink, two columns). style.css:249 still sets 24 px; the .hero prefix beats it. style.css:324 sets .hero-content{gap:16px}, so the removed column-gap was inert as stated. r22c-651.png and r22c-900.png exist.
- Findings:
F1 [claim] Caveat 4 says the CTA is "115 to 152 px lower". The table gives 152 (651), 132 (800), 115 (900), 97 (1000: 556-459). The range omits 1000 px; it is 97 to 152.
F2 [claim] The 700 px row has no "before" value, so no delta there is checkable.
F3 [premise] "Summary grows 40 px" holds at 651 to 900 (59 to 99); at 1000 it is 20 (33 to 53). Caveat 6 is scoped correctly.
F4 [premise] Forced colours and the walk_certificate log are unverified, as disclosed. Accepted.
- Verdict: PASS
- Requested change: F1 correct the log to "97 to 152 px". Others: none.
