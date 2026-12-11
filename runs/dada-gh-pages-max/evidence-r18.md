# Evidence max-R18 (R0 premortem on the live page, after the dead-link repoint)

Commit measured: bdb54cb (web/ bytes identical to the live site at this commit; live copy fetched with curl into scratch, 22 of 22 files).
Screenshots (settled reduced-motion folds, measure.py --shot):
- /config/tmp/claude-1000/s/344905682019/scratchpad/out/fold-1280-live.png (1280 x 800)
- /config/tmp/claude-1000/s/344905682019/scratchpad/out/fold-375-live.png (375 x 812)

## First screen, settled reduced motion (measure.py --file runs/dada-gh-pages-max/fold.js)
| Measure | 1280 x 800 | 375 x 812 |
|---|---|---|
| Hero image bottom | 573 | 519 |
| Hero image width (client px) | 626 of 1265 (49.5%) | 177 of 360 (49%) |
| Caption bottom | 593 | 596 |
| Summary bottom | 593 | 1071 |
| Hero bottom | 713 | 1146 |
| scrollWidth = clientWidth | 1265 = 1265 | 360 = 360 |

First screen rule (image bottom above the fold, no sideways scroll): PASS at both sizes.

## Motion cross (tools/measure.py --preset cross, motion on, 41 steps, stride 2)
- 375: total 1. Violation: cta, u=0.425, ratio 1.57, visBad 416 px. The CTA becomes visible (beat40 at 42.5%) while the sink animation of .hero-art img still crosses it.
- 390: total 2. cta at u=0.425 (ratio 1.46) and u=0.45 (ratio 1.46).
- 1001, 1100, 1280, 1440: total 0.
- Floor 4.5. Words scored: description, detail, chip, cta, headline, caption.

## Mobile Floor and other presets
- check_floor.py --web: 12/12 hold at 360, 390, 430. PASS.
- overflow: 0 at 1440 and 390.
- contrast: n=0 at 1440 and 390.

## Provenance (every web/ commit, settled fold, same tool)
| Commit | Hero image 1280 (w, bottom) | Caption 1280 | Hero 1280 | Image 375 (w, bottom) | Hero 375 |
|---|---|---|---|---|---|
| 5dde201 | 672, 664 | 683 | 803 | 241, 699 | 830 |
| 6acccc5 / c14177d | 672, 710 | 729 | 849 | 241, 723 | 854 |
| adb1b42 | 672, 740 | 760 | 880 | 241, 725 | 856 |
| ff7bb45 | 626, 573 | 593 | 713 | 177, 519 | 1122 |
| 58bbfb1 | 626, 573 | 593 | 713 | 177, 519 | 1146 |

The R13 to R16 evidence matched 6acccc5 at 375 exactly and at 1280 within 2px. Verdicts R12 to R17 were filed against that state. ff7bb45 shrank the image without a panel round.

## Link repoint (step 1 of this run)
- web/index.html: 2 links to DESIGN-LOG.md now point at panel/max-R16/crit_formal_arnheim.md.
- web/what/index.html: 5 panel links now point at panel/R1/* (Debord, Arnheim, Krug, Cairo) and panel/max2-R1/crit_prov_shklovsky.md; 1 DESIGN-LOG link points at panel/max-R16/crit_formal_arnheim.md.
- tools/check_links.py: PASS. validate_skills.py: exit 0.

## Impeccable hook findings (not triaged yet)
The Edit hook reported 7 low-contrast findings on web/index.html and 11 on web/what/index.html (text #000000 and #111111 on #0d1322). Not yet checked against the rendered page.

## Open for the panel
- F1 motion cross fails at phone widths (CTA crosses the sink).
- F2 hero image shrank between the judged state and the live state.
- F3 the first screen names one artwork and none of the site's four pages (summary rule).
- F4 the impeccable contrast findings: real or false positive.
