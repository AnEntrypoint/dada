# WHOLE round R24 of 3 (continuation of Full run R22), tablet band 651 to 1000 px

Round R24 judges the working-tree state after M34 (ADAPT of Krug R23 F2 and Mace R23 F4), applied after R23 filed. The R23 state is pushed as b327390 and was judged by R23. R24 is the second of the continuation cap of three WHOLE rounds (R23, R24, R25). Mode Adaptive, run type Full, cost lean, four seats, one agent each (sonnet): Cairo, Krug, Debord, Mace. Panel directory: panel/tablet-R24/.

## What changed since R23 (M34)
1. Band CTA is a bordered button in red-deep (the shipped CTA colour), 44 px minimum height, 14 px text, transparent background, fills on hover. Its selector `.hero .hero-content .hero-cta` sits in the band block at a specificity above the later rules (style.css lines 153, 167, 246, 327, 355), which the R23 correction named as the winners.
2. Dark scheme: the band button text is #ff6a4d in the dark scheme (the site's dark CTA colour); red-deep on the navy background measured 3.03:1 in the dark simulation, so the override is needed.
3. The button is capped at 182 px up to 800 px. Without the cap the button is 213 px wide at 651 px and reaches 243 px, which overlaps the focused picture (left 219 px). With the cap, its text wraps to two lines (58 px tall) and its right edge is 211 px at 651 px. Above 800 px it is a single line, 228 px wide, 44 px tall.
4. Caption link: `.hero-art figcaption a{display:inline-flex;align-items:center;min-height:44px}` in the band block. Before: 15 px tall at 1000 px (an inline text box) and 36 px at 651 and 800 px. After: 44 px at every band width.

## Measured (reduced motion; fold 800; before = R23 state b327390; after = this round)
| Width | CTA box, R23 to R24 | CTA top | Caption bottom, R23 to R24 | Caption link height, R23 to R24 | Picture bottom (unchanged) |
|---|---|---|---|---|---|
| 651 | 177 x 44 to 182 x 58 (two lines) | 351 to 351 | 489 to 512 | 36 to 44 | 436 |
| 800 | 177 x 44 to 182 x 58 (two lines) | 365 to 365 | 551 to 574 | 36 to 44 | 497 |
| 900 | 177 x 44 to 228 x 44 (one line) | 387 to 387 | 571 to 594 | (not measured in R23) to 44 | 538 |
| 1000 | 177 x 44 to 228 x 44 (one line) | 409 to 409 | 612 to 635 | 15 to 44 | 579 |
| 1001 | unchanged, 177 x 44 | 418 | 636 | 24 (unchanged, outside the band) | 616 |

The caption moves down 22 to 53 px because its link is now 44 px tall. The picture does not move.

## Focus overlap (motion on, the focused caption link, the reduced-motion flag absent)
The focus-within transform of the picture is matrix(1.04969, -0.0256538, 0.0256538, 1.04969, -26, 10). The button box does not overlap the focused picture box at 651, 700, 760, 790, 800, 801, 820, 900 or 1000 px. Closest: 801 px, where the picture starts at 274 px and the button ends at 264 px (10 px). At 761 px an uncapped button would overlap (263 against 259 px), which is why the cap runs to 800 px.

## Gates on the working tree
- validate_skills: exit 0.
- cross gate (375, 390, 900, 1001): PASS, motion cross total 0.
- cross, band (651, 700, 800, 900, 1000): total 0 at every width.
- check_floor: PASS.
- overflow, 12 widths from 360 to 1440: 0 at every width.
- contrast, light (375, 651, 800, 900, 1000, 1280): fails [] at every width.
- contrast, dark simulation (every spelling of prefers-color-scheme: dark rewritten, per the checklist): fails [] at 651, 800, 900 and 1000 (four pages, four empty lists).
- check_links: OK, 4 pages.
- walk certificate: not closed until R24 is judged (M34 is OPEN in the log).

## Screenshots (captured after the change, before the seats launch)
- runs/dada-gh-pages-max/r24-651.png, r24-900.png, r24-1000.png. Opened: at 651 px the button is a two-line pill beside the picture and the caption wraps to two lines; at 900 px it is a single-line pill under the headline and the caption link sits on its own line.

## Status of earlier findings
- R23 Krug F2 (CTA weakest clickable): ADAPT M34, applied in this state.
- R23 Mace F4 (caption link 15 px at 1000 px): ADAPT M34, applied in this state.
- R23 Mace F1 (focus shift overlap): OVERRULED with the motion-on measurement above (M35).
- R23 Mace F2 and F3 (real Tab press; forced colours): DEFERRED, tool gap (no key-press or forced-colors preset in tools/measure.py).
- R23 Krug F3, F4 and Debord F1, F2 (copy: delete the repeated hero-detail; the headline; "52 seats"): DEFERRED, owner decision O6.
- R23 Krug F5 (empty block under the caption; picture dominance): DEFERRED, open item 3; the picture size is the S4 push (M33) and was accepted as its consequence.
- R23 Cairo F1 to F3 (evidence wording): corrected in evidence-r23.md, Corrections section.

## Caveats for the seats
1. The button is two lines at 651 to 800 px. A single line would need the picture to move or the text to shrink.
2. The caption now sits 22 to 53 px lower, because its link is 44 px tall.
3. The dark simulation is a rewrite of the media condition in a scratch copy; the live dark scheme is not rendered by a browser preference here.
4. The real Tab press and forced colours are not measured (tool gap).

## Corrections after the round (verification of the evidence wording, not a new WHOLE round)

- Cairo R24 F1: the caption moves down 23 px at every band width (489 to 512, 551 to 574, 571 to 594, 612 to 635). The range "22 to 53" in the change list is withdrawn.
- Cairo R24 F2: the closest focus gap is 8 px at 651 px (the button ends at 211 px; the focused picture starts at 219 px). The "closest 801 px, 10 px" sentence is withdrawn. The 10 px gap at 801 px is the second closest.
- Cairo R24 F3: the figure "213 px wide, reaches 243 px" was measured on the uncapped intermediate state, before the cap at 800 px. The capped button at 651 px is 182 px wide, its left edge is 29 px and its right edge is 211 px.
- Mace R24 F2 (the caption link over the focused picture), measured: the focused picture box (matrix 1.04969, -26 px, 10 px) overlaps the caption link box by 14 px at 900 px (picture bottom 564, link top 550) and 16 px at 1000 px (picture bottom 607, link top 591). Its box overlap at 651 and 800 px is none. In the focused capture runs/dada-gh-pages-max/r24-focus-1000.png the artwork letters end above the caption text; the overlap is the blank paper margin of the picture, and the caption text stays legible. The seat's premise (the link lies over the artwork) is refuted by that capture.
