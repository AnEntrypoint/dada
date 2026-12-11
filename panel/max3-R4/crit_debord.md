# Critic Provocateur (Debord) — R4 WHOLE, max3

Basis: evidence-r4.md, all r4-{home,what,range,install}-{1280,375}.png and r4-print-*-p1-1.png viewed, plus my own probes (tools/measure.py delay 2500, fold 800/812; pixel scans of the r4 rasters; CSS/HTML source). M49 claims re-measured, not taken.

## M49 claims — verified

- What graph fragment ink-on-paper: PASS. Computed color rgb(25,25,21) on rgb(242,239,230) = #191915 on #f2efe6, 15.33:1; rect 512.3–600.6 @1280 exactly as claimed. Readable in r4-what-1280/375. How-to-read rgb(207,200,180) transparent on the dark band; my own contrast preset run: what n=0 at 1280 and 375.
- Install print command: PASS. Print CSS present (.install-steps pre transparent/#111/transform none) and r4-print-install p1 shows "npx skills add AnEntrypoint/dada -s dada" dark on white, legible.
- Print range identity first: PASS. order:-1 in print CSS; r4-print-range p1 opens the specimens with the three DADA chips.
- Home title/og: PASS. <title> and og:title both "DADA: Critics who push back." in web/index.html source and live title probe.
- Range red chip <=650px: PASS. @375 computed bg rgb(184,50,32) #b83220, paper on it 5.20:1 (was paper on #e94127 = 3.48:1; @1280 still rgb(233,65,39)).
- Caption settled: PASS against the r4 raster. Probe 2: figcaption span bottom 617.6 @1280, 596.0 @375; pixel scan of r4-home-1280 finds caption ink rows 600–611. See F3 for the stability caveat.
- Seat-argue prov links: PARTIAL (F2). Debord/Shklovsky hrefs do point to panel/max3-R1/crit_prov_*.md and those files exist.

## Findings

### F1 — Andon — web/style.css:207,330-331,353 + all four navs — nav labels do NOT have their spaces as rendered
Location: what/index.html and install/index.html current-page <span aria-current> at desktop width; Range link on home/range/install.
Evidence: HTML is correct ("What <span class=\"nav-long\">you get</span>", "Range<span class=\"nav-long\">, where it applies</span>"), but .masthead nav>span is inline-flex with gap:normal while .masthead nav a gets gap:.25em (measured 3.25px). Live probe what@1280: current span gap "normal", "you get" starts 812.8 vs element 779.0 — no inter-word gap; home link equivalent is 814.7 vs 779.4 with 3.25px gap. Screenshots agree: r4-what-1280 reads "Whatyou get", r4-install-1280 reads "Installthe skill". Symmetrically the flex gap inserts 3.25px between "Range" and the comma span (long starts 928.9, "Range" ends ~925.7): every desktop screenshot reads "Range , where it applies".
Demanded change: remove the flex/gap mechanism from nav items (plain inline text with the HTML spaces), or add the gap to the span rule and cancel it before the comma span. Re-prove all four pages at 1280: current-page labels spaced, no space before the comma. Claim (6) is false as rendered; this is on every desktop page, first line of reading.

### F2 — note — web/what/index.html seat links — evidence links still cite two different runs
Evidence: Debord/Shklovsky -> panel/max3-R1/, but Arnheim -> panel/R1/crit_formal_arnheim.md, Krug -> panel/R1/crit_use_krug.md, Cairo -> panel/R1/crit_evid_cairo.md (anchor-text extraction, this session). All three named critics also exist in panel/max3-R1/. The page presents one evidence set ("R1 argues on") sourced from two rounds.
Demanded change: point all five seat links at panel/max3-R1/ (or argue in the page why the old round is cited). Claim (4) as stated ("seat-argue links now panel/max3-R1/") is half done.

### F3 — note — home hero caption — "settled" is run-dependent
Evidence: two identical probes (1280, fold 800, delay 2500) returned figcaption bottoms 592.9 and 617.6 — a 24.7px spread, presumably animation phase. 617.6 matches the filed r4 raster, so the claim describes the screenshot, not a stable settled state.
Demanded change: state the animation phase the number is taken at (or pause animations before measuring, as the cross preset does) wherever 617.6 is quoted as settled.

### F4 — note — whole composition, fresh — the spectacle still apologizes for itself; the slogan is spent three times
Evidence: home@375 first screen ends with the poster shrunk to a centered stamp and the disclaimer caption at 596.0, leaving 216px of empty paper to the 812 fold — the page's own clearance boast is the void. The MAKE/BREAK/REMAKE sculpture illustrates nothing on the page and must twice announce "Illustration, not a run record" (caption + link), i.e. decoration defended as evidence. The what/ H1 repeats home's "Critics who push back." verbatim before "Five things you get back.", and M49(7) now stamps the same slogan into tab title and og — one line doing hero, heading, and metadata duty.
Demanded change: either bind the poster to a checkable artifact of an actual run on this page, or cut the repetition (what/ H1 leads with the five outputs, home keeps the slogan once). Not a blocker alone; it is why the fixed parts still feel laminated together rather than argued.

### F5 — note — install@375 command box clearance is inside the scrollbar zone
Evidence: probe rect 730.1–806.9 @375 fold 812 (5.1px clear, as claimed), rotated -1.2deg with translateX(-18px), left edge at 2.9px. Pixel scan of r4-install-375: rows 797–811 are uniformly bright across the full width (capture scrollbar), and the pre bottom border is not visible in the raster.
Demanded change: buy real clearance (pre fully above ~780 @375) or re-shoot without scrollbar overlay so the claimed 5px is actually shown, not asserted over the scrollbar.

## Summary
Seven of eight M49 repairs verify by my own measurement. The eighth — nav spaces — fails in the render through the flex-gap mechanism, and the seat links are half-migrated. Fix F1 (and F2 while in the file) and this passes without re-arguing the rest; F3–F5 are recorded so the next round measures phases, voids, and borders honestly.

OBJECT