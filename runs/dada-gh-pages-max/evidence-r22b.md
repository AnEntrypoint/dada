# Full run R22b evidence: tablet band (651 to 1000 px), WHOLE round 2 of 3

Run: Full, Adaptive, lean. Cap: 3 WHOLE rounds (R22 is round 1, this is round 2, one round remains under the cap). Seats: Cairo (Evidence), Krug (Usability), Debord (Provocateur), Mace (Inclusion), one agent each. Verdicts go to panel/tablet-R22b/. Round 1 verdicts are in panel/tablet-R22/ and are not shown to the seats of this round.

## What changed since round 1 (each answers a round-1 finding)
1. web/style.css, the band rule (651 to 1000 px): the picture is top-aligned (align-self start) in the headline row, the text column is 0.74fr and the picture column 1.26fr. The artwork sink is 40 px in the band (--bleed on .hero-art img only). Summary separators are hidden in the band.
2. web/style.css, masthead: the caption "DIRECTED AMBITION / DESIGN AGENT" is hidden through 1099 px (it was hidden through 900 px only). The collision was measured in the committed state: the caption box overlaps the "What you get" link at 901, 950, 1000, 1001 and 1080 px, and clears at 1100 px.
3. Nothing else changed. HTML is unchanged in this round.

## Round 1 objections and their resolutions
| Seat: finding | Resolution |
|---|---|
| Krug F1: picture and headline share the first screen | accepted, no change |
| Krug F2: the first action is weak (small CTA under a five-line paragraph; the header pill competes) | DEFERRED. The CTA is the hero action at every width, so its hierarchy is a move across all widths, outside the band. Measured cost of this change: the CTA moved down from 420 to 572 px at 651 px and from 444 to 559 px at 900 px, because the headline now takes three lines. Resume trigger: the next Full run on the hero first action. |
| Krug F3: needless words; hero-detail repeats the description | DEFERRED to owner item O6 (hero copy). Unchanged. |
| Krug F4: a stray separator starts or ends a line in the summary row | ADAPT. Summary separators are hidden in the band. Measured before: a separator ended a line at 700, 800, 900 and 1000 px. After: no separator is left at a line end, and the summary is one line at 1000 px (height 59 to 33 px). |
| Krug F5: the empty lower-right block does not hurt comprehension | premise accepted, no change |
| Debord F2: hero-detail restates the description | DEFERRED to owner item O6 |
| Debord F3: "52 seats" is not checkable from the evidence | OVERRULE (premise refuted): skills/dada/seats holds 52 crit_*.md seat files (ls count). The artifact prints the same count. |
| Debord F4: the empty block is silence, not spectacle | no objection; the block is recorded as a caveat |
| Cairo F1: "1211 to 511" compares a caption bottom with a picture bottom | ADAPT. Like for like: the picture bottom at 900 px goes from 1179 to 511; the caption bottom goes from 1211 to 544. Corrected in the evidence and the log. |
| Cairo F2: the candidate table (413, 470, 508, 546) and the final table (416, 473, 511, 549) differ | ADAPT. The chosen layout is now reported with its shipped numbers only. Cause: the candidate was appended to the end of the stylesheet, so it beat later rules that still apply to the shipped rule. Witness at 651 px: candidate picture width 358, shipped 363. The other candidate rows remain as appended-rule measurements and are labelled so. |
| Cairo F3: "the artwork crosses the chip at the stock distance" holds only for the top-aligned layout | ADAPT. Qualified in the log: at the stock 230 px sink the top-aligned layout crosses the chip (cross 3, 1, 2, 1 at 651, 800, 900, 1000 px). The centred base has cross 0. |
| Cairo F4: the empty block has no cost figure | DEFERRED. Measured: right column empty from the caption bottom (544 px at 900) to the hero rule (about 773 px in the screenshot). Composition is outside the measured frontier. Resume trigger: the owner, or the next Full run on the hero composition. |
| Cairo F5: the 230 px sink and the headline sizes are not in the files read | ADAPT. Derivation stated: --bleed is calc(var(--over) + var(--cross)) = 8vw + 158 px, which is 230 px at 900 px (72 + 158). The headline size is the computed font-size, measured on the page (69.12 px at 900 px). |
| Mace F1: the masthead caption collides with a nav link at 1000 px | ADAPT. Measured overlap at 901 to 1080 px in the committed state (pre-existing, not from this round). The caption is hidden through 1099 px; it clears at 1100 px. Scope note: the rule reaches 1001 to 1099 px, outside the 651 to 1000 px band, because the collision is the same element and the first clear width is 1100 px. |
| Mace F2: no Tab-press capture shows a visible focus ring | OVERRULE (premise refuted): focus() on the first four header and hero links gives a computed outline of solid 3 px at 651, 800, 900, 1000 and 1001 px. The focus order is measured by the focus jump check (0 jumps at every band width). |
| Mace F3: no forced-colours capture; nav spacing not measured | nav spacing measured: header links are 44 px tall at every band width (80 by 44, 137 by 44, 144 by 47 px). Forced colours: NOT MEASURED. measure.py has no forced-colours preset, so this is logged as unverified, not as passing. |
| Mace F4: all measures are taken under reduced motion | OVERRULE (premise refuted): the cross preset runs without the reduced-motion flag (tools/measure.py note), and the cross gate result is an unreduced measurement. |

## Measurements, shipped round-2 state (reduced motion, fold 800)
| Width | Picture top / bottom | Caption bottom | Headline lines | CTA top | Summary height | Focus jumps | Cross |
|---|---|---|---|---|---|---|---|
| 651 | 174 / 416 | 470 | 3 | 572 | 59 | 0 | 0 |
| 700 | 174 / 435 | 488 | 3 | 548 | 59 | 0 | 0 |
| 800 | 174 / 473 | 527 | 3 | 562 | 59 | 0 | 0 |
| 900 | 174 / 511 | 544 | 3 | 559 | 59 | 0 | 0 |
| 1000 | 174 / 549 | 582 | 3 | 556 | 33 | 0 | 0 |
| 1001 | 262 / 616 | 636 | 2 | 418 | 59 | 0 | 0 |
| 1280 | 262 / 715 | 735 | 2 | 495 | 33 | 0 | pass |
| 1440 | 262 / 772 | 792 | 2 | 513 | 33 | 0 | pass |
| 375 | 548 / 702 | 778 | 2 | 324 | 97 | 0 | pass |
| 390 | 524 / 685 | 761 | 2 | 301 | 97 | 0 | pass |

Before, 9045b2b (same method): picture bottom 1004, 1104, 1179, 1254 at 651, 800, 900, 1000 px; caption bottom 1037, 1136, 1211, 1287. The 1001 px row is unchanged (262 / 616, caption 636). The 375, 390, 1280 and 1440 rows are unchanged.

Masthead caption, committed state: overlaps the "What you get" link at 901 (caption 380 to 521 px, link from 439), 950, 1000, 1001 and 1080 px; clear at 1100 px. Round-2 state: hidden at 901 to 1099 px; displayed at 1100 px with no overlap.

Gates on the round-2 state: validate_skills exit 0; cross gate PASS at 375, 390, 900, 1001; cross 0 at 651, 700, 800, 900, 1000, 1001; check_floor PASS; overflow 0 at 360, 375, 390, 430, 651, 700, 800, 900, 1000, 1001, 1280, 1440; contrast fails [] at 375 and 1280; check_links OK (4 pages); walk_certificate exit 0.

Witness that the focus check detects the old order: on the 2f38c66 stylesheet the check reads 1 jump at 651, 800 and 900 px (the caption, at y 889 on 651 px, follows the "How they connect" link at y 1013).

## Screenshots (round-2 state)
- runs/dada-gh-pages-max/r22b-651.png, r22b-900.png, r22b-1000.png, r22b-1001.png, r22b-1100.png
- Read at 900 and 1000: both render the artwork; at 1000 the masthead caption is gone and the summary is one line.

## Caveats the panel must weigh
1. The headline is three lines in the band text column at 651 to 1000 px (two before).
2. The band sink is 40 px, down from 230 px (the motion change this round asks you to judge).
3. An empty block sits lower-right under the caption at 651 to 1000 px (about 230 px at 900).
4. The CTA is lower by 97 to 152 px in the band because of the three-line headline.
5. Forced colours are not measured (no tool preset). Logged as unverified.
6. The masthead caption is now hidden at 1001 to 1099 px as well (outside the band).
