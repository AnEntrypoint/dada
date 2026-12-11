# Polish run R21b evidence (WHOLE round 2 of 3)

Run: Polish, Adaptive, lean. Cap: 3 WHOLE rounds (R21 round 1, R21b round 2, R21c round 3). Seats: Cairo (Evidence), Krug (Usability), Debord (Provocateur), Mace (Inclusion), one agent each. Round-1 verdicts are in panel/polish-R21/. This round's verdicts go to panel/polish-R21b/.
State: /config/dada/web on origin/main 2f38c66 plus the uncommitted changes listed below. The panel judges this state before any push (Bounded runs rule).

## Changes since round 1 (each one answers a round-1 finding)
1. tools/measure.py: the --shot branch now passes CHROME_ARGS, as the measuring branch always did. Before the fix the screenshots ran with animations live, so a row caught in its beat40 animation showed opacity 0 at 800 px. Witness: r21-800.png now shows the summary row (Five outputs, 52 seats, How they connect) and the picture. Reduced-motion measurement at 800: summary top 569, opacity 1; without the flag: opacity 0 (the animation mid-run).
2. what/index.html: the stop-conditions sentence no longer repeats "five stop conditions": it reads "keeps going until its five stop conditions hold and the walk certificate closes, or reports the run incomplete."
3. what/index.html row 04 text: "Every anchor the work cites, and the book it comes from." The spec under it lists anchors and their books.
4. what/index.html: "serves its 1536px source at 1280 and 1440, drawn at 1107 CSS px and 1245 CSS px" (qualified to the widths measured).
5. index.html: "52 critics" becomes "52 seats" in the visible link and its aria-label. The count is the 52 seat files in skills/dada/seats (crit_*.md).
6. index.html: "or says&nbsp;so." keeps "says so." together. Measured: the hero detail is 2 lines at 375, 800 and 900 before and after; the line count and height do not change.
7. what/index.html printed 375 figure: "34px", "caption bottom 778, 812-778" (from round 1).
8. Tablet band (651 to 1000): order declarations removed (round 1, change 2). Positions at fold 800 now ascend in DOM order: 700: CTA 420, detail 484, summary 560, picture 609; 800: 430, 494, 569, 618; 900: 444, 508, 584, 633. Picture bottom 1066, 1136, 1211 at 700, 800, 900.
9. Eyebrow triad removed (pushed as 2f38c66).

## Measured figures at the revised state (reduced motion, true widths)
| Width x fold | Image width | Caption bottom | Void | Document scroll = client |
|---|---|---|---|---|
| 375 x 812 | 231 | 778 | +34 | 375 = 375 |
| 390 x 844 | 240 | 761 | +83 | 390 = 390 |
| 1280 x 800 | 680 | 735 | +65 | 1280 = 1280 |
| 1440 x 900 | 765 | 792 | +108 | 1440 = 1440 |
Gates: validate_skills.py exit 0; cross_gate total 0 at 375, 390, 900, 1001; check_floor PASS; overflow 0 at 360, 375, 390, 430, 700, 800, 900, 1001, 1280, 1440; contrast fails [] at 375 and 1280; check_links OK (4 pages).

## Decisions measured this round (not for the seats to re-argue)
- Picture size at 375. The 191 px option (58%) was measured at the revised state: caption bottom 752, which is inside the 812 fold, void +60. The 33 px void recorded earlier was measured before the eyebrow removal (caption 779). So the round-1 premise that 191 px pushes the caption below the fold is refuted. The 231 px picture keeps void +34 and the larger art, so it stays.
- Removing the .hero-detail sentence at 375 gives caption bottom 716, void +96 (picture still 231 px). Not done; see the Resolutions table.
- Tape over the K of BREAK: no repaint. Two earlier commits (0503de9 v1; 7f0cea8 and 6acccc5~1 v2) carry the same tape; no tape-free artwork is in the repository. An OpenCV inpaint on a scratch copy replaced the K's arm with a smear (refused). The tape stays until a tape-free master is supplied.
- Light-pixel fractions inside the letter band (rows 395 to 672): B 0.048, R 0.017, E 0.044, A 0.285, K 0.587. These include torn-paper gaps, so they are not tape-only figures.
- Reconciled reading: the range image's naturalWidth reads 1100 because the browser divides the 1536 candidate by its srcset density, 1536 over the sizes width of 1100 (1.396x). The served file is the 1536 WebP (currentSrc at 1280 and 1440).

## Resolutions, round 1 (R21)
| Seat: finding | Resolution |
|---|---|
| Cairo F1: fold table 900 row is pre-change | ADAPT: restated above. Caption bottom 1211 after the tablet change, void -411 (the 900 row is now the tablet table's value). |
| Cairo F2 + Krug F1 + Debord F4 + Mace (800 screenshot) | ADAPT (instrument): the --shot branch ignored CHROME_ARGS; fixed in tools/measure.py; re-shot; the summary row and picture show at 800 (change 1). |
| Cairo F3: "at 800 the picture is not in the fold" | ADAPT: the picture top is 618, inside the 800 fold; the wording is "partly in the fold". |
| Cairo F4: what/ "1536px source" holds only at some widths | ADAPT (change 4): qualified to 1280 and 1440. Below 1000 px the browser serves the 720 or 1080 file. |
| Cairo F5: the 191 px and 33 px figures are not in the evidence | ADAPT: reproduced now (see Decisions). The premise that 191 px pushes the caption below the fold is refuted (752, inside). |
| Krug F2: .hero-detail restates the description; "so." orphan at 375, 800, 900 | ORPHAN: ADAPT (change 6); line counts unchanged. RESTATEMENT: DEFER (owner item O6): deleting the sentence moves the 375 void from +34 to +96, and the sentence holds the only inbound link to what/#finish (the word "checks"). Resume trigger: the owner decides O6. |
| Krug F3: picture below the text at 651 to 1000 is acceptable | Agreed. No change. |
| Krug F4 + Mace F3: what/ repeats "five stop conditions" | ADAPT (change 2). The H1 "Critics who push back. / Five things you get back." is DEFER (owner item O6): it repeats the home H1 and is a copy decision. |
| Debord F1: "critics break it"; the what/ page says "argue" | DEFER (owner item O6): the verb is the brand's BREAK, the picture's word. Resume trigger: the owner decides O6. |
| Debord F2: "52 critics" counts seat definitions | ADAPT (change 5): "52 seats". The count is 52 files. |
| Debord F3: row 04 exhibits book titles, not numbers; "20 rows" in no file | Row 04: ADAPT (change 3). "20 rows": OVERRULE (premise refuted): skills/dada/SKILL.md Compliance Check has 20 checklist rows (counted), and the page says "4 of 20 rows shown". |
| Debord F5: the hero repeats its own paragraph | DEFER with Krug F2 (owner item O6). |
| Mace F1: order claim rests on measurement; no real Tab press | PARTLY ADAPT: the order claim is now stated as position order (tops ascend in DOM order, table above). DEFER the Tab-press and focus-ring check: measure.py has no key-event driver and playwright is not installed here. Resume trigger: a focus probe (CDP key events) added to tools/measure.py. |
| Mace F2: the hero focus ring is not in forced colours | DEFER, unverified: forced colours are not emulated by the instrument; style.css line 2 gives a:focus-visible an outline, and the forced-colours rule at line 333 covers only showcase and install. Resume trigger: a forced-colours probe. |
| Mace F4: picture below the 800 fold is an acceptable price | Agreed. No change. |

## Owner item O6 (copy and brand verbs, not decided by this run)
The hero detail sentence (delete: void +96 at 375; keep: the only inbound link to what/#finish), the verb "break" (the brand's BREAK), and the what/ H1 that repeats the home H1. Each needs the owner.

## For the seats
- Judge the revised state above. Round 1 verdicts are in panel/polish-R21/; read them and this table.
- A resolved finding is checked, not repeated. A DEFER item is restated as DEFER with its reason, not as OBJECT, unless the revised state makes it worse.
- Screenshots of the revised state: runs/dada-gh-pages-max/r21-375.png, r21-800.png, r21-900.png, r21-1280.png, r21-what-375.png.
