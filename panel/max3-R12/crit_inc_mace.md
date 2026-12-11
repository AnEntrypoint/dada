Anchor used: The forced-colours captures of /what/, /range/ and /install/ (r12-forced-*-1280.png), and the focus rule `a:focus-visible,button:focus-visible{outline:3px solid var(--red-deep);outline-offset:5px}` at web/style.css line 2.

Observed:
- r12-forced-what, -range and -install-1280.png: text stays legible under system colours; the pill and the command box keep their borders; range's heading and paragraphs gain white block backgrounds, still readable.
- No focus-ring capture exists for any tab stop. Evidence "Not changed" says visibility "rests on the CSS rule".
- Light focus colour #b83220 on paper #f2efe6 computes to about 5.2:1 from the CSS values.
- r12-home-375.png: "Five outputs / 52 seats / How they connect" sit in one row with roughly 16 px gaps. Evidence reports under24 [] at both widths, which measures size only.

Findings:
F1 [defect] The named focus-visibility check after a real Tab press is not performed: no screenshot of any stop, only the CSS rule.
F2 [premise] Evidence has no adjacent-target spacing measurement, so the 24 px spacing duty is unverified.
F3 [claim] Light-mode focus ring meets 3:1 on paper; the dark showcase band uses an override (#ffd49c) that is unmeasured.
F4 [claim] The forced-colours home capture is from R11, and R12 changed the home lede, so it is stale.
F5 [claim] Graph colour on /what/ is backed by text: each bar row carries a named cluster label (e.g. "APOLLONIAN ORDER").
F6 [premise] Range caption says reduced motion "holds it still"; no reduced-motion capture is listed to show it.

Verdict: OBJECT (F1 is my named check and it is not done; the forced-colours and colour-plus-text checks hold).

Requested change:
F1: capture Tab-press focus rings at 1280 for the masthead links, pill, hero CTA, one /what/ jump link and a footer link.
F2: measure edge-to-edge distance between adjacent targets in the 375 hero-summary row and the /what/ jump links.
F3: capture a focus ring on the showcase band.
F4: recapture r12-forced-home-1280.png on the R12 copy.
F6: capture range under reduced motion, or cut the caption claim.