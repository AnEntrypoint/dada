# Critic Provocateur (Debord) — R5 WHOLE, max3

Basis: evidence-r5.md; all r5-{home,what,range,install}-{1280,375}.png and r5-print-{index,what-index,range-index,install-index}-p1-1.png viewed; pixel scans of the r5 rasters themselves (nav ink-column gaps excluding the underline row, fragment colour census, home-375 ink rows). M50 claims re-measured in the rasters, not taken from source.

## M50 claims — verified in the r5 rasters

- Current-page spans spaced: PASS. what-1280 "What you get" (bold span) — blank columns between t/y = 6 (810→817). install-1280 "Install the skill" (bold span) reads spaced in the raster and its enlarged crop. range-1280 current "Range, where it applies": e ends x=925, comma ink x=927–928 — 1 blank column, no space before the comma.
- Seat links: PASS. All five hrefs in web/what/index.html now point at panel/max3-R1/ (crit_prov_debord, crit_prov_shklovsky, crit_formal_arnheim, crit_use_krug, crit_evid_cairo). F2 of R4 closed.
- Fragment relation words red-deep: PASS. Enlarged crops of both what rasters show "informs" and "basis of" in the darker red, distinct from the bright-red left border. Exact-colour census of the rasters: rgb(184,50,32) (= --red-deep) core pixels cluster in the fragment at x266–380, y530–558 @1280 and x88–285, y669–694 @375; no (233,65,39) core pixels in the relation words. Contrast recomputed from those hex values: #b83220 on #f2efe6 = 5.20:1 (was #e94127 = 3.48:1), as claimed.
- Install command @375: IMPROVED (R4 F5 note substantially closed). In r5-install-375 the command box's bottom border is now visible in the raster, above the scrollbar rows (bright scrollbar rows begin ~y800; box bottom sits above them), consistent with the claimed bottom 789.3 @812 fold.
- Print p1s: PASS as legible sheets. Home print carries the poster full-width with caption; what print opens with slogan + fragment (relation words black on white, legible) + Cairo box; range print is identity-first (three DADA chips first); install print shows "npx skills add AnEntrypoint/dada -s dada" dark on white. No print defect rises above note level.
- Home detail below the 812 fold @375: as claimed in the raster (detail absent from the 375 frame).

## Findings

### F1 — Andon (residual) — desktop Range link still reads "Range , where it applies" on home, what, install
Location: r5-home-1280, r5-what-1280, r5-install-1280 nav, the (non-current) Range link.
Evidence (ink columns, y34–54, underline excluded): home/what — "Range" e ends x=926, comma ink x=931–932: 4 blank columns before the comma, and 4 blank columns after it (932→937, comma→w). That 4px is a full inter-word space — identical to the What|you word gap on the same line (812→817 = 4). On range-1280, where Range is the current-page span, the same measurement gives 1 blank column before the comma (925→927) and 5 after (928→934). In the enlarged nav crops the link's underline also breaks at exactly that point, and the raster reads "Range , where it applies" while the bold current span on range reads "Range, where it applies". Cause, corroborated in source: the M50 desktop rule `.masthead nav a{display:inline}` (style.css:379) loses on specificity to the base `.masthead nav a:not(.pill){display:inline-flex}` (style.css:207), so plain links stay flex with the .25em gap (style.css:353) while nav>span — equal specificity, later rule wins — went inline. That is why the current-page spans are fixed and the links are not: half of my R4 Andon F1 is repaired, the other half is still on every desktop page that is not range/, first line of reading.
Demanded change: remove the flex/gap mechanism from desktop nav links with a selector that actually beats the base rule (or delete flex/gap from the base rule and re-add it only inside the ≤650px block). Re-prove on home/what/install @1280 in the raster: comma gap = 1 blank column as on range current, underline continuous through "Range, where".

### F2 — note — home @375 first screen is still a stamp over a void
Evidence: r5-home-375 pixel scan — rows 700–799 contain 0 dark pixels; the MAKE/BREAK/REMAKE poster sits as a small centered stamp mid-frame and the caption ends ~200px above the 812 fold, leaving blank paper as the closing gesture of the phone screen. M50(4) pushed the detail below the fold; the void it leaves is the same one my R4 F4 recorded. Recorded as a note per the other seats' R5 judgment; not blocking alone.
Demanded change: none demanded this round; if the void remains at final, the fold-clearance claim should stop being quoted as a virtue of the composition.

### F3 — note — slogan repetition and the apologizing illustration persist
Evidence: what-1280/375 H1 still repeats home's "Critics who push back." verbatim before "Five things you get back.", and the home hero still carries "ILLUSTRATION, NOT A RUN RECORD" plus the run-record link (1280, 375, and print p1) — the decoration still announces its own non-evidence status on every surface. Four seats judged this a note in R5; I concur it is not blocking, and record it so the final round does not mistake repetition for argument.

## Summary

M50 verifies on current-page spans (spaced, comma attached on range), on all five seat links, on the red-deep fragment words (5.20:1 in the raster's own pixels), and substantially on the install @375 box. But the R4 Andon's other half survives in the rasters themselves: the desktop Range link still has a full 4px space before its comma on home, what and install — measured, not taste. Fix the specificity so links go inline like the spans, re-shoot the three 1280 navs, and this passes; F2–F3 remain recorded notes.

OBJECT
