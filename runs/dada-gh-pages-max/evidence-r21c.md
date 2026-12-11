# Polish run R21c evidence (WHOLE round 3 of 3, the cap)

Run: Polish, Adaptive, lean. Cap: 3 WHOLE rounds, so this is the last allowed WHOLE round of the run (R21 round 1, R21b round 2, R21c round 3). Seats: Cairo (Evidence), Krug (Usability), Debord (Provocateur), Mace (Inclusion), one agent each. Verdicts: panel/polish-R21/ (round 1), panel/polish-R21b/ (round 2), this round goes to panel/polish-R21c/.
State: /config/dada/web on origin/main 2f38c66 plus the uncommitted changes below. Nothing is pushed until this round files.

## Changes since round 2 (each answers a round-2 finding)
1. tools/measure.py --shot now drives Chromium over the DevTools protocol: it loads the site file directly at the fold size, waits for document complete, every image's decode(), and two animation frames, then captures. The earlier path wrapped the page in the probe iframe and ran --dump-dom in the same pass, and the capture fired before the artwork painted. Measured before the change: 1280 capture blank in 2 of 3 runs (and 3 of 8 with the compositor flag). Measured after: 10 of 10 captures at 1280 paint the artwork (dark fraction 0.379, red saturation 205). Witness: runs/dada-gh-pages-max/r21-800.png, r21-900.png and r21-1280.png show the artwork; r21-375.png and r21-what-375.png show it too.
2. web/style.css: .hero .text-action gets width: fit-content only between 651 and 1000 px. Measured hero CTA box: 375 px 330 (unchanged); 800 px 728 before, 177 after; 1280 px 177 (unchanged). Folds unchanged (below).
3. Round-2 fixes already applied in round 2's state: the stop-conditions sentence reads "keeps going until its five stop conditions hold and the walk certificate closes, or reports the run incomplete"; row 04 reads "Every anchor the work cites, and the book it comes from."; the range sentence reads "serves its 1536px source at 1280 and 1440, drawn at 1107 CSS px and 1245 CSS px"; "52 seats" replaces "52 critics" (visible and aria); "says&nbsp;so." keeps the orphan together.
4. Tablet band (651 to 1000): order declarations removed, so the picture follows the text in DOM order (round 1 change, still in place).
5. Eyebrow triad removed (pushed as 2f38c66).

## Resolutions, round 2 (R21b)
| Seat: finding | Resolution |
|---|---|
| Cairo R21b F1: the capture races the paint; 800 and 1280 witnesses blank | ADAPT (change 1): capture waits for decode; 10 of 10 paint; the five shots re-rendered and re-checked. |
| Debord R21b F1: same, and "and the picture" claim in change 1 | ADAPT (change 1). The 800 and 1280 files now show the picture, so the claim stands as written. |
| Krug R21b F1: same | ADAPT (change 1). |
| Mace R21b F3: 900 and 1280 blank | ADAPT (change 1). |
| Mace R21b F4: CTA ring 728 px at 800 | ADAPT (change 2): 728 to 177 px; 375 and 1280 unchanged. |
| Mace R21b F2 (round 1, premise): hero focus ring not in forced colours | OVERRULE (premise refuted): style.css:321 gives every a:focus-visible a Highlight ring in forced colours; Mace confirmed it in emulation. |
| Mace R21b F1: Tab order matches position order | Resolved in round 2 (Mace ran real CDP Tab presses: order CTA, checks, Five outputs, 52 seats, How they connect, caption link at 375 and 800; 3px focus ring visible). |
| Debord R21b F2 and F4; Krug R21b F2 and F3 (round 1): hero detail sentence and the what/ H1 | DEFER (owner item O6), restated as in round 2. Deleting the detail sentence moves the 375 void from +34 to +96 and removes the only inbound link to what/#finish. The H1 repeats the home H1 and is a copy decision. |
| Debord R21b F2: "critics break it" | DEFER (owner item O6). The verb is the brand's BREAK; the picture carries the word. |

## Measured figures at the final state (reduced motion, true widths)
| Width x fold | Image width | Caption bottom | Void | Document scroll = client |
|---|---|---|---|---|
| 375 x 812 | 231 | 778 | +34 | 375 = 375 |
| 390 x 844 | 240 | 761 | +83 | 390 = 390 |
| 1280 x 800 | 680 | 735 | +65 | 1280 = 1280 |
| 1440 x 900 | 765 | 792 | +108 | 1440 = 1440 |
Tablet band (fold 800): tops in DOM order, CTA 420/430/444 at 700/800/900; detail 484/494/508; summary 560/569/584; picture 609/618/633; picture bottom 1066/1136/1211.
Gates on this state: validate_skills.py exit 0; cross_gate total 0 at 375, 390, 900, 1001; check_floor PASS; overflow 0 at 360, 375, 390, 430, 700, 800, 900, 1001, 1280, 1440; contrast fails [] at 375 and 1280; check_links OK (4 pages).

## Printed figures re-measured on this state
- what/ "34px inside the fold at 375x812; caption bottom 778, 812-778": measured 778 at 375, void 34. Matches.
- what/ "serves its 1536px source at 1280 and 1440, drawn at 1107 CSS px and 1245 CSS px": drawn width 1107 at 1280 and 1245 at 1440; currentSrc the 1536 WebP at both. naturalWidth reads 1100 because the browser divides the 1536 candidate by its srcset density (1536 over the sizes width 1100 = 1.396x).
- "52 seats": 52 crit_*.md seat files in skills/dada/seats.
- "4 of 20 rows shown": skills/dada/SKILL.md Compliance Check has 20 checklist rows.

## Tape over the K of BREAK (still open; owner action)
Not repainted. Two earlier commits (0503de9 v1; 7f0cea8 and 6acccc5~1 v2) carry the same tape. An OpenCV inpaint on a scratch copy replaced the K's arm with a smear and was refused. The 1280 capture shows the tape over the K. A tape-free master must come from the generation source.

## Owner item O6 (not decided by this run)
The hero detail sentence (delete: void +96 at 375; keep: the only inbound link to what/#finish), the verb "break", and the what/ H1 repeating the home H1.

## For the seats
- Judge the final state above. Read your round-1 and round-2 verdicts (panel/polish-R21/ and panel/polish-R21b/) and the resolutions here.
- A resolved finding is checked in the final state, not repeated. A DEFER item is restated as DEFER with its reason, unless the state makes it worse.
- Screenshots: runs/dada-gh-pages-max/r21-375.png, r21-800.png, r21-900.png, r21-1280.png, r21-what-375.png.
