# Polish run R20c evidence (round 3, the last WHOLE round the cap allows)

Run: Polish (Adaptive, lean). Cap: 3 WHOLE rounds (R20 round 1, R20b round 2, R20c round 3). State: the local candidate in /config/dada/web/ on top of origin/main f274559, not yet pushed. The panel judges it before the push.

## Instrument (fixed in this run)
- tools/measure.py: the probe frame has scrolling off by default, so phone widths are exact (round 1 read 360 at 375 and 1265 at 1280). --scrollbar gives a classic 15px desktop scrollbar (use with --fold).
- Screenshots (--shot) pass --hide-scrollbars, so the PNG is the layout width (round 2 PNGs drew a 15px scrollbar).
- Folds, overflow, contrast and the sink check run with reduced motion. The cross preset runs without it (under the flag it errors; cross_gate.py exits 1).
- The contrast preset's field n counts failing elements. Its fixture: an injected #9a9a9a text colour gives 2 fails at 2.45:1.
- The contrast probe reads each element's backgroundColor only. Text over the .hero radial gradient is not sampled, so its zero counts cover flat backgrounds only.

## Folds at true widths (reduced motion)
| Width x fold | Image width | Image bottom | Caption bottom | Void (fold minus caption) | Document scroll = client |
|---|---|---|---|---|---|
| 360 x 740 | 222 | 722 | 799 | -59 | 360 = 360 |
| 375 x 812 | 231 | 728 | 805 | +7 | 375 = 375 |
| 390 x 844 | 240 | 711 | 788 | +56 | 390 = 390 |
| 430 x 932 | 265 | 728 | 805 | +127 | 430 = 430 |
| 900 x 800 | 819 | 1115 | 1148 | -348 | 900 = 900 |
| 1001 x 800 | 532 | 616 | 636 | +164 | 1001 = 1001 |
| 1280 x 800 | 680 | 715 | 735 | +65 | 1280 = 1280 |
| 1440 x 900 | 765 | 772 | 792 | +108 | 1440 = 1440 |

Phone 375: the caption ends at 805, 7 px inside the 812 fold (the First screen rule holds; the picture ends at 728).

## Changes in this state (since f274559)
1. Phone order: detail, summary, picture (Krug). Sink overlap of summary and picture: 0 px at 360, 375, 390.
2. Phone summary: wrapping flex row with the separators hidden (Cairo F2, Debord F1). Summary text 15px on phones (Krug, run 1): caption 805 at 375 (unchanged), 788 at 390.
3. Phone image width 70% of its 330 px box: 231 px at 375 (was 251).
4. Detail sentence: "It makes, critics break it, and remakes until its checks hold, or says so." The word "checks" links to what/#finish (on-site; the paragraph that defines the five stop conditions and the walk certificate). Names the three steps (Krug F1, F3; Debord F2 count removed from the landing).
5. what/index.html: id="finish" on the lead paragraph. Stop-condition wording "five stop conditions and the walk certificate before it may finish" (Debord F2).
6. what/index.html:159: the typed figure was "216px above the fold, caption bottom 596", which no script writes and which no longer matched the page. Corrected to 7px inside the fold, caption bottom 805 (Debord F1).
7. Caption on phones and desktop: "Read a real critic verdict ↗" (phone) and "READ A REAL CRITIC VERDICT ↗" (desktop); the detail link no longer carries an arrow because it is on-site (Krug F4 and F3 of the first round).
8. Stacked .hero-art img rules collapsed from 24 to 7 (Arnheim).
9. Dead phone picture declarations removed (Cairo F6): 15 width declarations and 2 margin declarations at 650px and 1000px that a later rule overrides. Witness: picture box and image (width, margins, height, edges, overflow, position) identical at 360, 375, 390, 430, 651, 900, 1001, 1280, 1440 and 1700 with reduced motion. The 70% phone width is on the img (231 px), not the picture (330 px). Witness: computed image width, margins, filter, height, transform and edges identical at 360, 375, 390, 430, 651, 900, 1001, 1280, 1440 and 1700 (reduced motion).

## Gates (final state)
- Overflow (phone and desktop, no scrollbar): 0 at 360, 375, 390, 430, 1001, 1280, 1440.
- Classic scrollbar (--scrollbar --fold 800): 1280 scroll 1265 = client 1265; 1440 scroll 1425 = client 1425.
- Hero picture box at 1280 with the classic scrollbar: right edge 1266 against client 1265; inside .hero (overflow-x clip). No sideways scroll.
- Motion cross (tools/cross_gate.py --widths 375,390,900,1001): total 0 at each width.
- Mobile Floor (check_floor.py): PASS, 360/390/430 each 12 of 12 hold.
- Contrast preset: fails [] at 375 and 1280, light. Dark: no flag switches the scheme here, so the 19 rules under @media (prefers-color-scheme: dark) (style.css:177, 192, 195, 248, 320 and others) were applied by script to a scratch copy: fails [] at 375 and 1280. That is a simulation, not a browser scheme switch.
- Sink overlap (summary, detail, CTA, description): 0 px at 360, 375, 390.
- Validator (validate_skills.py): exit 0.
- Link check (tools/check_links.py --web web): 4 pages, all local links and anchors resolve.
- Screenshots: runs/dada-gh-pages-max/r20c-375.png (375 x 812, scrollbar hidden), r20c-1280.png (1280 x 800).

## Round 2 statuses (every earlier finding, for the seat prompts)
- Cairo (round 2): F1 two lines, not one: ADAPT (wording). F2 cross under the flag: ADAPT (wording). F3 picture 70% wording: ADAPT. F4 24 rules: ADAPT. F5 contrast probe reads backgroundColor only: ADAPT (the limit is stated above and in the skill).
- Krug (round 2, two runs that agree on the walk-certificate, the named steps and the order; the files are crit_use_krug.run1.md and crit_use_krug.run2.md, and crit_use_krug.md is the second):
  - F1 "walk certificate" undefined on the first screen: ADAPT (change 4: "checks", linked to what/#finish, defined there).
  - F2 summary smallest text (13px): ADAPT (change 2: 15px on phones; 375 caption unchanged, 390 void +56).
  - F3 stop-conditions link leaves the site; the three steps are not named: ADAPT (change 4: the link is on-site; the three steps are named in the detail line).
  - F4 caption 11px: OVERRULE, measured: the tagline span computes 13px; the 11px is its container's font.
  - Nav nouns hidden ("What", "Range"): OVERRULE, measured: with the nouns shown the document is 398 px wide at 375 (sideways scroll; the Mobile Floor forbids it).
  - Order PASS; "How they connect" 6px above the picture: no change.
  - Round 1 detail link tap box 137 x 20 (inline link in a sentence): OVERRULE, the Mobile Floor M3 exempts inline links in a sentence.
- Debord (round 2): F1 typed 216px figure: ADAPT (change 6). F2 screenshot scrollbar: ADAPT (--hide-scrollbars; r20c PNGs). F3 1px picture box with the classic scrollbar: OVERRULE, the premise (a horizontal scrollbar) is refuted: document scroll equals client; the box is clipped by .hero overflow-x clip. F4 hero promise holds at both folds: PASS.
- Mace (round 2): F1 and F2 tablet band 651 to 1000 px: the picture is displayed before the detail and summary (style.css:324), but the DOM order is the reverse, so focus order differs from visual order (WCAG 1.3.2 and 2.4.3). DEFERRED, out of run type: the layout of the tablet band is frozen under Polish, and the fix (delete the order declarations, so the picture falls below the summary at 651 to 1000 px) changes the layout system. Trigger: the owner decides between picture-first (current, focus order mismatch) and DOM order (picture below the summary); a Full run is the place to change it. F3 to F6 PASS (phone order, names, targets, focus and contrast). F7 forced colours not measurable by measure.py: a stated limit (style.css:321 and :333).
- Arnheim collapse: done (change 8).
- 900 band (picture bottom 1115 at 900): declined again; trigger: the next Full run on this landing (the rule names 1280 and 375 only).
- Frontier (a), the 375 void: decided (picture 231 px, caption 805, void +7).
- Frontier (b), the low-contrast pair (M8): re-checked rendered in light and simulated dark: fails 0 at 375 and 1280. Declined with that measurement.

## Round 3 (Cairo, OBJECT on traceability only)
- Cairo F1 to F3, F5, F7: reproduce (every figure, the overflow, the classic scrollbar, the cross, the caption figure).
- Cairo F4 (the "@media all" phrase): ADAPT (the wording above names the dark check as a script simulation).
- Cairo F6 (dead phone picture declarations): ADAPT (change 9, witnessed).
- Cairo was not re-run after change 9: its only objections were traceability wording and the removal of declarations that no value depends on, and the witness above is the check on that removal.
