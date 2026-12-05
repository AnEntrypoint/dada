# PersonalPortfolio redesign (Full, Adaptive, lean) 2026-12-05

Brief (owner): "redo personal portfolio itself sleek design, on another page the old one, and better visualization of all sites, show lots of sites, bigger, snapshot the old branch here too". Nothing from this run is kept in the portfolio repository; the old design is snapshot branch `snapshot/portfolio-2026-12-04-before-revamp` (35835b9) and the page `/classic/`. Shipped on main as e6923a6.

## Traversal Plan and Frontier
Mode Adaptive, run type Full, cost lean. Pages: home (contact sheet), `/classic/` (previous design, noindex). Concept: a light table / contact sheet; all 93 sites at once as a ranked wall of frames, detail in a loupe dialog.
- DONE: R0 premortem (5 seats, all OBJECT; old site 22,188 px tall wide and 52,519 px phone, 94 first-screen targets under 44px, two 404 images); landing wall; loupe; grade chart; per-type sheets; build-time check; R1 (5 seats) and fixes.
- OPEN: S3 (one more quiet WHOLE round not run); owner grade not given; Shklovsky, Holmes, Tufte seats skipped (lean), haiku seats, one round only; Breaker escalation not run; liveness of every linked site unverifiable (all `*.shadw.app` return 503 from the sandbox).

## Decision Records
- D1 Concept change, not finish: the old page was a feed of cards; the owner asked for the whole portfolio seen at once. Advanced pole: 93 frames as one poster. Acceptable pole: every frame is a 44px button with a name, grade and type on focus, hover and in the dialog.
- D2 Palette from the topic: the four-colour printing process (magenta business, cyan maps, yellow tools, key/light grey guides) plus one spot orange for grade stamps. Night zone for hero, grades, about, contact; proof-paper zone for sheets with darker inks of the same hues. Measured min pairwise dE76 39.9 (night), 42.6 (day).
- D3 First-screen version: wide shows all 93 frames (bottom edge y=741 at 1280x800); phone shows a summary (count, four type chips, 12 best frames, "See all 93 sites", bottom y=535 at 375x812) with the full wall behind the button.
- D4 No "live" claim: page says "93 sites" and ties nothing to a link check.
- D5 Shadw files: anchored `.vercelignore`, absolute og:image, build fails when they disagree (`_src/build.py`).

## Panel Reports
#### R1 (WHOLE, 5 seats, rendered screenshots, measurements in evidence file)
Krug OBJECT, Cairo OBJECT, Debord OBJECT, Mace OBJECT, Johnson OBJECT.

#### Resolutions, round R1
| Finding | Resolution |
|---|---|
| Krug + Debord + Cairo: LD and S placeholder frames unexplained | ADAPT: placeholder tiles now read "no image yet" |
| Krug: desktop frames carry no names | ADAPT: a readout under the wall names the frame on hover and focus; lede now says it is a portfolio by SolutionsAsService |
| Krug: internal process (DADA ledger, "owner's grade") presented to visitors | ADAPT: ledger sentence removed; grade explained as the owner's rating |
| Krug: move explanation to /about, merge chips with Browse by type | DEFERRED: kept on the page, no /about page in this run |
| Krug + Cairo: "still waiting" reads as a queue | ADAPT: "62 not yet graded" |
| Debord: stamps assert quality without a criterion | ADAPT: one-line definition of a grade above the chart |
| Debord: concept sites look shipped | ADAPT: a visible "Concept" band on those frames (derived from project data) |
| Cairo + Johnson: grade chart has no legend and segments are unlabelled | ADAPT: legend and a count in each segment |
| Cairo + Johnson: chart colours differ from wall edge colours | ADAPT: grades section moved to the night zone so it uses the same tokens |
| Cairo: segments start at different x, hard to compare types | DEFERRED: counts labelled instead of one row per type |
| Johnson: type edge too thin | ADAPT: 4 px to 6 px |
| Johnson: dark frames merge with the ground | ADAPT: 1 px light hairline on every frame |
| Mace: white text on orange is under 4.5:1 | OVERRULE (premise refuted: stamps and buttons already use black on orange; card stamps are white on #b23c00, about 6:1) |
| Mace: stamps about 11px | ADAPT: 12px |
| Mace: type conveyed by colour alone | ADAPT (partly): accessible names, readout and filter chips carry type in words; legend added; no non-colour edge pattern, so the wall edge itself still relies on colour |
| Mace: accessible names unverified | ADAPT: frame names include title, type and grade; stamps carry visually hidden "Grade"; forced-colours screenshot taken, selected-chip state not separately captured |

## Anchor Ledger
Perception (Johnson), evidence graphics (Cairo, Tufte not seated), usability (Krug), provocation (Debord), inclusion (Mace); contact sheet and light table as the form.

## Compliance Check
Mode, run type and cost stated. Mobile Floor measured at 375, 390 and 1280: no sideways scroll, no first-screen target under 44px, no text under 12px, loupe buttons 44px, Esc and arrow keys work, 0 console errors. Not done: second WHOLE round after the fixes (S3 not met), post-fix re-run of the seats, check_floor.py on the site, a physical phone. Stop conditions not met.
