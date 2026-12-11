# Full run R1: evidence after moves M44 (CTA) and M45 (Tab order)

State: web/ at origin 2a2e6fe plus the uncommitted working tree below. Nothing is pushed. Pages carry style.css?v=30.

## Moves applied

- M44 CTA: one rule for the hero CTA (style.css line 153, with hover at 154): red-deep fill, text #f2efe6, radius 999, padding 14px 26px, 15px 600, min-height 48, gap .6em, align-items center, no underline. The superseded overrides were deleted (line 186 colour, 246-248 ink pill, 327-329 transparent text link, 355-356 red text, and the phone padding at 167 and 283). A band-only rule (line 44 block: .hero .hero-content .hero-cta, 0,3,0) that set an outlined 14 px button with a 182 px width cap was deleted with its dead caption-link rule. A forced-colours border was added (line 316, list includes .hero .hero-cta).
- M45 Tab order: the verdict link moved out of the figure caption into the summary as its own row (.verdict-band, flex-basis 100%), at 651 px and up. The caption keeps "ILLUSTRATION, NOT A RUN RECORD". At 650 px and below the summary copy is hidden (display none), so the phone keeps its caption link (cap-mobile) and its order.

## Correction to R0 (applies to Frontier 2)

R0 said the moved link added about 104 px on phones. That was a measurement error: the baseline took the first link's bottom, not the summary's bottom. The true phone cost is 4 px (the taller CTA pill). The R0 candidate as measured also showed a second verdict link on phones (two visible verdict links at 390 px). The applied version shows one.

## Measured, committed (2a2e6fe) against applied, 390 to 1280 px (measure.py, reduced motion, fold 800)

| width | CTA before (box, font) | CTA after (box, font, bg) | summary bottom before to after | visible verdict links before to after | hero bottom before to after |
|---|---|---|---|---|---|
| 390 | 23,301 343x44, 13px 600, text only | 23,301 344x48, 15px 600, red-deep fill | 518 to 522 | 1 to 1 (caption) | 836 to 840 |
| 651 | 29,351 182x58, 14px 600, outline | 29,351 214x68, 15px 600, fill (two lines) | 709 to 765 | 1 (caption) to 1 (summary) | 741 to 781 |
| 800 | 36,365 182x58, 14px 600, outline | 36,365 256x48, 15px 600, fill (one line) | 699 to 735 | 1 to 1 | 715 to 751 |
| 900 | 41,387 228x44, 14px 600, outline | 41,387 255x48, 15px 600, fill | 682 to 732 | 1 to 1 | 698 to 748 |
| 1000 | 45,421 228x44, 14px 600, outline | 45,411 256x48, 15px 600, fill | 714 to 737 | 1 to 1 | 730 to 753 |
| 1001 | 45,418 177x44, 13px 600, text only | 45,401 256x48, 15px 600, fill | 584 to 598 | 1 to 1 | 756 to 753 |
| 1280 | 58,495 176x44, 13px 600, text only | 58,479 255x48, 15px 600, fill | 636 to 649 | 1 to 1 | 855 to 852 |

Every CTA and summary bottom is inside the 800 px fold at every width. Each width shows exactly one visible verdict link (measured by counting visible anchors whose text matches "critic verdict").

## Tab order (tools/tab_probe.py --sequence 60, one pass in DOM order, after the change)

No stop moves up the page at 390, 651, 800, 900, 1000, 1001 or 1280 px. At 651 px: skip, DADA, What, Range, Install, CTA (29,352), checks (150,688), Five outputs (259,676), 52 seats (372,676), How they connect (455,676), Read a real critic verdict (274,722), footer DADA (29,834), Source (566,834). Before the change, 651 to 1000 px had one inversion (the caption link, y 589, came after the summary at y 668).

## Caption to summary gap (band)

26 px at 651, 800, 900 and 1000 px (caption bottom 640, 610, 607, 612; summary top 666, 636, 633, 638). Unchanged from the committed layout.

## Contrast and states (computed, not rendered)

- CTA text #f2efe6 on #b83220: 5.20:1 (AA for 15 px 600 text). The same colours hold in dark mode because the CTA uses literals, not the dark-mode --paper or --ink.
- Hover: .hero .hero-cta:hover sets fill #101623 and text #f2efe6 (about 15.7:1), but line 186 (.hero .text-action:hover, colour #ff6a4d) also matches and wins for text colour, so hover text is #ff6a4d on #101623 (about 6.4:1). This is from the stylesheet, not a rendered hover; the hover state is unrendered.
- Forced colours: the CTA gets a 1 px CanvasText border (runs/dada-gh-pages-max/cta-R1-forced-651.png). The white text boxes on the hero paragraphs in forced colours are present in the committed tree too (runs/dada-gh-pages-max/cta-before-forced-651.png), so they predate this run.

## Screenshots (the instrument opened each one)

runs/dada-gh-pages-max/cta-R1-1280.png, cta-R1-651.png, cta-R1-390.png, cta-R1-forced-651.png.

## Gates

check_floor.py --web web: PASS (360, 390, 430: 12 of 12 hold each). validate_skills.py: exit 0. cross_gate.py --widths 375,390,900: motion cross total 0.

## Known trade-off

At 651 px the text column is about 214 px wide, so the CTA label wraps to two lines (214 x 68). A wider pill would overlap the picture column (starts at 259 px), so the two lines are kept.

## Copy claims raised at R0 (outside the Frontier; judged by R1 seats against their sources)

- "critics who each cite their own sources": the evidence rule, SKILL.md line 211, requires each critic to name a literature anchor that grounds the judgment; every seat file names an "Anchor used".
- "or says plainly they do not": SKILL.md, Step 4 and the final-reply rule, require an incomplete or failed run to be stated as such.
- Goal premise (Krug F2): the page's first action is the hero CTA ("See what your agent gets"), which links to what/; the masthead install pill is the global action. This run treats the CTA as the primary action; that is a decision to judge, not a measurement.

## Questions for R1

1. Is M44 right as applied (one pill at every width, 5.20:1, hover and forced colours)?
2. Is M45 right as applied (one visible verdict link per width, reading order at every width, no phone change)?
3. Any objection the measurements above do not cover.
