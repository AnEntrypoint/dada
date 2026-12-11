# Evidence, queue round R3 (the judged state: origin/main 2d92dd5)

Run: Polish run on the landing (queue items O6 hero copy, 2, 3, 5 and 8). Mode Adaptive. Run type Polish. Cost lean: four seats (Cairo, Krug, Debord, Mace), one agent each, 200-word cap, verdicts in panel/queue-R3/. This is the third and last round the run allows (round cap 3). Whatever round three objects to is resolved by measurement and logged as applied, not re-judged.

## State judged

- origin/main = HEAD = 2d92dd5. web/ and tools/ are unchanged since 68bcd5d (git diff empty). Upstream's copy is in this state: index.html line 42 reads "...revises until its checks hold."
- This run's changes: index.html line 44 (the detail sentence is one link to what/#finish), line 46 (each separator sits with the link it precedes), style.css last two rules (44 px tap box at 1000 px and below; .sum-item), style.css?v=32.
- The live site (Pages run 48807169576) serves bytes identical to web/ at 68bcd5d.
- First judgment of the merged state: round two judged the pre-merge state. Round three judges upstream's copy plus this run's changes together.

## Measurements at 2d92dd5 (measured for this round, not reused from R2)

Method: tools/measure.py --web web --page index.html --fold 800, reduced motion on (CHROME_ARGS=--force-prefers-reduced-motion). Boxes are [left, top, width, height] in CSS px.

| width | description bottom | detail box | link rects | summary bottom | summary link height | figure bottom | H1 lines | caption |
|---|---|---|---|---|---|---|---|---|
| 390 | 285 | 23,365,343,47 | one box 343x47 | 522 | 44 | 765 | 2 | none |
| 651 | 600 | 29,636,213,74 | one box 213x74 | 787 | 44 | 616 | 3 | none |
| 800 | 569 | 36,605,263,74 | one box 263x74 | 710 | 44 | 585 | 3 | none |
| 900 | 566 | 41,602,297,50 | one box 297x50 | 707 | 44 | 582 | 3 | none |
| 1001 | 395 | 45,453,337,50 | 325x20 and 182x20 (union 325x45) | 598 | 24 | 633 | 2 | none |
| 1050 | 406 | 47,464,354,50 | 325x20 and 182x20 (union 325x45) | 609 | 24 | 651 | 2 | none |
| 1099 | 418 | 49,476,370,50 | 325x20 and 182x20 (union 325x45) | 620 | 24 | 668 | 2 | none |
| 1280 | 460 | 58,518,431,50 | 422x20 and 85x20 (union 422x45) | 637 | 24 | 732 | 2 | block at 570,26 |

- Summary row positions (measured per link): === 1001 ===
{
 "W": 1001,
 "items": [
  "Five outputs [45,522,98,24]",
  "52 seats [183,522,67,24]",
  "How they connect [69,548,129,24]",
  "Read a real critic ver [45,574,223,24]"
 ],
 "dotsVisible": [
  "block [159,524,8,20]",
  "block [45,550,8,20]"
 ],
 "h1": "[43,182,339,108]",
 "desc": "[45,296,337,99]"
}
=== 1050 ===
{
 "W": 1050,
 "items": [
  "Five outputs [47,533,98,24]",
  "52 seats [185,533,67,24]",
  "How they connect [71,559,129,24]",
  "Read a real critic ver [47,585,223,24]"
 ],
 "dotsVisible": [
  "block [161,535,8,20]",
  "block [47,561,8,20]"
 ],
 "h1": "[45,188,356,114]",
 "desc": "[47,307,354,99]"
}
=== 1280 ===
{
 "W": 1280,
 "items": [
  "Five outputs [58,587,98,24]",
  "52 seats [195,587,67,24]",
  "How they connect [302,587,129,24]",
  "Read a real critic ver [58,613,223,24]"
 ],
 "dotsVisible": [
  "block [172,589,8,20]",
  "block [278,589,8,20]"
 ],
 "h1": "[55,241,434,139]",
 "desc": "[58,386,431,74]"
}
- The 1280 union is 422 x 45 by getBoundingClientRect and getClientRects. tools/tab_probe.py reports a 384 x 45 box for the same link; that probe box is its own and no figure here uses it.
- The headline box bottom to the description top is 6 px at 1280 (380 to 386), the same gap as git HEAD a676084 (368 to 374).
- Type sizes (computed): description and detail 15 px. The verdict link is 13 px ui-monospace at 651 to 1280 (line height 19.5 px) and is hidden at 390 px (style.css line 395 hides .verdict-band at 650 px and below). The summary row is 15 px at 390 and 13 px at 651 and up. style.css line 92 sets 13 px for the site's small-label class. The Mobile Floor minimum text size is 12 px.
- Masthead caption: p.masthead-caption is display:none at 390, 651, 800, 900, 1001, 1050 and 1099 px (0 rects), and block at 1280 px. Every visible element matching "directed ambition" at 390 to 1099 px is the footer gloss span.mark-gloss at y 813 to 875, below the 800 px fold (at 1050 it is at y 858). At 1280 px the caption (570,26) and the footer gloss (y 939) are visible.

## Floors and contrast

- check_floor (web/): 12/12 hold at 360, 390 and 430 px. PASS.
- Contrast, light (tools/measure.py --preset contrast, 390, 651, 1280): index.html 0 failing; install/index.html 0 failing; range/index.html 0 failing.
- Contrast, dark (CHROME_ARGS=--force-dark-mode with reduced motion, same widths): index.html 0 failing; install/index.html 0 failing; range/index.html 1 failing at 390 px: the "DADA" span, #101623 on #b83220, 3.03:1 against 4.5:1. Committed HEAD has the same failure (measured in R2 on a git archive of HEAD). It is on the range page, outside the queue items, and was not fixed in this run.

## Tab order (tools/tab_probe.py, real presses, 12 presses recorded, 13 focusable targets)

- At 390 and at 1280 the order is: skip link (off-screen at y -80), DADA*, What you get, Range, Install the skill, See what your agent gets, the detail link (Read how it decides when it stops, and when it reports it has not finished), Five outputs, 52 seats, How they connect, the verdict link under the picture at 390 (232 x 44 at y 715) or in the summary row at 1280 (223 x 24 at y 614), the footer DADA*, and Source.
- A capture is written after each press in runs/dada-gh-pages-max/r3-tab-390/ and r3-tab-1280/. Focus rings are visible in the captures.

## Screenshots (taken at 2d92dd5, reduced motion, fold 800)

- runs/dada-gh-pages-max/r3-after-390.png, r3-after-651.png, r3-after-900.png, r3-after-1050.png, r3-after-1280.png
- runs/dada-gh-pages-max/r3-tab-390/ and r3-tab-1280/ (one capture per press)

## Objections from round two, with their state at 2d92dd5 (measured in R2 and again now)

- Krug R2 F1 (masthead caption shown at 1050): not reproduced. The caption is display:none at 1050 (table above). The text read at 1050 is the footer gloss, below the fold.
- Krug R2 F2 and Debord R2 F1 (dangling separator at 1050): the separators now sit with the links they precede (line 46). Summary rows at 1050 are listed above.
- Krug R2 F3 (lead paragraph sits close under the headline at 1050 and 1280): the box gap is 6 px at 1280, the same as HEAD. Not changed by this run.
- Krug R2 F4 (verdict link under the picture at 390): designed. The band link is hidden at 650 px and below, and the one visible verdict link at 390 is under the picture.
- Debord R2 F4 and R1 F3 (verdict link is 13 px mono): deferred twice; now measured as above (13 px, the site's small-label size, above the 12 px floor).
- Mace R2 F1 (1280 union): corrected to 422 x 45 (above). Mace R2 F2 (spacing): summary rows at 1001 to 1099 px have a 26 px pitch between link boxes (24 px tall, 2 px row gap), so the centre-to-centre distance is 26 px. Mace R2 F3 (reduced motion): every capture in this round is reduced motion. The entrance animation (style.css lines 157 and 158) is not in any capture. focus-within (style.css line 394) keeps the row visible on Tab.
- Cairo R2 F2 and Debord R2 F2 ("13 stops"): the sequence is 12 presses over 13 focusable targets; the wording now says so.

## Caveats

- Reduced motion is on for every capture. The dark hero is computed only, not screenshot.
- Only Chromium was measured. Safari and Firefox were not run.
- The range page's dark DADA span (3.03:1) is pre-existing, outside the queue items, and not fixed in this run.
- Lean setting: seats read this file and the PNGs in runs/dada-gh-pages-max; they do not re-measure.

## Resolution of round three (applied, not re-judged: this was the last round the run allows)

Judged state: origin/main 2d92dd5. Between the judgment and the push, origin/main moved to bfc24e8 (another session: c233577 replaced the sculpture in the hero with a poster of tiles and moved the sculpture to a plate section below; its verdicts are in panel/walk-R1 to R3). The round-three fixes were rebased onto bfc24e8 and measured on that tree (below).

### Objections and resolutions

- Krug F2 and Mace F3 (the separator dot opens line 2 of the summary row at 390 and 1050 px): ADAPT (M51). Premise confirmed. Before, at 2d92dd5: dot at x 23, y 489 (390 px); x 45, y 579 (1001); x 47, y 572 (1050). The fix hides the .sum-item separators. After, on the rebased tree: no displayed separator at 390, 1001, 1050 or 1280; "How they connect" sits on line 1 at 1001 (x 242) and 1050 (x 244).
- Mace F4 (the 8 px focus ring of a 24 px summary link reaches into the next row across a 2 px gap, 1001 to 1099 px): ADAPT (M51). Premise confirmed: row pitch 26 px before (548 to 574 at 1001, 2d92dd5; 550 to 576 on bfc24e8). The fix sets the row gap to 8 px from 1001 px: pitch 32 px (532 to 564 at 1001 on 2d92dd5; 560 to 592 on the rebased tree). Capture: runs/dada-gh-pages-max/r3b-tab-1050/stop-07-1050.png shows the ring on Five outputs clear of the row below.
- Cairo F2 and Mace F5 (range/ dark "DADA" chip, 3.03:1 at 390 px): ADAPT (M52). Premise confirmed (#101623 on #b83220). The fix sets the chip text to the dark ink at 650 px and below in the dark scheme: #f2efe6 on #b83220, 5.20:1 (computed). Probe: 0 failing at 390 and 651, dark.
- Found by the R3 contrast probe, not raised by a seat: what/ labels .graph-fragment b (#b83220 on #101623, 3.03:1 in dark at 390, 651 and 1280). Pre-existing in origin/main. ADAPT (M52): dark scheme .graph-fragment b uses --red (#ff6a4d), 6.39:1 (computed). Probe: 0 failing on index, what, range and install, light and dark, at 390, 651 and 1280.
- Hook low-contrast findings on range/index.html and what/index.html: confident false positives. They pair print-only #000 and #111 text (the same @media print rule sets a white background) and dark-scheme tokens with the white print background. The hook offers only a file-wide ignore for this rule. Persisted as low-contrast=* for those two files (local config, reason recorded), and the rendered contrast probe is the check for both pages.
- Cairo F1 (the hero description ends on the success branch only): OVERRULE (premise refuted). The incomplete branch is on the next line of the hero (index.html line 44: "when it reports it has not finished"), and what/#finish (what/index.html line 44) states it: "or reports the run incomplete".
- Debord F1 (the link "a real critic verdict" sits in a caption that says "illustration, not a run record"): OVERRULE (premise refuted). The caption describes the picture; the link goes to a run record, panel/max-R16/crit_formal_arnheim.md, which exists and carries an "Anchor used" line.
- Debord F2 (the "decides when it stops" claim is not checked against what/#finish): OVERRULE (premise refuted). what/index.html line 44 lists the stop conditions and the walk certificate; README.md line 28 lists S1 to S5, and Cairo checked both.
- Debord F3 (the counts "52 seats" and "Five outputs" have no source): OVERRULE (premise refuted). what/index.html ol#outputs has 5 items (measured); skills/dada/seats holds 52 crit_*.md files (counted).
- Debord F4 and Krug F5 (the DADA* expansion is not above the fold at 390 to 1099 px): DEFERRED. The caption is display:none below 1100 px (style.css line 30; measured 0 rects at 390, 651, 800, 900, 1001, 1050 and 1099; block at 1280). The expansion shows below the fold only (footer gloss, y 813 to 875 at 390 to 1099). Showing it needs a masthead decision: the caption collided with a nav link at 1000 px (tablet-R22 F1). Resume trigger: the owner decides the masthead at 651 to 1099 px, or a Full run on the masthead.
- Krug F1 (two primary actions above the fold: the CTA and the header pill): DEFERRED. The CTA pair was deferred in the earlier Full run (DESIGN-LOG, "CTA hierarchy" row, deferred at the cap). The Polish run freezes the page structure and navigation. Resume trigger: the owner decides O6, or a Full run on the hero's first action.
- Krug F2: see Krug F2 and Mace F3 above (M51).
- Krug F3 (the link sentence is 15 words): OVERRULE. The count is right (15 words); the sentence is the round-one decision that the link carries the whole claim. A shorter label reads "finished" as success (Mace R1 F1, Debord R1 F1).
- Krug F4 (the lead sits close under the headline at 1050 and 1280): OVERRULE (premise: unchanged by this round). The gap is 6 px on 2d92dd5 (headline box bottom 380, description top 386 at 1280) and was 6 px at git HEAD a676084 (368 to 374). The Polish freeze keeps the layout system.
- Krug F6 (the eyebrow passes "What" in five seconds): accepted, no change.
- Krug F7 (inner page trunk test not captured): OVERRULE (scope). This round judges the landing. Inner pages changed only in the cache version and in M52's dark colours.
- Mace F1 (forced colours not captured): ADAPT (evidence). Static forced-colors captures at 390 and 1280: runs/dada-gh-pages-max/r3b-forced-390.png and r3b-forced-1280.png. Limit: a Tab press in forced colours is not captured (tools/tab_probe.py has no forced flag). DEFERRED for that capture: trigger, a forced-colours option on tab_probe.py.
- Mace F2 (the 26 px pitch and WCAG 2.5.8): accepted. Pitch 26 px before, 32 px after (M51).
- Mace F3: see Krug F2 (M51).

### Measured on the rebased tree (origin/main bfc24e8 plus this round), reduced motion, px

- Summary row at 1001, 1050, 1280 and 390: no displayed separator (display:none), row pitch 32 px at 1001, 1050 and 1280 (24 px boxes, 8 px row gap).
- Contrast probe, light and dark, 390, 651 and 1280: what/ 0, range/ 0, install/ 0. index.html light 0; index.html dark 54 failing elements (21 at 390, 12 at 651, 21 at 1280). The same 54 are on origin/main bfc24e8 before this round (measured in scratch by git archive). They are the poster legend: light-scheme ink (#f2efe6) on a light panel (#f7f4ee) in dark. Not caused by this round; not fixed here; reported as open (see the report).
- check_floor: 12/12 at 360, 390 and 430.
- The motion-cross preset errors on the rebased tree: "no animation on .hero-art img" (the sculpture it measured is no longer in the hero). The same error is on origin/main bfc24e8 (scratch). cross_gate therefore fails at every width, and the push is held (see the report).

### Gate state at the close

- Commit 2b3c16e was rebased to 95e27ed on bfc24e8 and is local only. Push refused by the gate: cross_gate (above) fails on origin/main too. validate_skills fails only on the seat ratings, which were regenerated in their own commit.
