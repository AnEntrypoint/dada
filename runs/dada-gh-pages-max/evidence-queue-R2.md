# Evidence, queue round R2 (after the R1 objections)

Run: Polish round on the landing, queue items 1 (hero copy, O6), 2, 3, 5, 8. Mode Adaptive. Cost lean: four seats, one haiku agent each, verdicts to panel/queue-R2/. This is the second and last round the dispatcher allowed (one WHOLE round, then one more if objections remained).

## State judged in this round

- Hero detail (index.html line 44): one sentence, the whole phrase is the link to what/#finish: "Read how it decides when it stops, and when it reports it has not finished." The claim it repeats (index.html line 42) is unchanged.
- Rule added, last line of web/style.css: @media(max-width:1000px){.hero-detail a{display:inline-flex;align-items:center;min-height:44px}}. Reason: the Mobile Floor failed without it (check_floor: under44 n=1 at 360, 390, 430; the link box was 43 px at 390). With it: 12/12 hold at 360, 390 and 430.
- Stylesheet cache version is v=31 on index.html, what/index.html, range/index.html and install/index.html (was v=30).
- Nothing else changed in this round.

Measured link box of the detail link (getClientRects, px): 390: 343 x 47 (one box); 651: 213 x 74 (three lines); 800: 263 x 74; 1280: two inline rects, 422 x 20 and 85 x 20 (union 384 x 45), desktop, outside the 1000 px rule.

## Hero after the change (measure.py, reduced motion, index.html)

| width | detail height | H1 lines | summary bottom | figure bottom | summary link height | caption display | document width |
|---|---|---|---|---|---|---|---|
| 375 | 47 | 2 | 546 | 782 | 44 | none | 375 |
| 390 | 46 | 2 | 522 | 765 | 44 | none | 390 |
| 651 | 75 | 3 | 765 | 640 | 44 | none | 651 |
| 800 | 74 | 3 | 735 | 610 | 44 | none | 800 |
| 900 | 49 | 3 | 732 | 607 | 44 | none | 900 |
| 1001 | 50 | 2 | 598 | 633 | 24 | none | 1001 |
| 1050 | 50 | 2 | 609 | 651 | 24 | none | 1050 |
| 1280 | 49 | 2 | 649 | 732 | 24 | block | 1280 |

Before this round's change (R0 state, for comparison): detail 47, 46, 75, 49 and 49 px at 375, 390, 651, 900 and 1280; summary bottom 546, 522, 765, 732 and 649.

## Resolution of the R1 objections (each measured before it was resolved)

- Krug F1, Mace F1, Debord F1 (the link was only "finished"; reads as success): ADAPT. The whole phrase is the link, and the sentence says the run may stop or report it has not finished, as what/index.html line 44 says.
- Krug F1 (tap height, 43 px at 390): ADAPT (premise confirmed: check_floor FAIL). Rule above. Now 47 px at 390 and 74 px at 651.
- Mace F2, Krug F3 (Tab focus on the new link, forced colours at 651, a capture at 1050): ADAPT, captured. Tab stop 6 is the new link in DOM order at 390 and 1280 (sequence of 12 real presses; 13 stops in all): queue-tab-390/stop-06-390.png and queue-tab-1280/stop-06-1280.png. Forced colours: queue-forced-651.png. Width 1050: queue-after-1050.png.
- Debord F2 (the old wording wrapped "finished." alone at 651): premise refuted by the new wording, which wraps to three lines at 651 px (last line 113 px); the old wording no longer exists. OVERRULE (premise refuted: the old sentence is gone; the new one has no one-word line).
- Cairo F1 (Q5 cited the 16 px as a row gap): ADAPT in the evidence. style.css line 96 is gap:2px 16px, so the row gap is 2 px and the column gap is 16 px. The 24 px desktop height is min-height:24px at line 244; line 291 sets 44 px at 650 px and below. The Q5 decision rests on the 24 px height alone.
- Cairo F2, Debord F4, Krug F2 (the 200 to 230 px void under the caption at 900 px is not in the capture): ADAPT by measurement. The figure dates from R22, before the picture was enlarged 17% in R23 (tablet-R23). Measured now at 900 px from the DOM: figure 354,210,860,607 (bottom 607); summary top 633; hero section bottom 748. The empty band under the picture is 26 px (607 to 633), and 16 px from the summary bottom (732) to the section bottom (748). The 230 px figure is retired.
- Debord F3 (the verdict link, the only proof of the headline, is the smallest mono text in the hero): DEFERRED. It is a typography decision on the band summary row, outside the queue items. Resume trigger: a Full run on the hero first action, or the owner's decision on the summary row.

## Queue items decided (with measured figures)

- Q2, band headline three lines at 651 to 1000 px: keep. Measured: H1 is 3 lines at 651, 800, 900 and 1000, 2 at 1001 and above (table). R1 Krug F1-type and Mace F3 PASS on the same figures.
- Q3, empty band under the picture: keep. Measured now 26 px at 900 (above). The 230 px figure is retired (above).
- Q5, desktop summary links 24 px tall at 1001 px and up: keep 24 px. Measured: link boxes 24 px at 1001, 1050, 1099, 1100 and 1280; row gap 2 px, column gap 16 px (line 96). WCAG 2.5.8 AA minimum is 24 CSS px. Mace full-R2 F4 asked for this measurement; the boxes now meet it.
- Q8, masthead caption hidden from 1001 to 1099 px: keep hidden. Measured: caption display none at 375 through 1099 and block at 1100 and 1280. Mace tablet-R22 F1 measured the collision with a nav link at 1000 px; hiding it removed that collision.

## Checks run on the final state

- check_floor (web/): 12/12 hold at 360, 390 and 430 px.
- Contrast probe (tools/measure.py --preset contrast): index.html, 0 failing text elements at 390, 651 and 1280 in light; 390 in dark (earlier 651 and 1280 dark, 0 failing). install/index.html: 0 failing at 390, 651 and 1280 light and 390 dark. range/index.html: one failing element in the dark scheme at 390 px, the "DADA" span (#101623 on #b83220, 3.03:1 against 4.5:1). The committed HEAD has the same failure (measured on a git archive of HEAD into the scratch folder). Pre-existing, not in this round, not ignored; left open and reported.
- Detector (impeccable detect): index.html shows only the cramped-padding note on the hero summary, which the earlier triage left open (the row measures 13 to 23 px below the rule). Range and install: the low-contrast findings for install are ignored (file-scoped, reason recorded: its probe is clean); for range they are not ignored, because the probe finds a real dark-scheme failure there.

## Screenshots (after the last edit: web/style.css and web/index.html)

- runs/dada-gh-pages-max/queue-after-390.png, queue-after-651.png, queue-after-900.png, queue-after-1050.png, queue-after-1280.png
- runs/dada-gh-pages-max/queue-forced-651.png
- runs/dada-gh-pages-max/queue-tab-390/stop-06-390.png and queue-tab-1280/stop-06-1280.png (real Tab presses, DOM order)
- Before (for comparison, R0 state): runs/dada-gh-pages-max/queue-before-390.png, queue-before-651.png, queue-before-900.png, queue-before-1280.png

## Caveats

- Reduced motion is on for every capture. The dark hover and dark hero are computed-only for index.html, as in the Full run.
- The desktop link at 1280 is two inline rects of 20 px (union 45 px); the 44 px rule applies at 1000 px and below, where the summary links are 44 px too.


## Corrections and resolution of the R2 objections (applied, not re-judged: this is the last round the dispatcher allowed)

Final state for this section: web/index.html (line 44 detail sentence, line 46 summary grouping), web/style.css (last two lines: the detail rule at max-width 1000 px and the .sum-item rule), style.css?v=32 on index.html, what/index.html, range/index.html and install/index.html. The screenshots listed above were re-taken after these edits (queue-after-390, -651, -900, -1050, -1280; queue-forced-651; queue-tab-390 and queue-tab-1280).

Hero detail geometry, measured by element (px, [left, top, width, height]); paragraph = .hero-detail; link = .hero-detail a (getBoundingClientRect union, and each getClientRects box):

| width | paragraph | link union | link line boxes |
|---|---|---|---|
| 390 | 23,365,343,47 | 23,365,343,47 | one box |
| 651 | 29,660,213,74 | 29,660,213,74 | one box (three lines) |
| 800 | 36,630,263,74 | 36,630,263,74 | one box (three lines) |
| 900 | 41,627,297,50 | 41,627,297,50 | one box (two lines) |
| 1001 | 45,453,337,50 | 45,455,325,45 | 325x20 and 182x20 |
| 1050 | 47,464,354,50 | 47,466,325,45 | 325x20 and 182x20 |
| 1280 | 58,531,431,50 | 58,533,422,45 | 422x20 and 85x20 |

The 44 px rule applies at 1000 px and below (every row there is 44 px or more). At 1001 px and up the link is two inline boxes of 20 px; its union is 45 px tall.

Summary row (after grouping, .sum-item): at 1050 px the separators no longer end a line. Line 1 is "Five outputs" and "· 52 seats"; line 2 is "· How they connect"; line 3 is the verdict link. Link boxes at 1050 are 24 px tall with a 26 px pitch between rows (y 533, 559, 585). At 390 the summary rows are 44 px tall (y 426, 478), and the summary bottom is 522 as before.

Tab order (tools/tab_probe.py --sequence 12, real presses): 13 focusable targets at 390 and at 1280. The order is skip link, DADA, What you get, Range, Install the skill, See what your agent gets, Read how it decides when it stops, and when it reports it has not finished (stop-06 is the focus after the seventh press), Five outputs, and onwards to the verdict link. The sequence records 12 stops; the page has 13 focusable targets.

Resolution of each R2 objection:

- Krug F1 (masthead caption shown at 1050 px): OVERRULE (premise refuted). The masthead caption is display:none at 1001 to 1099 px (DOM probe: p.masthead-caption, display none, 0 rects at 1001, 1050, 1099; it returns at 1100 px). queue-after-1050.png shows no caption in the masthead. The text Krug read is the footer gloss "* = Directed Ambition Design Agent", at y 858 to 875, below the 800 px fold. The 1000 px collision Krug asked about is covered by the same rule (caption display none at 1000 px).
- Krug F2 and Debord F1 (dangling separator at 1050 px): ADAPT (M49). Each separator is grouped with the link it precedes. Measured after the change: no line ends with a separator.
- Krug F3 (lead paragraph about 10 px below the headline at 1050 and 1280): OVERRULE (premise: unchanged by this run). The headline box bottom and the description top at 1280 px are 368 and 374 in the pre-run baseline (git HEAD a676084, measured at the start of this round), and are the same now. The margin rule at 1001 px and up is unchanged. This is a pre-existing gap, not a regression, and it is not a queue item.
- Krug F4 (the verdict link sits below the picture at 390 px, away from the summary row): OVERRULE (premise: the designed phone layout). At 650 px and below the band link is hidden (style.css line 395), and the caption link under the picture is the one visible verdict link. Moving it into the summary row would show two verdict links at 390 px, which is the defect R0 measured (M45).
- Debord F2 and Cairo F2 (the "13 stops" and "stop-06 is the seventh press" wording): ADAPT (wording). Corrected above: 12 presses, 13 focusable targets, stop-06 after the seventh press.
- Debord F3 and Cairo F3 (the before set shows the committed HEAD sentence, not the round-one wording): ADAPT (label). The before set (queue-before-390, -651, -900, -1280) is git HEAD a676084, the state before this run's copy change. The round-one wording was not re-captured; the R2 evidence does not rely on it, and its measurements stay in evidence-queue-R1.md.
- Debord F4 (the verdict link is one 13 px mono line; the only proof behind the headline): DEFERRED (same as round one, Debord R1 F3). It is the typography of the whole summary row (mono 13 px, line 96 and the summary rule), not one link. Resume trigger: a Full run on the hero first action, or the owner's decision on the summary row type.
- Cairo F1 (the detail table mixed the paragraph and the link box, so the 390 and 651 figures differed by 1 px from the link box): ADAPT. The table above names the element of each column.
- Mace F1 (the 1280 union was 384 x 45 in my note): ADAPT. The union is 422 x 45 (measured by getBoundingClientRect and by the line boxes). The tab probe reports a 384 x 45 box for the same link at 1280; that is the probe's own box, not used for any figure here.
- Mace F2 (26 px centre-to-centre spacing at 1001 to 1099 not recorded): ADAPT. Recorded above (pitch 26 px at 1050).
- Mace F3 (captures run with reduced motion, so the opacity entrance is never shown): ADAPT (caveat). Every capture in this round used reduced motion (RM); the entrance animation (style.css lines 157 and 158) is not in any capture. Focus is covered by focus-within (line 394) and the Tab captures.

Measured figures from the R1 evidence that are retired: the 200 to 230 px void at 900 px (dates from R22, before the 17% picture enlargement in R23). At 900 px now the figure is 607 bottom, the summary top is 633, so the space under the picture is 26 px, and 16 px separates the summary bottom (732) from the section bottom (748).


## Merged state, after the rebase onto origin/main e576092 (applied, not seated)

Upstream (two lanmower commits, 0e17861 and e576092, another session) changed the same page before this push. The shipped page is that upstream state plus this round's changes. The four seats judged the state before the merge; this section records the merged state, which no seat has judged.

- index.html line 42 (description): upstream removed "or says plainly they do not". It now reads "...and revises until its checks hold." The "claim it repeats" statement above is therefore no longer true of the merged page. The description keeps the claim; line 44 is the pointer sentence of this round.
- install, range and what/ copy and the style.css rules (nav-long at 650 px, the phone animations on the hero, the install pre rules) are upstream's; this round does not change them.
- Cache version: v=32 on all four pages (upstream was v=30).

Merged measurements (measure.py, reduced motion, index.html; px):

| width | description (box) | detail (box) | summary bottom | figure bottom | summary link height | H1 lines |
|---|---|---|---|---|---|---|
| 390 | 23,192,367,285 | 23,365,367,411 | 522 | 765 | 44 | 2 |
| 651 | 29,451,243,600 | 29,636,243,710 | 787 | 616 | 44 | 3 |
| 900 | 41,467,338,566 | 41,602,338,651 | 707 | 582 | 44 | 3 |
| 1001 | 45,296,382,395 | 45,453,382,503 | 598 | 633 | 24 | 2 |
| 1050 | 47,307,401,406 | 47,464,401,514 | 609 | 651 | 24 | 2 |
| 1280 | 58,386,489,460 | 58,518,489,568 | 637 | 732 | 24 | 2 |

The summary bottom at 651 is 787 px (before the merge, 765), and at 900 it is 707 px (before, 732). Both are inside the 800 px fold. The cause is the merged stylesheet; it has not been isolated in this round.

Mobile Floor after the merge: check_floor 12/12 at 360, 390 and 430 px. Skill validator: the seat ratings had gone stale again after the upstream ledger rows; they are regenerated in their own commit, and rate_seats --check reports "ratings current".
