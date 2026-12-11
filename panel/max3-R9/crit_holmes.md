# Critic: Inclusion (Holmes) - max3 R9 WHOLE

Basis: runs/dada-gh-pages-max3/evidence-r9.md; live web/style.css (42,589 B, matches the R9 state, carries `@media(min-width:1001px){.hero .hero-art img{margin-left:12%;width:72%}}`, no stray 77.3% rule). My own runs this round, on the live web/ tree, delay 2500:

- tools/measure.py --preset all at 1280 and 375 (375 with fold 812): overflow ovf=0, targets under24=[] tinyText=[], contrast fails=[] n=0, structure dupIds=[] imgsNoAlt=0, cross total=0 at both widths (1280 fall 780 ms, 375 fall 500 ms), mobile ovf=0, under44/under24/tiny/body/inputZoom all 0, h1InFold true. The `state` preset errors on the home page ("no [data-copy] buttons") because it only applies to install/; not a finding.
- Contrast and targets presets on range, what and install at 1280 and 375: n=0 and empty arrays on all 8.
- Relation words (the `.graph-fragment b` "→ informs →" and "→ basis of →" on what/): computed rgb(184,50,32) on paper, 13 px, weight 700. Ratio recomputed 5.20:1, passes 4.5:1. The contrast probe scans `b`, so these are inside the n=0 result. The word "relation" itself appears nowhere in the page source; the relation words are these two fragments.
- check_floor --web web: PASS 12/12 at 360, 390 and 430.
- Geometry at 375 (delay 2500): figcaption bottom 778.5 (fold 812, 33.5 px clear); install `pre` bottom 765.4 (46.6 px clear); hero-detail top 384.2 (inside the fold). All match the evidence. At 1280: figcaption bottom 704.1 (fold 800), H1 right 488.6, sculpture img left 506.0 (gap 17.5 px), matching the evidence.
- Print: all four p1 rasters viewed (r9-print-index, -range-index, -what-index, -install-index). Text extractable (pdftotext), fonts embedded. Hero, identity chips, Cairo box, install command and slogan all read dark on white. Nothing clipped.
- Viewed fresh: r9-home-1280, r9-home-375, r9-install-375, r9-range-375, r9-what-1280.

## Findings

### F1 - note - install `pre` breaks the phone side gutter at 375.
Measured: `.install-steps pre` at 375 has left 4 px, right 335 px (gutter 16 px; text column starts at about 22 px). Cause: `.install-steps pre{transform:rotate(-1.2deg) translateX(-18px)}` (style.css line 341) with no phone override. Visible in r9-install-375: the command box sits almost on the screen edge.
Severity: note. Nothing is clipped, ovf=0, the command text wraps inside its box, and the target and contrast probes pass. The cost is an edge-touching decorative box on a phone.
Demanded change: at max-width 650px set `transform:none` (or translateX(0)) on the pre, so the box stays inside the 16 px gutter. Desktop keeps the tilt.

### F2 - note - rotated `.starter-prompt` extends past the phone gutter.
Measured: `div.starter-prompt` at 375 right edge 365.3 px (gutter line 359.5), left 29.7, top 1359 in the document. Cause: `.starter-prompt{transform:rotate(-2deg) translateX(10px)}` (style.css line 237). It is in the install source, below the first screen, and inside the document width (ovf=0).
Severity: note. Same class as F1.
Demanded change: at max-width 650px, drop the translateX so the rotated block stays inside the gutter. Optional.

### F3 - note, carried - home @375 first screen closes on empty paper below the figcaption (the figcaption is at 778.5 of 812). Not a defect; the phone detail links now sit inside the fold (384.2) as the evidence says. No change demanded.

### F4 - observation for the visual lens (not an inclusion finding) - at 1280 the sculpture image shows a faint rectangular tint edge (about x 400 to 1280, y 262 to 683 in r9-home-1280) against the page gradient. Readable, no effect on any word. Passed to whichever seat owns the hero image.

## Evidence-claim check

Every number in evidence-r9.md that I could re-measure holds: contrast n=0 (all four pages at both widths), targets empty, cross total=0 on this state at 1280 and 375, check_floor 12/12 at 360/390/430, figcaption 778.5 and install pre 765.4 at 375, hero-detail top 384.2, desktop gap 17.5 px. I did not re-derive the palette percentages or the bytes beyond the 42,589 B match.

## Judgment

Contrast, targets, the relation words (5.20:1), the phone fold geometry, the print legibility and the floor all pass. The only defects are two decorative tilts that touch or pass the 16 px phone gutter. Neither clips content, creates horizontal scroll or fails a probe, so they are notes and do not block.

PASS
