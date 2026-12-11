# Critic Provocateur (Debord) — R6 WHOLE, max3

Basis: evidence-r6.md; r6-{home,what,range,install}-{1280,375}.png and r6-print-{index,what-index,range-index,install-index}-p1-1.png viewed; pixel scans of the r6 rasters themselves (nav ink-column gaps excluding the underline row, underline-row runs, current-span gaps), compared column-for-column against the r5 rasters. M51 claims re-measured in the rasters, not taken from source or computed style.

## F1 (R5 Andon) — Range-link comma gap: CLOSED in the raster

Measure: ink columns in the nav text band (underline row excluded), r5 vs r6 @1280.

- r5 home/what (the defect): "Range" e ends x=926, comma ink x=931–932 — **4 blank columns** before the comma, 4 after (932→937, comma→w): a full inter-word space before the comma, reading "Range , where it applies".
- r6 home/what: g/e/comma now form one continuous ink run x=917–932 with **0 blank columns** (x-height sub-band: e ends x=930; baseline sub-band: comma ink x=931–932, immediately adjacent). After-comma gap 932→937 = 4 blank columns, the same normal word space as every other word gap on the line. The raster reads "Range, where it applies".
- r6 install: e ends x=987, comma ink x=989 — **1 blank column**, 5 after (989→995, comma→w). Identical to the range current-page span it was to match (e x=925, comma x=927–928, 1 blank; 4 after).
- Underline through the comma: continuous where it previously broke. r5 home/what underline runs were (891–927)(931–1031), breaking exactly at the flex-gap comma. r6 home/what run (922–1031) passes uninterrupted through comma and "where it applies"; r6 install is one unbroken run (952–1088).
- Current-page spans spaced, not letter-spaced: what-1280 span word gaps 5/5 blank columns (t 813→y 819; u 839→g 845); range-1280 span word gaps 4/4/4 with comma at 1 blank; install-1280 span word gaps 4/5 (1155→1160, 1179→1185), intra-word gaps ≤2. PASS.
- Holmes's mechanism note (links compute display:block as flex items, so the .25em gap rule is inert on a block container) is consistent with what the raster shows, but the raster is the evidence: whatever the computed value, the comma columns are closed on home, what and install. Enlarged crops confirm the reading at 5×.

F1 closed. The residual underline break found under the g descender is recorded separately below as a note, not as a continuation of F1: it does not detach the comma or alter the reading.

## Findings

### F1-note — underline breaks under the g descender on home/what/range nav links (install exempt)

Evidence: r6 home/what Range-link underline row (y=41) runs (895–917)(922–1031): 4 blank columns at x918–921, under "Range"'s g — the g tail is ink at y40 (x919–921) and its loop interior is paper at y41, so the line is missing exactly where the descender loop crosses it. The same break appears under every underlined g on those pages: home "What you get" link gap x847–850 (under get's g), range-page What link gap x840–844. Install @1280 is exempt: both link underlines are single continuous runs (What 842–921; Range 952–1088) at y=39, through both g's. Classify **note**, not Andon: the break is a descender/underline collision inside one glyph, identical in kind across the affected links, and the text reads correctly ("Range, where it applies", comma attached, no break at the comma). It is visible only enlarged; at page scale the underline reads continuous.
Demanded change: none blocking this round. Optional final polish: raise text-underline-offset (style.css:208, currently 3px) on the tagline mastheads so the line clears the descender loop as it does on install, and re-shoot one 1280 nav to prove a single run through "Range".

### F2 — note (carried) — home @375 first screen is still a stamp over a void

Evidence: r6-home-375 is byte-identical to r5-home-375 (same md5). Pixel scan unchanged: last dark row above the scrollbar is y=574, rows 700–799 contain 0 dark pixels (x<360); the MAKE/BREAK/REMAKE poster sits as a small centered stamp and ~238px of blank paper close the 812px phone frame below the caption. M51 did not touch this surface, so the R4/R5 note stands exactly as recorded.
Classification: **note, not blocking** — fresh judgment. The first screen is complete (slogan, standfirst, poster, caption all above the fold; detail pushed below it by design) and nothing is cut off mid-line; the void is empty paper after finished content, not a truncation. It remains the weakest closing gesture on the phone hero, and the fold-clearance claim should not be quoted as a compositional virtue while it stands.

### F3 — note (carried) — slogan repetition and the apologizing illustration persist

Evidence: r6-what-1280/375 and r6-print-what p1 still open with home's "Critics who push back." verbatim as the H1 lead before "Five things you get back."; home @1280/375 and the home print p1 still carry "ILLUSTRATION, NOT A RUN RECORD" beside the run-record link. Unchanged by M51, as expected.
Classification: **note, not blocking** — fresh judgment. The repeated line functions as a refrain/title-echo across pages (home slogan, what page heading), it does not pass off the poster as evidence, and the caption is a provenance label, not a false claim. Recording it so repetition is not mistaken for argument in a later round; no change demanded.

## Whole-site fresh check (r6)

- Print p1s are legible sheets: home poster full-width with caption; what slogan + fragment (relation words legible) + Cairo box; range identity-first (three DADA chips); install command dark on white. No print defect above note level.
- Install command @375: box bottom visible in-frame above the scrollbar rows, carried PASS from R5 (geometry unchanged).
- Fragment relation words on what @1280/375 read in the darker red, distinct from the border. Carried PASS.
- No new misreading, truncation or broken link-menu surface found in any r6 raster at either width.

## Summary

M51's specificity raise (style.css:379) closes my R5 Andon in the pixels, on all three pages where it lived: home/what comma gap 4 blank columns → 0 (continuous ink run 917–932), install 4 → 1 blank column (987→989), matching the range current span; underline now runs uninterrupted through the comma and "where". Current spans remain normally word-spaced. Two carried notes (home-375 stamp/void, byte-identical; slogan repetition + illustration caption) persist unchanged and are classified non-blocking with the evidence above, plus one new note for the 4px underline break under the g descender on the tagline mastheads. Nothing at Andon severity remains in the r6 rasters.

PASS
