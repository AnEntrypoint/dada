# Full run R22 evidence: tablet band (651 to 1000 px), WHOLE round 1 of 3

Run: Full, Adaptive, lean. Cap: 3 WHOLE rounds; R22 is round 1. Seats: Cairo (Evidence), Krug (Usability), Debord (Provocateur, dotted pair with Krug), Mace (Inclusion), one agent each. Verdicts go to panel/tablet-R22/.
R0 (premortem on the inherited state): the state this change starts from is commit 9045b2b, judged by WHOLE round R21c (panel/polish-R21c/, PASS from Cairo, Krug, Mace, Debord, DEFER items to owner O6). No fresh R0 was convened; R21c is the R0 judgement and is named as such.

## Change under judgement (web/style.css, one line, inside the existing 651 to 1000 px rule)
- Two-column hero in the band: text column 0.74fr, picture column 1.26fr (the desktop ratio), picture top-aligned (align-self start) and in the grid row of the headline, not centred in the span.
- The artwork sink distance in the band is 40 px (--bleed on .hero-art img only), down from 230 px at 900 px. Reason: at the stock distance the artwork crosses the build chip ("OPEN SOURCE EDITION") in the top bar, a motion cross violation at 651, 800, 900 and 1000 px.
- Desktop (1001 px and up), phone (375, 390) and 1280/1440 rules are unchanged.
- Focus order: DOM order is unchanged; the focus jump check (a later focus target more than 24 px higher and not to its right) reads 0 at every band width, and 1 on the 2f38c66 stylesheet (witness below).

## Measurements (reduced motion, fold 800; before = 9045b2b, after = working tree)
| Width | Picture top / bottom, before | Picture top / bottom, after | Caption bottom, before | Caption bottom, after | Headline lines, before / after | Focus jumps | Cross |
|---|---|---|---|---|---|---|---|
| 651 | 609 / 1004 | 174 / 416 | 1037 | 470 | 2 / 3 | 0 / 0 | 0 / 0 |
| 700 | not measured | 174 / 435 | n/m | 488 | 2 / 3 | n/m / 0 | n/m / 0 |
| 800 | 618 / 1104 | 174 / 473 | 1136 | 527 | 2 / 3 | 0 / 0 | 0 / 0 |
| 900 | 633 / 1179 | 174 / 511 | 1211 | 544 | 2 / 3 | 0 / 0 | 0 / 0 |
| 1000 | 647 / 1254 | 174 / 549 | 1287 | 582 | 2 / 3 | 0 / 0 | 0 / 0 |
| 1001 | 262 / 616 | 262 / 616 (unchanged) | 636 | 636 | 2 / 2 | 0 / 0 | 0 / 0 |
| 375 | 548 / 702 | unchanged | 778 | 778 | 2 / 2 | 0 / 0 | pass |
| 390 | 524 / 685 | unchanged | 761 | 761 | 2 / 2 | 0 / 0 | pass |
| 1280 | 262 / 715 | unchanged | 735 | 735 | 2 / 2 | 0 / 0 | pass |
| 1440 | 262 / 772 | unchanged | 792 | 792 | 2 / 2 | 0 / 0 | pass |

Note on 700: the before value at 700 px was not measured and is not used in any decision. The after value is measured.

Controls: overflow 0 at 360, 375, 390, 430, 651, 700, 800, 900, 1000, 1001, 1280, 1440. Contrast fails [] at 375 and 1280. Motion cross total 0 at 375, 390, 651, 700, 800, 900, 1000, 1001 (the gate itself: PASS at 375, 390, 900, 1001). check_floor PASS. check_links OK (4 pages). validate_skills exit 0. walk_certificate exit 0 (after the log append below).

## Candidates measured (the choice is by measurement)
| Candidate | Cross at 651/800/900/1000 | Picture bottom at 651/800/900/1000 | Headline lines | Result |
|---|---|---|---|---|
| Base (9045b2b) | 0/0/0/0 | 1004/1104/1179/1254 | 2 | the problem |
| C1 centred picture, two columns 0.74fr/1.26fr, stock sink | 0/0/0/0 | 742/707/704/746 | 3 | passes; void top-right 196 px at 900 |
| C2 equal columns | 0/0/1 (chip)/2 (chip) | 615/599/588/578 | 2 | fails (chip) |
| C3 headline full width, picture beside detail | 1/3/4/3 (headline, chip) | 615/599/588/632 | 2 | fails |
| C3b headline at desktop size | 1/4/3/3 | 581/563/547/586 | 2 | fails |
| 0.9fr/1.1fr, centred | 0/0/1/2 | 717/624/614/602 | 3 | fails at 900 and 1000 |
| 0.8fr/1.2fr, centred | 0/0/1/3 | 742/682/639/649 | 3 | fails at 900 and 1000 |
| C1s top-aligned, stock sink (230 px) | 3/1/2/1 (chip) | 413/470/508/546 | 3 | fails (chip) |
| C1s top-aligned, sink 72 px | 1/1/2/3 (chip) | 413/470/508/546 | 3 | fails (chip) |
| C1s top-aligned, sink 56 px | 1/1/1/2 (chip) | 413/470/508/546 | 3 | fails (chip) |
| C1s top-aligned, sink 40 px (chosen) | 0/0/0/0 | 413/470/508/546 | 3 | passes; focus clean; picture up by 588 to 705 px |
| C3s headline full width, top-aligned, sink 40 px | 2/2/1/4 (headline) | 488/542/587/632 | 2 | fails (headline) |

The chosen layout moves the picture bottom from 1211 px to 511 px at 900 px (fold 800). It keeps the focus order (zero jumps at every band width), and it passes the motion cross gate at every band width.

## Witness that the focus check detects the old order
On the 2f38c66 stylesheet (picture first in the tablet DOM order), the focus check reads 1 jump at 651, 800 and 900 px: the caption is focused at y 889 (651 px) straight after the "How they connect" link at y 1013, which is 124 px lower. The check counts a jump only when a later focus target is more than 24 px higher and not to its right.

## Screenshots (after = working tree, before = 9045b2b)
- runs/dada-gh-pages-max/r22-final-651.png, r22-final-800.png, r22-final-900.png, r22-final-1000.png, r22-final-1001.png (after)
- runs/dada-gh-pages-max/r22-before-651.png, r22-before-900.png, r22-before-1000.png (before, from the R21 state)
- The 900 px after capture shows the picture top-right, the headline on three lines, and an empty block lower-right under the caption (about 200 px). The 651 px after capture shows the same empty block lower-right.

## Caveats the panel must weigh
1. The headline is three lines in the band text column (Critics / who / push back.). Two lines before.
2. The sink in the band is 40 px, down from 230 px. The motion is much shorter in the band.
3. There is an empty block lower-right under the caption at 651 to 1000 px (about 200 px at 900).
4. At 1000 px the headline is 76.8 px and at 1001 px it is 57.7 px. The step is not part of this round.
5. Not measured on the live URL yet: this change is not pushed. The live before and after numbers are recorded after the round files and the push.
