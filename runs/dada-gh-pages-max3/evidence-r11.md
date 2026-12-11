# Evidence R11 (web/ after the R10-HEAD fixes; uncommitted on top of HEAD 8c1486c) — dada-gh-pages-max3

## Changes since R10-HEAD (each one answers a finding; see DESIGN-LOG.md "Move" records added for R11)
1. range/index.html poster caption: "a crop of the home hero plate at poster size" (was "the home hero plate"). Answers Cairo F1 and F6.
2. index.html lede now opens "DADA is a graphic design skill for AI agents." before "For designers who run agents from a terminal, it makes the work ...". The rest of the sentence is unchanged. Answers Krug F1, Trout F1, Debord F1 in part.
3. what/index.html H1 first line is "The record of a run." (was "Critics who push back."), second line unchanged "Five things you get back.". Answers Shklovsky F3.
4. style.css: at max-width 650 the nav qualifiers (.nav-long) are visually hidden (clip-path, 1 px box), not display:none. Answers Holmes F4.
5. style.css: at max-width 650 the hero description, summary and detail use a step-end beat that resolves at the end of the sink (keyframes beat-end). The phone detail word is therefore not visible while the sculpture still crosses it. Answers Cairo F5, Debord F5, Arnheim F8, Mace F5 (for visible instants).
6. style.css: at max-width 650 the hero image is left-aligned to the text axis (margin-left 0, margin-right auto). Answers Arnheim F6 and F7 in part (F7, figure below the summary, is not changed).

## Screenshots (opened at capture; repo-relative)
- runs/dada-gh-pages-max3/r11-home-1280.png, r11-home-375.png
- runs/dada-gh-pages-max3/r11-what-1280.png, r11-what-375.png
- runs/dada-gh-pages-max3/r11-range-1280.png, r11-range-375.png
- runs/dada-gh-pages-max3/r11-install-1280.png, r11-install-375.png
- runs/dada-gh-pages-max3/r11-forced-home-1280.png (forced-colors emulation, home, 1280)

## Settled geometry (animations finished before reading)
- 1280 x 800: hero image 262-715 (fold 800), left 506; caption bottom 735; H1 right 489.
- 375 x 812: hero image 548-702, left 23 (text axis 23); caption bottom 778 (fold 812).
- Scroll width equals viewport at 1280 and 375.

## Presets (tools/measure.py --preset all)
- 1280 and 375: overflow ovf 0; targets under24 [] and tinyText []; contrast fails [] n 0; structure dupIds [], imgsNoAlt 0, one H1, lang en.
- Cross 1280: total 0 (description and detail first visible at 0.175; chip 0.5 with crossed 140 px at worst 11.95:1 at U 0.025 and no visible violation).
- Cross 375: total 0. Description and detail first visible at 1.0 (after the sink). The detail box still lies over 4116 px of artwork at the start (worst 1.28:1 at U 0), but its opacity is 0 at every instant before the sink ends, so visBad is 0 and no visible instant is on ink. This is a box measure at zero opacity; it is reported, not hidden.
- Mobile preset: 1280 and 375 under44 0, under24 0, tiny 0, body 0, inputZoom 0, hoverUngated 0, h1InFold true; bars 12% and 8%.
- check_floor --web web: 360, 390, 430 each 12/12 hold; PASS.

## Focus and forced colours (Mace F1, F2)
- tools/tab_probe.py --width 1280 --sequence 40 web/index.html: 13 focus stops in DOM order, all inside the fold (the skip link is at y -80 until focused). Returned values are the stop list; a per-stop ring screenshot was NOT captured in this round (disclosed).
- Forced colours: --forced-colors shot of home at 1280 is runs/dada-gh-pages-max3/r11-forced-home-1280.png; the other pages are not captured in forced colours (disclosed).

## Not changed this round (with the reason; the seats judge these)
- Trout F2, F4, F5, F7 and Krug F3, F6, Holmes F2: see the DESIGN-LOG R11 records for the OVERRULE and DEFER reasons and their measurements.
- Shklovsky F1 (red italic second line on every page): not changed; deferred with a trigger.
- Arnheim F2, F3 (spike apex, tonal edge at x 400): not changed; deferred with a trigger (needs a repainted asset).
- LCP not measured (headless).
