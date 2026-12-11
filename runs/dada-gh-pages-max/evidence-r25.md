# WHOLE round R25 of 3, the final round of the continuation cap (continuation of Full run R22), tablet band 651 to 1000 px

Round R25 judges the working-tree state after the R24 round: the band button, the caption target, and the Krug R24 F3 arrow fix (block layout with centred text at 800 px and below). The R24 state is pushed as a42e27a. R25 is the third and last WHOLE round of the continuation cap (R23, R24, R25). Mode Adaptive, run type Full, cost lean, four seats, one agent each (sonnet): Cairo, Krug, Debord, Mace. Panel directory: panel/tablet-R25/.

## What changed since R24
1. Krug R24 F3 (arrow detached from its label at 651 to 800 px): the band button is `display:block; text-align:center` at 800 px and below. Measured: the arrow sits inline after "gets" on the second line (651 px: label 52 to 189 px, arrow 131 to 143 px at y 380 to 398). A first attempt (justify-content: centre) did not move the arrow, because the label is an anonymous flex item that takes the full content width; the attempt is recorded in the process notes.
2. Tool: tools/measure.py gains `--forced-colors` (with `--shot`), which emulates the forced-colors media feature through CDP. It is used for the forced-colours captures below.

## Final measured state (reduced motion; fold 800; before = R23, after = this round)
| Width | Button box | CTA top | Focused picture left, focus overlap | Caption bottom | Caption link |
|---|---|---|---|---|---|
| 651 | 182 x 58 (two lines) | 351 | 219; no overlap (button right 211) | 512 (was 489) | 232 x 44 |
| 760 | 182 x 58 (two lines) | 357 | 259; no overlap (216) | 557 (was not measured) | 232 x 44 |
| 800 | 182 x 58 (two lines) | 365 | 273; no overlap (218) | 574 (was 551) | 232 x 44 |
| 801 | 228 x 44 (one line) | 365 | 274; no overlap (264) | 574 | 232 x 44 |
| 900 | 228 x 44 (one line) | 387 | 309; no overlap (269) | 594 (was 571) | 232 x 44 |
| 1000 | 228 x 44 (one line) | 409 | 345; no overlap (273) | 635 (was 612) | 232 x 44 (was 15) |
| 1001 | 177 x 44 (unchanged) | 418 | 266; no overlap (222) | 636 (unchanged) | 232 x 24 (unchanged, outside the band) |

The caption moves down 23 px at every band width (the link is 44 px tall). The picture does not move. Overflow 0 at 360 to 1440 px. Focus jumps 0 at every band width.

## Focus, keyboard and forced colours (measured this round)
- Keyboard: the browser tool pressed Tab from the top of the page at 651 px. The hero CTA took focus on the sixth press. Its computed outline is solid 3px rgb(184, 50, 32) with a 5px offset, and :focus-visible is true. Screenshot: runs/dada-gh-pages-max/r25-tab-cta-651.png (taken after the CTA load animation; before the animation ends the CTA is not painted, which is a property of the load animation, not of focus).
- Forced colours: tools/measure.py --forced-colors at 651 and 1000 px. Screenshots: runs/dada-gh-pages-max/r25-forced-651.png and r25-forced-1000.png. The CTA border stays visible and the caption link keeps its outline in the forced-colours capture; the masthead nav and the figcaption span take the forced outlines of line 321.

## Gates on the final state
- validate_skills: exit 0.
- cross gate (375, 390, 900, 1001): PASS, total 0.
- cross, band (651, 700, 800, 900, 1000): total 0 at every width.
- check_floor: PASS.
- overflow, 12 widths 360 to 1440: 0 at every width.
- contrast, light (375, 651, 800, 900, 1000, 1280): fails [] at every width.
- contrast, dark simulation (every spelling of the dark condition rewritten in a scratch copy): fails [] at 651, 800, 900 and 1000.
- check_links: OK, 4 pages.
- phone and desktop: unchanged by this round (375 caption 778; 1280 caption 735).

## Screenshots (captured after the final change)
- runs/dada-gh-pages-max/r25-651.png, r25-800.png, r25-900.png, r25-1000.png; r25-tab-cta-651.png (keyboard focus); r25-forced-651.png and r25-forced-1000.png (forced colours); r24-focus-1000.png (caption link focused, motion on, with the artwork letters above the caption).

## Status of earlier findings
- R24 Krug F1 (CTA reads as a button): no change requested. R24 Krug F2 (two outlined pills): accepted by the seat as one primary and one secondary action; no change.
- R24 Krug F3 (arrow detached at 651 to 800 px): ADAPT, applied this round (block layout, centred text).
- R24 Krug F3 part (the "How they connect" link below the 800 px fold at 651 px): pre-existing, not a regression; it is not in the R23 state either (r23-651.png shows the same cut). DEFERRED to the next run on the band summary row.
- R24 Debord F3 (repeated hero-detail): DEFERRED, owner copy decision O6.
- R24 Mace F2 (caption link over the focused picture): measured. The focused picture box overlaps the caption link box by 14 px at 900 px and 16 px at 1000 px. The focused capture (r24-focus-1000.png) shows the artwork letters ending above the caption text; the overlap is the blank paper margin of the picture. OVERRULED on the premise that the link lies over the artwork.
- R24 Mace F3 (real Tab press; forced colours): measured this round (keyboard and forced-colours captures above). Resolved.
- R24 Cairo F1 to F3 (evidence wording): corrected in evidence-r24.md, Corrections section (23 px at every width; 8 px at 651 px; the uncapped intermediate labelled). Judged again by this round.
- R23 and earlier findings: as recorded in the log (copy O6, the empty block, D1 tape).

## Caveats for the seats
1. The button is two lines at 651 to 800 px, and one line above 800 px.
2. The caption sits 23 px lower than in R23, because its link is 44 px tall.
3. The dark simulation rewrites the media condition in a scratch copy; no browser preference is set on the live site.
4. Copy (O6): the hero copy is an owner decision. This round does not change it.
5. The empty block under the caption (open item 3) and the D1 tape are unchanged.

## Corrections after the round (verification of the evidence wording, not a new WHOLE round)

- Cairo R25 F1: the "23 px at every band width" statement is limited to the four widths with a before value: 651, 800, 900 and 1000 px. The rows at 760 and 801 px have no before value (they were not measured in R23), so they are not part of the 23 px statement.
- Cairo R25 F2: the forced-colours capture boxes the Install skill pill (.pill), the OPEN SOURCE EDITION text (.build-chip) and the figcaption span (.hero-art figcaption span); the rule at style.css line 321 names those selectors. The earlier phrase "masthead nav" is withdrawn.
- Cairo R25 F3 and Mace R25 F1: the caption link in the forced-colours capture is underlined, not outlined. An outline in forced colours appears only on :focus-visible (style.css line 321, a:focus-visible Highlight). The captures are unfocused, so the focus outline in forced colours is witnessed by the CSS rule only. No focused forced-colours capture exists. The earlier sentence "the link keeps its outline" is withdrawn.
- Cairo R25 F4: the focus overlap figures in the final table were measured with motion on (the reduced-motion flag absent). The position table is at reduced motion, as its header says.
- Mace R25 F2 (the CTA is focusable before its load animation paints it): pre-existing, not introduced by R23 to R25. The CTA carries the load animation `beat-brief` with `--fall` (1:--fall:.9s 21:--fall:.78s 22:--fall:.68s 14:beat-brief{from{opacity:0}); until that animation paints it, the link is in the focus order but not on the page. Reduced motion removes the window. Recorded as DEFERRED in the log (trigger: the next run that changes the hero load animation).
