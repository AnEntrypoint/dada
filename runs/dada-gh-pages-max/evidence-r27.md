# Round R27: band layout for the summary (option C of the dispatcher's decision)

Run type: Polish (continuation of the Polish run after f5c790c). Mode: Adaptive. Cost: lean (four seats, one agent each, at most three in flight).

## Decision and conditions

Dispatcher decision: option C (re-lay the band so the summary sits inside the fold without the 223 px gap). Conditions, measured at 651, 800 and 900 px: (1) the summary's link boxes end at or above 800 px; (2) the void, the blank between the caption's bottom and the summary's top in column 2, is under 60 px.

## Candidates (measured, reduced motion, fold 800; band rules only, all from the committed state 6b0e739)

| candidate | rule (651 to 1000 px band) | void 651 / 700 / 800 / 900 / 1000 px | summary links bottom 651 / 800 / 900 px | detail box 651 px (HEAD 650 to 725) | verdict |
|---|---|---|---|---|---|
| A (committed 6b0e739) | figure rows 1 to 4; summary row 5, margin -6 px | 223 / 177 / 125 / 88 / 44 | 788 / 752 / 735 | 650 to 725 | fails void (223 at 651) |
| B | figure rows 1 to 3, top; summary row 4 | 134 / 89 / 62 / 25 / 16 | 699 / 689 / 672 | 650 to 725 | fails void at 651 (134) and 800 (62) |
| C | figure rows 1 to 2, top; summary row 3 | 16 / 16 / 16 / 16 / 16 | 581 / 643 / 663 | 754 to 828 (partly below fold; description moves 103 px) | void met; detail leaves the fold |
| D | as B with figure align-self start | 134 / 89 / 62 / 25 / 16 | 699 / 689 / 672 | 650 to 725 | same as B |
| E (chosen) | figure rows 1 to 3, bottom-aligned (align-self end); summary row 4 | 26 / 26 / 26 / 26 / 26 | 709 / 699 / 682 | 650 to 725 (unchanged) | meets both conditions at every band width |

Figures are CSS px from getBoundingClientRect. Void = summary top minus caption bottom. Candidate E is the only one that meets both conditions at every measured band width without moving the text column.

## Chosen layout (E), the change in web/style.css

`@media(min-width:651px) and (max-width:1000px){.hero .hero-content>.hero-art{grid-row:1 / span 3;align-self:end}.hero .hero-type>.hero-summary{grid-column:2;grid-row:4;align-self:start}}`

It replaces the 6b0e739 rule (figure rows 1 to 4; summary row 5, margin -6 px). Picture size is unchanged at every band width: at 651 px the picture is 392 px wide (259 to 651) and the figure 363 px wide (259 to 622), as at HEAD. The picture moves down as the table shows. The picture moves down by 118 px at 651 px, 46 px at 800 px, 8 px at 900 px and 0 at 1000 px, because it is bottom-aligned to the text rows. It stays complete in the fold (figure bottom 630 px at 651 px).

Final figures, working tree (reduced motion, fold 800):

| width | void | summary links | picture box | caption bottom | CTA box | detail box | hero bottom |
|---|---|---|---|---|---|---|---|
| 651 | 26 | 656 to 709 | 259,292 to 651,554 | 630 | 29,351 to 211,409 | 29,650 to 243,725 | 741 |
| 800 | 26 | 646 to 699 | 315,220 to 800,543 | 620 | 36,365 to 218,423 | 36,640 to 299,689 | 715 |
| 900 | 26 | 629 to 682 | 354,182 to 900,547 | 603 | 41,387 to 269,431 | 41,623 to 338,672 | 698 |
| 1000 | 26 | 661 to 714 | 392,174 to 1000,579 | 635 | 45,421 to 273,465 | 45,655 to 376,705 | 730 |
| 1001 (not in the band) | n/a (desktop keeps the summary in column 1) | 525 to 584 | 313,262 to 1001,616 | 636 | 45,418 to 222,462 | 45,466 to 382,515 | 756 |

The void figure at 1001 is negative because the summary is in column 1 there; the band rule does not apply at 1001.

## Version bump

style.css?v=28 becomes ?v=29 in web/index.html, web/what/index.html, web/range/index.html and web/install/index.html (the four pages that link the stylesheet). The browser's cache window for the stylesheet is 600 s (max-age=600), so the bump makes the new layout reach a returning visitor once the cached HTML expires.

## Gates on the working tree

validate_skills exit 0; cross gate PASS (motion cross 0 at 375, 390, 900, 1001); cross band total 0 at 651, 700, 800, 900, 1000; check_floor PASS; overflow 0 at 360 to 1440; contrast light fails [] at 375, 651, 800, 900, 1000, 1280; check_links OK.

Hook triage (impeccable post-edit hook): it flagged low-contrast text on web/range/index.html (8) and web/install/index.html (5). Neither page's text was changed (the edit there is the version string). The contrast preset on both pages, at 651 and 1280 px, reads fails [] now and at HEAD. The hook findings are not from this change; no ignore has been persisted.

## The unexplained Tab run (live, before this round)

The live probe read, at 651 px: focused, animation name none, opacity 1, no current time. Cause, measured: the probe pressed Tab before the stylesheet had applied. Reproduced with a copy whose style.css is held for 1.5 s (tools/tab_probe.py, --no-wait-css): cssReady false, animation none, opacity 1, no currentTime (2 of 2). With the default wait: cssReady true, animation beat-settled running (currentTime 150 and 67 ms), opacity 1 at focus (the reveal rule holds). The probe now waits for the stylesheet by default and records cssReady.

## Decisions on the open items (logged in DESIGN-LOG.md)

O6 hero copy: kept as shipped, no copy change (see the log). Open item 3 (the empty block under the caption): closed by this layout, 26 px void at 651 to 1000 px. Open item 5 (desktop summary links 24 px at 1001 px and up): accepted, the 2.5.8 minimum is 24 px and the 40 px gaps (Mace R20b F5). Open item 8 (masthead caption hidden 1001 to 1099 px): accepted, the hide answers the measured collision (Mace R22 F1, ADAPT M30).

## Not measured in this round

Real Tab presses were run on the summary links (see the corrections section). Browsers other than Chromium were not run.


## Additions after Krug's F5 (column two and headline, 651 and 800 px)

| width | headline box, HEAD (f5c790c) | headline box, final | column two top (figure), HEAD | column two top, final |
|---|---|---|---|---|
| 651 | [27,174,243,333] | [27,174,243,333] | 174 | 292 |
| 800 | [34,174,299,347] | [34,174,299,347] | 174 | 220 |

The figure box at 651 px: HEAD 259,174 to 622,512 (363 by 338 px); final 259,292 to 622,630 (363 by 338 px). The figure is the same size and moves 118 px down. The headline does not move (its box is unchanged between HEAD and the final state). The figure's top moves from 174 to 292 px at 651 px and from 174 to 220 px at 800 px, because it is bottom-aligned to the text rows; the figure keeps its size. The 118 px lower placement is the cost of closing the 223 px void with the picture's top, and the picture's bottom (554 px at 651 px) stays inside the fold.


## Corrections after the round (Cairo R27 F3 to F5)

- F3: the picture's width is unchanged. At 651 px the picture is 392 px wide (259 to 651) and the figure 363 px (259 to 622), the same as HEAD. The earlier phrase "363 to 392 px wide" is replaced by these figures.
- F4: the new layout reaches a returning visitor once the cached HTML expires (the HTML links ?v=29 only after its cache window; the stylesheet itself has max-age=600). The phrase "at once" is withdrawn.
- F5: candidate E is the only candidate that meets both written conditions and keeps the detail box in the fold (650 to 725 px). Candidate C meets both written conditions (void 16 px; summary 581 px bottom) but moves the detail box to 754 to 828 px, which is partly below the 800 px fold. The detail-in-fold condition is added to the record.


## Corrections and applied fix after round R27 (Mace F3 and F7, Debord F4 and F5)

- Mace F3: real Tab presses are needed for this change. DOM order is unchanged, but focus visibility depends on position, so the summary links were checked by real key presses (tools/tab_probe.py, the summary link as target at 651 and 800 px): the link takes focus with focus-visible true, its opacity 1 and its parent's opacity 1 (the reveal rule, style.css:404). The earlier phrase "not needed" is withdrawn.
- Mace F7: the void is measured to the summary's box top (656 px at 651 px, 646 at 800 px). The link text starts 9 px below the box top (665 and 655 px), so the gap from the caption to the first link text is 35 px at 651 px.
- Debord F4 (applied, measured): the superseded declarations `.hero .hero-summary{grid-row:5}` and `grid-row:1 / span 5` on the band's figure were deleted. Both were overridden by the new rule (specificity 0,3,0 against 0,2,0). Every band position (figure, picture, description, detail, CTA, summary, hero bottom) at 651, 800, 900 and 1000 px is identical before and after the deletion; no reference to the removed declaration remains.
- Debord F5: "inside the fold" holds for the 800 px fold the criterion names. The summary links end at 709 px at 651 px and 699 px at 800 px, so they also fit a fold 710 px tall at 651 px (and every band width measured is shorter than that at 800). A shorter fold than about 710 px would cut the links at 651 px.
- Cairo F3 to F5 (round R27): corrected in the section above.


## Round R28 (whole round on the final state) and its disposition

Seats: Cairo, Krug, Debord and Mace, each one agent (panel/layout-R28/). Verdicts: Krug PASS; Debord OBJECT on F2 (dead align-self:start, then deleted); Cairo OBJECT on F3 and F4 (wording and the untraceable 363 px figure; both corrected in this file); Mace OBJECT on F4 and F6.

Verification re-seats (not WHOLE rounds, not counted against the cap): Debord F2 PASS; Cairo F3 PASS after the figure boxes were printed (line 69); Cairo F4 PASS (withdrawn sentences edited in place).

Mace F6 (forced colours on the final bytes): measured. tools/measure.py --forced-colors --page index.html at 651 and 800 px, captures runs/dada-gh-pages-max/r27-forced-651.png and r27-forced-800.png. The summary links are underlined and legible; at 651 px they sit at about y 687 and at 800 px at about y 677, inside the fold. Result: PASS.

Mace F4 (Tab order: the summary links are reached before the figure caption link, whose visual position is above them at 651 to 1000 px): DEFERRED at the Polish cap, logged and not chased. Reason: the DOM order is text block, then summary, then figure and caption (summary at offset 2926, figure 3215, figcaption 4587 and its caption link 4752, in web/index.html). It predates R26 and is not changed by R27 or R28. Moving the figure ahead of the summary in the markup changes the screen-reader sequence at every width (the page's reading order), and the phone order does not depend on it: at 650 px and below the stacking is set by CSS order (style.css:397, hero-detail 3, hero-summary 4, hero-art 5). WCAG 2.4.3 asks that focus order preserve meaning and operability; the summary links and the caption link are independent, so the order does not change what a keyboard user can reach or understand. Trigger for resuming it: the next Full run on the hero, or an owner decision on reading order.

Walk: this is the third post-move WHOLE round (R26, R27, R28). The Polish run's cap is three. S2 is not met while Mace's F4 stands as OBJECT; S3 is not met (no two consecutive quiet rounds).


## Live measurement, before and after (the stylesheet deployed at 08f458b)

Before: the bytes of ca49cb7 (web/ exported read-only with git archive to scratch; its style.css hash c654c1d7 is the stylesheet the live site served before the 08f458b deploy, which the first live fetch returned). After: the live site after the Pages run for 08f458b (success, 13:17:55 UTC), mirrored from the served URLs (style.css hash e41a4281, index.html links style.css?v=29).

| width | void before / after | summary links bottom before / after | summary top before / after | description box after (unchanged) | CTA box after (unchanged) |
|---|---|---|---|---|---|
| 651 | 223 / 26 | 788 / 709 | 735 / 656 | 29,441 to 243,614 | 29,351 to 211,409 |
| 700 | 177 / 26 | 763 / 685 | 710 / 632 | 32,441 to 261,590 | 32,351 to 214,409 |
| 800 | 125 / 26 | 752 / 699 | 699 / 646 | 36,455 to 299,604 | 36,365 to 218,423 |
| 900 | 88 / 26 | 735 / 682 | 682 / 629 | 41,463 to 338,587 | 41,387 to 269,431 |
| 1000 | 44 / 26 | 732 / 714 | 679 / 661 | 45,509 to 376,608 (after) | 45,421 to 273,465 (after) |
| 1001 (desktop, not in the band) | -111 / -111 | 584 / 584 | 525 / 525 | 45,313 to 382,412 | 45,418 to 222,462 |

Before 1000 px description and CTA: desc 45,485 to 376,584; CTA 45,409 to 273,453. The summary moves to row 4 under the bottom-aligned picture in the band; the description moves 24 px at 1000 px and the CTA 12 px, both from the figure's own row change, and both stay within the fold.

Tab probe (tools/tab_probe.py, focus-early, 800 px fold; target .hero-cta):
- 651 px before (ca49cb7 bytes): focused, focus-visible, opacity 1, animation beat-settled running, cssReady true.
- 651 px after (live): the same reading, cssReady true.
- 375 px before and after: the same reading on both.
- Blur after (live, 651 px): focus-visible false, opacity 1, animation beat-settled finished (currentTime 680 ms). The animation is not restarted on blur.
