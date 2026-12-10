# Evidence R2 — DADA GitHub Pages after M7 (WHOLE round)

Screenshots: fold-1280-r2state.png (1280x800), fold-375-r2state.png (375x812) — settled state after
the descent (capture delay 2500ms > fall duration), opened by the conductor.
Measurement conditions (Cairo R1 F5): tools/measure.py on a staged copy in a temp dir; local headless
Chromium found by _find_chrome (/usr/bin/google-chrome here); no network throttling, no CPU throttle;
one run per width; --fold sets the iframe height so H is the viewport; image candidate chosen by the
browser from srcset/sizes; perf numbers are this machine's loopback file timings, single-shot.

## First screen after M7
- 1280x800: img bottom 657, right 1175; caption bottom 690, right 1208; hero bottom 753 (summary baseline).
- 375x812: img bottom 707, right 281; caption bottom 756 — 56px above the fold (was 808, 4px margin).
- Summary is now plain text in the hero-type column: "Five outputs · 52 critic seats · Anchor graph".

## Presets after M7
- overflow: ovf 0, past [] at 1440 and 390. contrast n=0. targets under24 [].
- cross (motion): total 0 violations at 375, 390 and 1440 after delaying description/summary/CTA
  appearance until 42.5% of the fall at <=1000px (the rising sculpture crossed them at 1.01:1 before).
- Mobile Floor: PASS 12/12 at 360/390/430 (check_floor.py --web web).
- perf (conditions above): 5 requests; ~168 KB at 1440, ~69 KB at 390; LCP unmeasured by browser.

## Printed-figure recount at this state (author, for Step 2g)
- Seat files crit_*.md: 52; distinct `authority:` fields: 50 (Shklovsky and Pater seated twice).
- Graph :::canon nodes: 12 (anchor-graph.md:108-119); the one by Black designers is blackAnth (:115).
- Graph-art: 10 name blocks, 7 distinct sources; all 10 names now link to their graph lines.
- Seat-art: 16 node-id links, every target line names its authority (re-audited).
- Legend now prints: 7 distinct in 10 blocks; 2 outside western canon (Tanizaki, Escobar);
  12 canon tagged, 1 by Black designers (named); 52 seats / 50 authorities; 2 erasure seats named;
  "PANEL SIZE SET BY pick_panel.py" (no numeric bound printed).
- Contrast pairs measured from tokens: paper on navy band 15.41:1; ink on paper 15.33:1;
  signal red on paper 3.48:1 (large display text); red-deep on paper 5.20:1; salmon on navy 8.53:1.
- Addendum after first R2-state run: cross also total 0 at 650, 768 and 900 after extending the
  42.5% delayed appearance to the CTA at <=1000px (was 5 violations at 768, 4 at 900, worst 3.44:1).
