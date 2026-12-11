# Full run R2 (last round of the cap): final state after the R1 objections

State: working tree at /config/dada/web, uncommitted, on top of origin 2a2e6fe. Pages carry style.css?v=30.

## Changes since R1

- style.css line 396 (new, last rule): dark-scheme hover for the CTA: fill #f2efe6, text #101623. R1 found that the dark hover fill (#101623, from line 154) matched the dark page, which made the pill disappear on hover (contrast 1.00:1). Light-scheme hover stays fill #101623, text #f2efe6 (line 154).
- index.html: the verdict row has no separator (the R1 separator was removed at 13:49:35; the DOM now holds only the link inside .verdict-band).
- No geometry changed after R1. The R2 captures are newer than every edited file (style.css 14:00:01, index.html 13:49:16; captures 14:00:05 to 14:00:17).

## Corrections to the R1 evidence (the R1 seats judged some of these)

1. The R1 captures cta-R1-390.png, cta-R1-651.png, cta-R1-1280.png and cta-R1-forced-651.png were taken at 13:48, before the separator was removed at 13:49:35. They showed a stray dot that the page no longer renders. They are renamed cta-R1-stale-*.png and must not be cited. Current captures are cta-R2-*.png. The stray dot is absent from the DOM: .verdict-band holds one anchor and no separator.
2. The hover text colour #ff6a4d (line 186, .hero .text-action:hover) applies only in the dark scheme: line 186 sits inside the dark block at lines 177 to 189. In light mode hover text is #f2efe6 on #101623 (about 15.7:1). In dark mode the new line 396 overrides it.
3. R1 said the line 186 colour was deleted. The .hero .hero-cta colour rule that was on line 186 was deleted; the .hero .text-action:hover rule on line 186 remains and is dark-only.
4. At 650 px and below, only .verdict-band is hidden (display none, style.css line 395). The summary links (Five outputs, 52 seats, How they connect) stay visible.
5. Bottom border: the CTA's computed border-bottom is none (style width 0, from .hero .text-action at line 108, which overrides the border-bottom of .text-action at line 3). Checked by computed style at 1280 px.
6. Focus: the committed tools/tab_probe.py output carries no focus-visibility field, so the "fv:true" cited in the R0 Mace verdict cannot be reproduced from it. Focus was read directly: after focus({focusVisible: true}), the CTA and the verdict link each have a 3 px solid #b83220 outline with a 5 px offset, at 390, 651 and 1280 px (the outline rule is style.css line 2).
7. Dark mode: the measurement tool's dark launch (CHROME_ARGS=--force-dark-mode) changes the computed page (background rgb(16,22,35), --paper #101623, prefers-color-scheme dark matches), but its screenshots still render the light scheme. No dark screenshot is claimed. Dark mode is verified by computed values and by the rule order above only.

## Final-state figures (measured on the working tree, measure.py, reduced motion, fold 800)

| width | CTA box, font, fill | summary bottom | visible verdict links | caption to summary gap |
|---|---|---|---|---|
| 390 | 23,301 344x48, 15px 600, red-deep fill | 522 | 1 (caption, cap-mobile) | n/a (phone order unchanged) |
| 651 | 29,351 214x68 (two lines), 15px 600 | 765 | 1 (summary) | 26 |
| 800 | 36,365 256x48, one line | 735 | 1 (summary) | 26 |
| 900 | 41,387 255x48 | 732 | 1 (summary) | 26 |
| 1000 | 45,411 256x48 | 737 | 1 (summary) | 26 |
| 1001 | 45,401 256x48 | 598 | 1 (summary) | n/a |
| 1280 | 58,479 255x48 | 649 | 1 (summary) | n/a |

Every CTA and summary bottom sits inside the 800 px fold at every width. CTA text #f2efe6 on #b83220: 5.20:1, recomputed. The stylesheet's own floor (check_floor.py, 360, 390, 430 px) holds 12 of 12 at each width. validate_skills.py exits 0. cross_gate.py at 375, 390, 900 reports motion cross total 0.

Tab order (tools/tab_probe.py --sequence 60, one pass in DOM order): no stop moves up the page at 390, 651, 800, 900, 1000, 1001 or 1280 px.

## Known trade-off, not changed in R2

At 651 px the band's text column is about 214 px wide, so the CTA label takes two lines (214 x 68). A wider pill would overlap the picture column, which starts at 259 px.

## Questions for R2

- Q1: Is the call to action final? Consider the light and dark hover rules, the focus outline, the contrast, and the two-line pill at 651 px.
- Q2: Is the Tab order final at every width?
- Q3: Any other objection, including copy claims ("critics who each cite their own sources", SKILL.md line 211; "or says plainly they do not", the final-reply and incomplete-run rules in SKILL.md).

## Screenshots

cta-R2-390.png, cta-R2-651.png, cta-R2-800.png, cta-R2-1280.png, cta-R2-forced-651.png.


## Addendum after R2 (measured, applied, not re-judged: the cap is reached)

- Tab order wording: "no stop moves up the page" is withdrawn. The stop sequence is column-major: at 651, 800 and 900 px, "checks" (left column, y 688, 678, 654) is followed by "Five outputs" (right column, y 676, 666, 643). The two columns share a row, so the 12 px offset is a row offset, not an inversion. Column-major reading order holds at every width (390, 651, 800, 900, 1000, 1001, 1280).
- Copy pointers: "critics who each cite their own sources" and "or says plainly they do not" are the page's copy at index.html line 42 (the description). The skill rules that back them are SKILL.md line 211 (one literature anchor per critic) and SKILL.md lines 22, 215 and 320 (incomplete and failed runs are stated as such).
- Stale captures: cta-R1-stale-390.png and cta-R1-stale-1280.png are byte-identical to the current captures (md5). Only cta-R1-stale-651.png (and its forced-colours twin) showed the separator.
- Focus, real key presses: tools/tab_probe.py --sequence 14 --shot-stops DIR (new) saves a viewport PNG after each real Tab press. Stop 5 is the CTA and stop 10 is the verdict link. Captures in runs/dada-gh-pages-max/focus-R2-stop05-651.png, focus-R2-stop05-1280.png, focus-R2-stop10-651.png and focus-R2-stop10-390.png show the 3 px red outline (style.css line 2) on each.
- Target size (WCAG 2.5.8, measured link boxes): band links 44 px tall (651, 800, 1000); 1280 summary links 24 px tall (the 24 px minimum); 390 links 44 px tall; the CTA 48 px tall at 390 and 1280 and 68 px at 651 (two lines). The inline "checks" link (20 px tall, in a sentence) is exempt under the inline rule.
- Dark scheme: verified by computed values (line 396 is the last matching rule); no dark image is cited.
