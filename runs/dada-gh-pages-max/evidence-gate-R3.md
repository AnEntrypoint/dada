# Evidence: the rebased round-three state, cross gate and forced-colours Tab check

Tree: origin/main bfc24e8 with the four round-three commits on top (95e27ed, 297c95c, e871503, d943813) and the probe commit that follows. Measured on the working tree before the push, which is the committed tree, because the gate refuses uncommitted changes under web/ and tools/.

## Cross gate (motion-cross criterion, retargeted)

Preset cross on the poster hero, widths 390 and 1280, light scheme:

| width | static | steps | total |
|---|---|---|---|
| 390 | true | 1 | 0 |
| 1280 | true | 1 | 0 |

Fixture that must fail (scratch copy, not committed): the poster figure carries a figcaption span over the whole image in #7d766a, the SVG stroke colour. Result at 390: total 1, the caption word crossed 5,248 px of ink, visWorst 1.0 at u 0.

## Hero on the rebased tree

Summary row, class hero-summary (light scheme):

| width | box x,y,w,h | separator dots | row pitch | verdict link |
|---|---|---|---|---|
| 390 | 23,425,343,97 | display none | 52 px (426 to 478) | in figcaption, hidden at this width |
| 1280 | 58,545,431,65 | display none | 32 px (554 to 586) | row 2, 58,586 |

Screenshots (untracked, not committed): runs/dada-gh-pages-max/r4-after-390.png and r4-after-1280.png.

## Contrast preset

Light: n 0 at 390 and 1280 (clean).

Dark (DARK scheme, index.html): n 21 at 390, 12 at 651, 21 at 1280 failing elements. The failing rows are the poster legend text (#f2efe6 on #f7f4ee, 1.05:1) and are on origin/main bfc24e8 as well; they are not introduced by the round-three commits. Open; not in the gate.

## Forced-colours Tab check (tab_probe --forced-colors)

Eight real Tab presses from the top of each page at 390 and 1280:

- fc (matchMedia forced-colors active): true at all 16 stops.
- Outline (computed author value): solid 3px at all 16 stops. This is the authored value; the painted outline under forced colours is the screenshot.
- Screenshots: runs/dada-gh-pages-max/r4-tab-forced-390/stop-00-390.png (skip link ringed) and stop-07-390.png ("Five outputs" ringed, hero content present); r4-tab-forced-1280/ holds the same sequence at 1280.
- Stop 00 showed the hero's text absent. The hero's four elements (hero-description, hero-cta, hero-detail, hero-summary) run on a 500 ms entrance animation that finishes at 2,500 ms, so a capture at the first press sees them mid-fade. Stop 07 shows them complete. The probe does not wait for entrance animations; the screenshots must be read at a stop taken after them.

Fixture that must fail: a:focus-visible and button:focus-visible outline none. Outline reads none 3px at every stop with the same forced flag.

## Static forced-colours captures

Earlier captures (round three): runs/dada-gh-pages-max/r3b-forced-390.png and r3b-forced-1280.png.
