# Full run R22c evidence: tablet band (651 to 1000 px), WHOLE round 3 of 3 (the cap)

Run: Full, Adaptive, lean. Cap: 3 WHOLE rounds. This is round 3, the last allowed WHOLE round. Seats: Cairo, Krug, Debord, Mace, one agent each. Verdicts go to panel/tablet-R22c/. Earlier verdicts are in panel/tablet-R22/ and panel/tablet-R22b/ and are not read by these seats.

## What changed since round 2
1. web/style.css, band rule (651 to 1000 px): the summary links are 44 px tall (`.hero .hero-summary a{min-height:44px}`). The selector needs the .hero prefix: a plain `.hero-summary a` in the band block loses to the later rule at style.css:249 that sets 24 px. Measured before: 24 px at 651, 900 and 1000 px (committed 9045b2b too: pre-existing). After: 44 px at 651, 700, 800, 900 and 1000 px.
2. web/style.css, band rule: the declaration `column-gap:24px` is removed. It was inert: the later rule `.hero-content{gap:16px}` (style.css:324, inside the same max-width 1000 media) sets the column gap to 16 px, so the band declaration never applied. Measured before and after: column gap 16 px at 651 to 1000 px, and no figure changed.
3. Unchanged since round 2: the two-column layout (text 0.74fr, picture 1.26fr, picture top-aligned), the 40 px artwork sink in the band (--bleed on .hero-art img only), the separators hidden in the band, the masthead caption hidden through 1099 px.

## Round 2 objections and their resolutions
| Seat: finding | Resolution |
|---|---|
| Krug R2 F2: the first action is a text link, 97 to 152 px lower; re-raised from round 1 | DEFERRED again, with the cost measured. The CTA moved from 420 to 572 px at 651 px and from 444 to 559 px at 900 px because the headline is three lines. Every two-column candidate in the sweep moves the CTA by the same amount (the centred C1 candidate: 572 at 651 px). A fix needs a decision on the headline size or the CTA, which is a hero decision across widths. Resume trigger: the owner decision on O6, or the next Full run on the hero first action. |
| Krug R2 F3: hero-detail restates the description | DEFERRED to owner item O6 (hero copy). Unchanged. |
| Krug R2 F4: "the summary is one line at 1000 px; its table shows 59 px (two lines) at 651 to 900" | no change needed: the evidence says exactly this (59 px at 651 to 900, 33 px at 1000 px; in round 3, 99 px and 53 px after the 44 px change). |
| Debord R2 F1 and F4: no objection | recorded |
| Debord R2 F2: confirm the summary links land on anchors | confirmed: what/index.html has id outputs, finish, seats and graph (one each); index.html links to what/#outputs, #seats, #graph and #finish. |
| Debord R2 F3: "52 seats" backed only by the ls count | confirmed: skills/dada/seats holds 52 crit_*.md files (ls count, re-run in round 2). |
| Cairo R2 F1: the stock sink "230 px" is wrong for the band | ADAPT. Measured in the browser (computed --bleed from the band cascade): 182.5 px at 651, 196.4 at 800, 205.7 at 900, 215 at 1000 px. The 230 px figure is the desktop value (8vw + 158 px) and was wrong here. Corrected in the log. The stock sink was re-measured in place (not as an appended candidate): cross 2, 1, 2, 2 at 651, 800, 900, 1000 px (the chip is crossed at every width). |
| Cairo R2 F2: the overriding selector is not named; the candidate and shipped widths differ (358 and 363 px) | ADAPT. The overriding selector is `.hero-content{gap:16px}` (style.css:324), which beats the band's column-gap:24px. The band declaration was removed (see change 2). The 358 px candidate used an appended rule, where the 24 px applied, so its figures are not the shipped figures. |
| Cairo R2 F3: cite the unreduced cross row for the sink | ADAPT. The cross preset runs without the reduced-motion flag: total 0 at 375, 390, 651, 700, 800, 900, 1000 and 1001 px on the round-3 state (table below). |
| Cairo R2 F4: caveat 3, no verdict | accepted as disclosed |
| Mace R2 F1: summary links 24 px tall with a 2 px row gap; the focus ring lands on the neighbour | ADAPT (change 1). Measured after: links 44 px; the focus ring of each link ends 8 px before the next link's text, across a row (horizontal) and down a wrap (vertical). Row gap is 2 px; clearance is the measured figure. Hero summary grows: 59 to 99 px at 651 to 900 px, 33 to 53 px at 1000 px. |
| Mace R2 F2: forced colours not captured | UNVERIFIED, not passing. measure.py has no forced-colours preset and this environment cannot emulate it. Logged as an open item with the trigger "a forced-colours capture preset in tools/measure.py". The declared rules: style.css lines 321 and 333. |
| Mace R2 F3: the focus ring is declared, not seen | OVERRULE stands: the ring is declared (solid 3 px, offset 5 px) and presence is not disputed by the seat. A Tab capture is not made in this round. |
| Mace R2 F4: the caption hidden at 1001 to 1099 px duplicates the footer line | accepted, no change |
| Mace R2 found: the desktop summary links (1001 px and up) are 24 px tall | outside the band. Logged as DEFERRED with the trigger "the next run on the desktop summary row". Not changed here. |

## Measurements, round-3 state (reduced motion, fold 800)
| Width | Picture top / bottom | Caption bottom | Headline lines | CTA top | Summary height | Summary link height | Focus jumps | Cross |
|---|---|---|---|---|---|---|---|---|
| 651 | 174 / 416 | 470 | 3 | 572 | 99 | 44 | 0 | 0 |
| 700 | 174 / 435 | 488 | 3 | 548 | 99 | 44 | 0 | 0 |
| 800 | 174 / 473 | 527 | 3 | 562 | 99 | 44 | 0 | 0 |
| 900 | 174 / 511 | 544 | 3 | 559 | 99 | 44 | 0 | 0 |
| 1000 | 174 / 549 | 582 | 3 | 556 | 53 | 44 | 0 | 0 |
| 1001 | 262 / 616 | 636 | 2 | 418 | 59 | 24 (desktop, unchanged, DEFERRED) | 0 | 0 |
| 375 | 548 / 702 | 778 | 2 | 324 | 97 | 44 (phone rule) | 0 | 0 |
| 390 | 524 / 685 | 761 | 2 | 301 | 97 | 44 (phone rule) | 0 | 0 |

Before (9045b2b): picture bottom 1004, 1104, 1179, 1254 at 651, 800, 900, 1000 px; caption bottom 1037, 1136, 1211, 1287; CTA top 420, 430, 444, 459; summary links 24 px. The 1001, 1280 and 1440 rows are unchanged; the 375, 390 rows are unchanged.

Stock sink, computed in the browser (not derived): 182.5, 196.4, 205.7 and 215 px at 651, 800, 900 and 1000 px. The shipped band sink is 40 px.
Cross, stock sink in place (no --bleed override): 2, 1, 2 and 2 at 651, 800, 900 and 1000 px (chip). Cross, shipped (40 px): 0 at every band width.
Focus rings: each summary link ring ends 8 px before the next link's text (651 and 900 px), measured in the DOM (ring bottom 798, next text top 806 at 651 px). A seat estimate of 6 px used a 12 px text inset; the measured inset is 14 px.

Gates, round-3 state: validate_skills exit 0; cross gate PASS at 375, 390, 900, 1001; check_floor PASS; overflow 0 at 360 to 1440; contrast fails [] at 375 and 1280; check_links OK (4 pages); walk_certificate exit 0 (log not yet updated for round 3; see the log).

## Screenshots
- runs/dada-gh-pages-max/r22b-651.png, r22b-900.png, r22b-1000.png, r22b-1001.png, r22b-1100.png (round 2; the round-3 change is the link height and the summary grows by 40 px at 651 to 900 px). Round-3 captures: r22c-651.png and r22c-900.png.

## Caveats the panel must weigh
1. The headline is three lines in the band text column (two before).
2. The band sink is 40 px (stock 183 to 215 px).
3. An empty block sits lower-right under the caption at 651 to 1000 px (about 230 px at 900 px).
4. The CTA is 97 to 152 px lower in the band (three-line headline). Deferred, see Krug R2 F2.
5. Forced colours are not measured. Unverified.
6. The summary grows by 40 px at 651 to 900 px (44 px links).
7. The desktop 1001 px summary links are 24 px tall (outside the band; deferred).
