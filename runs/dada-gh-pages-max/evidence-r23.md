# Continuation of the Full run: WHOLE round 1 of 3 (R23), tablet band 651 to 1000 px

Run: continuation of the Full run that ended at its cap (R22, R22b, R22c). This continuation has its own cap: 3 WHOLE rounds (R23, R24, R25). Mode Adaptive, cost lean, four seats, one agent each (sonnet): Cairo, Krug, Debord, Mace. Verdicts go to panel/tablet-R23/. R0 is the R22c state: the shipped web/ at 162ea44 was judged by round R22c, and no web file changed between 162ea44 and this round before the changes below.

## What changed (answers to Krug R22c F2, and the S4 ambition push)
1. ADAPT, Krug R22c F2: the CTA "See what your agent gets" is raised directly under the headline, above the description, in the band (grid rows: CTA 2, description 3, detail 4, summary 5; the picture stays in column 2, rows 1 to 5). Focus order: unchanged in the DOM; the description holds no focusable link, so the visual order CTA, detail links, summary links is the focus order. The focus jump check reads 0 at 651, 700, 800, 900, 1000 and 1001 px.
2. Krug's other option, a button form for the CTA, was tried and not shipped. Measured: the later rules `.hero .hero-cta` at style.css lines 153, 167 and 246 override the band button (border-bottom 0, underline kept, box cut at the bottom in the crop). The position does not depend on the button form, so the plain link is kept.
3. S4 ambition push, the boldest element of the hero is the MAKE BREAK REMAKE picture. The lever: the picture's right bleed. The desktop rule `.hero-art picture{margin-right:-4.5vw}` (style.css line 3) is cancelled in the band by `@media(max-width:1000px){...picture{margin:0}}` (style.css line 96). The lever was inert in the band. The band now sets `.hero .hero-art picture{margin-right:-4.5vw}` (specificity above line 96). Measured: the picture grows about 17% in area at every band width (table below), and it bleeds to the viewport edge as the desktop design intends.
4. Lever check: a -9vw bleed clips at 1000 px (right edge 1045 px); a 1.34fr picture column makes the headline four lines at 651 px. Both rejected on measurement.

## Measured delta, picture and CTA (shipped before = 162ea44; after = this round; reduced motion, fold 800)
| Width | Picture area before (w x h) | Picture area after (w x h) | Delta | CTA top, before to after | Caption bottom, before to after |
|---|---|---|---|---|---|
| 651 | 363 x 242 = 87,846 | 392 x 262 = 102,704 | +17% | 572 to 351 | 470 to 489 |
| 800 | 449 x 299 = 134,251 | 485 x 323 = 156,655 | +17% | 562 to 365 | 527 to 551 |
| 900 | 506 x 337 = 170,522 | 546 x 364 = 198,744 | +17% | 559 to 387 | 544 to 571 |
| 1000 | 563 x 375 = 211,125 | 608 x 405 = 246,240 | +17% | 556 to 409 | 582 to 612 |
| 1001 | unchanged (688 x 354 = 243,552) | unchanged | 0% | 418 unchanged | 636 unchanged |

Picture right edge: before 622, 764, 860, 955 px; after 651, 800, 900, 1000 px (the viewport edge, as the desktop bleed intends). Overflow 0 at every width. Cross (unreduced) 0 at 651, 700, 800, 900, 1000 and 1001 px. Focus jumps 0 at every band width. Headline lines 3 at 651 to 1000 px, unchanged.

## Gates on the round-1 state
validate_skills exit 0; cross gate PASS at 375, 390, 900, 1001; check_floor PASS; overflow 0 at 360 to 1440; contrast fails [] at 375 and 1280; check_links OK (4 pages). Phone and desktop figures unchanged: 375 caption 778, image 231; 390 caption 761; 1280 caption 735, image 680; 1440 caption 792.

## Screenshots (current state, captured before the seats were launched)
- runs/dada-gh-pages-max/r23-651.png, r23-900.png, r23-1000.png (opened: the picture bleeds right, the CTA sits under the headline as a plain link, the summary wraps cleanly).

## Caveats for the seats
1. The picture now reaches the viewport edge at 651 to 1000 px (the desktop bleed, now also in the band).
2. The headline is three lines in the band text column (unchanged; no seat has objected in three rounds).
3. An empty block sits lower-right under the caption (unchanged).
4. The CTA is a plain link, 13 px text with underline, as on the rest of the site.
5. Forced colours and Tab-press captures remain unverified (tool gap, unchanged).

## Corrections after the round (verification of the evidence wording, not a new WHOLE round)

- Cairo R23 F1: the cascade citation is corrected. The button in the band was overridden by line 246 (border-bottom-width 0px), line 327 (font-size, background, border-radius, padding-bottom) and line 355 (font-weight, colour). Lines 153 and 167 lose on every property they set. The earlier sentence that named 153, 167 and 246 is withdrawn.
- Cairo R23 F2: the +17 percent is area. The width grows 8 percent (363 to 392 px at 651 px) and the height 8 percent (242 to 262 px). The table above states the area; the widths are the figures behind it.
- Cairo R23 F3: the CTA is a bold (font-weight 600) red-deep link, 13 px, underlined. It is not the same treatment as the other text actions on the site.
- Mace R23 F1: measured with motion on (the reduced-motion read returned transform none, and is not used). With the picture focused through the caption link, its box is at 219 to 638 px at 651 px (the CTA right edge is 206 px; the largest summary link right edge is 210 px), at 273 to 790 px at 800 px (CTA right edge 213 px), and at 345 to 994 px at 1000 px (CTA right edge 222 px; the largest summary link right edge is 371 px, but no link box overlaps the picture box). No CTA or summary link box overlaps the picture box at any band width.
- Mace R23 F4: the caption link is 36 px tall at 651 and 800 px, and 15 px tall at 1000 px, where it is an inline text box. The 24 px target rule at style.css line 214 starts at 1001 px, so it does not cover the band.
- Krug R23 F2 and Mace R23 F4 are resolved as ADAPT (M34), applied in the working tree and judged in round R24. They are not judged by R23.
