# Round R26: Polish run after f5c790c (focus reveal, band summary placement)

Run type: Polish. Mode: Adaptive. Cost: lean (four seats, one agent each, at most three in flight). Round 1 verdicts are in panel/focus-R26/round1/ (three OBJECT, one PASS on the CSS); this file is the state they judged after the fixes they asked for, and the seats re-judge it.

## Changes in the working tree (not pushed until this round files)

C1. Call to action reveal on keyboard focus. Last rule of web/style.css:
`.hero .hero-cta:focus-visible{opacity:1!important}`
Round 1 had `animation:none;opacity:1`. Measured and rejected: when focus leaves, the animation-name returns to beat-settled and the 680 ms animation restarts, so the CTA went back to opacity 0 (blur read: opacity 0, animation running, currentTime 33 ms). The `!important` opacity keeps the animation running and only overrides its value while focused.

C2. Summary and detail reveal on focus inside them: `.hero-summary:focus-within,.hero-detail:focus-within{opacity:1!important}`. The links in them had opacity 1, but their parent (.hero-summary, .hero-detail, beat40 at max-width 1000 px) had opacity 0 for its 680 ms window; a child's computed opacity does not show that.

C3. Band summary placement, 651 to 1000 px: `@media(min-width:651px) and (max-width:1000px){.hero .hero-content>.hero-art{grid-row:1 / span 4}.hero .hero-type>.hero-summary{grid-column:2;grid-row:5;margin-top:-6px}}`. The summary sits in column 2 under the picture. The figure ends at row 4, so the picture's box is unchanged. The margin brings the 44 px link boxes inside the 800 px fold at 651 px (they were 806 to 850 px at HEAD).

Inert attempt, recorded: a direct-child selector (`.hero .hero-content>.hero-summary`) matched nothing, because the summary's parent is .hero-type (index.html:40, 46). The shipped band already sets .hero-type to display:contents.

## Keyboard witnesses (real Tab keys, Chrome DevTools Input.dispatchKeyEvent, sent as soon as the DOM is ready)

Tab presses from the top until the call to action has focus. Three runs each.

| width | HEAD (f5c790c): opacity, animation, currentTime at focus | final: opacity, animation, currentTime at focus |
|---|---|---|
| 651 px | 0, beat-settled, 0 (x3) | 1, beat-settled, 0 (x3): focused while its animation is running |
| 375 px | 0, beat-settled, 0 (x3) | 1, beat-settled, 0 (x3) |

Parents at focus, 651 px: .hero-summary opacity 0 at HEAD (animation beat40 running, 0 ms); final 1 (animation still running). .hero-detail at HEAD opacity 0 (beat40, 83 ms); final 1.

Blur (focus leaves after the page's animations have finished, 651 px):
| copy | call to action after blur | summary link's parent after blur |
|---|---|---|
| HEAD | opacity 1, beat-settled finished at 680 ms | opacity 1, beat40 finished |
| round 1 candidate (animation:none) | opacity 0, animation restarted, currentTime 33 ms: REGRESSION | opacity 1 |
| final | opacity 1, finished at 680 ms | opacity 1, finished |

## Animation clock (the window is the animation's own clock, not navigation time)

At 651 px, HEAD, read by currentTime: ct 0 opacity 0; ct 483 opacity 0; ct 680 opacity 1; ct 1800 opacity 1. The window is 680 ms of the animation's clock. The animation starts 0.4 to 2 s after navigation in this harness, so delay-based reads do not locate it. Corrects round 1, caveat 3, which read opacity at delays of 1.3 s and above while ct was still 0.

## Layout (reduced motion, fold 800; HEAD f5c790c against final)

| width | picture box | call to action box | summary links, HEAD | summary links, final |
|---|---|---|---|---|
| 375 | 23,548 to 353,702 | 23,324 to 353,368 | 446 to 542 | unchanged |
| 651 | 259,174 to 651,436 | 29,351 to 211,409 | 760 to 804; 806 to 850 (How they connect) | 744 to 788 (all three) |
| 800 | 315,174 to 800,497 | 36,365 to 218,423 | 724 to 768; 770 to 814 | 708 to 752 |
| 900 | 354,174 to 900,538 | 41,387 to 269,431 | 707 to 751; 753 to 797 | 691 to 735 |
| 1000 | 392,174 to 1000,579 | 45,409 to 273,453 | 704 to 748 | 688 to 732 |
| 1001 | 313,262 to 1001,616 | 45,418 to 222,462 | unchanged | unchanged |
| 1280 | 401,262 to 1280,715 | 58,495 to 234,539 | unchanged | unchanged |

Picture, caption and call-to-action boxes are identical at every width; no page overflows sideways.

## The void under the caption (651 px)

HEAD: caption bottom 512, hero bottom 866: 354 px of blank in column 2. Final: caption 512, summary links 744 to 788, hero bottom 804. The blank above the links is 223 px (512 to 735 for the summary box), and 16 px under them. The hero is 62 px shorter. The space above the links is the text column's rows 1 to 4, which the picture's height depends on; it is not closed by this change.

## Live copy (before this run)

https://anentrypoint.github.io/dada/ at f5c790c: index.html, what/index.html, style.css (hash equal to the repository) and the nine referenced assets (equal). Live numbers, 651/800/900/1000/1001 px, before (162ea44 copy) and after (f5c790c live):
CTA top 572 to 351, 562 to 365, 559 to 387, 556 to 409, 418 to 418; picture bottom 416 to 436, 473 to 497, 511 to 538, 549 to 579, 616 to 616; caption bottom 470 to 512, 527 to 574, 544 to 594, 582 to 635, 636 to 636; caption link height 36 to 44, 36 to 44, 15 to 44, 15 to 44, 24 to 24.
Live cross at 651, 700, 800, 900, 1000, 1001: total 0. Live contrast (light): fails [] at 375, 651, 800, 900, 1000, 1280. Live check_floor: PASS.

## Gates on the final working tree

validate_skills exit 0; cross gate PASS (motion cross total 0 at 375, 390, 900, 1001); cross band total 0 at 651, 700, 800, 900, 1000; check_floor PASS; overflow 0 at 360, 375, 390, 430, 651, 700, 800, 900, 1000, 1001, 1280, 1440; contrast light fails [] at 375, 651, 800, 900, 1000, 1280; contrast dark fails [] at 651, 800, 900, 1000 (on the same bytes); check_links OK (4 pages).

## Screenshots (working tree, reduced motion)

runs/dada-gh-pages-max/r26-651.png and r26-800.png.

## Not measured, or measured partly

- Only Chrome headless was used. Safari and Firefox were not run.
- Other links in the hero were not audited for the window. The masthead, the figure caption link and the build chip were not read in their window; they have no beat animation on their parent in the rules read (style.css:106 and 157 are the beat40 rules that were read).
- The focus reveal is CSS only; the forced-colours outline is unchanged (style.css:321).
- The summary's 223 px gap above the links at 651 px is a measured composition fact, not a fix.

## Resolutions after the re-judgement (round 2)

Round 2 verdicts: Debord PASS (F5 non-blocking); Cairo PASS on the CSS and focus mechanism, OBJECT on F4 wording; Krug OBJECT on F2 only; Mace OBJECT on F6 only.

- Cairo F4, "the margin brings the link boxes inside the fold": OVERRULE, premise refuted. Cairo's arithmetic (750 to 794 without the margin) is not what the browser gives. Measured without the margin: the three links at 760 to 804 at 651 px (4 px past the 800 px fold) and 724 to 768 at 800 px. With the margin: 744 to 788 and 708 to 752. The placement moved the links from 806 to 850 (HEAD) to 760 to 804 (46 px); the margin moved them the remaining 16 px (62 px in total).
- Krug F2 and Debord F5, the 223 px gap above the summary links at 651 px: DEFERRED. This change does not close it. The gap is the text column's rows 1 to 4 above the summary, which set the row the links sit in. Closing it means moving the summary back below the fold (806 to 850 px at 651 px), or re-laying the band. The cost of this change is that trade: the links are inside the fold and 223 px below the caption. Resume trigger: an owner decision on where the summary sits at 651 to 800 px, or a Full run that re-lays the band.
- Mace F6, forced-colours witness for the revealed CTA: ADAPT (measured). Forced colours emulated (tools/measure.py --forced-colors) at 651 and 800 px: CTA computed opacity 1, border solid 1 px, box 182 by 58. Screenshots: runs/dada-gh-pages-max/r26-forced-651.png and r26-forced-800.png. At 651 the bordered CTA, its text and the three summary links are all visible.
