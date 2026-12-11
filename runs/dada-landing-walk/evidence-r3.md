# Evidence, Landing run, round R3 (frame swap: the poster of tiles)

Frame swap, logged. R1 and R2 each returned four OBJECT verdicts from the same four seats (Formalist Arnheim, Evidence Cairo, Usability Krug, Provocateur Debord). Their shared findings were: the figure did not summarise the site's outputs and install, the numbers read as a path the data does not hold, the seat ticks had no readable order, and the key was too dense. The Landing skill names the form that answers a whole-site summary: a poster of tiles, one per topic, each with a computed figure, a one-line claim, a small glyph from the data, and a link. R3 uses it.

Artifact: web/index.html (hero is a poster of three tiles), web/walk.css, web/assets/walk-hero.svg (the walk tile), web/assets/seats-ring.svg (the seats tile glyph), web/assets/walk-hero.json (computed figures), web/assets/og.jpg (from R2).

Tiles and their figures (computed or read from the repository):
- Walk tile: 8 of 334 anchors, 35 neighbours, 562 edges (tools/make_walk_hero.py from skills/dada/references/anchor-graph.md). Legend names the eight marks.
- Outputs tile: "5 outputs, each a file the run leaves behind", five square glyphs. The five are the contract's artifacts in skills/dada/SKILL.md (Traversal Plan, Decision Records, Panel Reports, Anchor Ledger, Compliance Check). The tile links to what/#outputs.
- Seats tile: 52 critic seat files in skills/dada/seats (crit_*.md), ring glyph with the four landing seats in red. Links to what/#seats.
- Range and install are not tiles. They stay as the hero's text links (range/, install/). Why: the poster is kept to the site's three claims (process, outputs, seats) so the fold holds them; the install page is one link away in the masthead.

Screenshots (same renderer; fonts not loaded offline):
- runs/dada-landing-walk/r3-first-screen-1280.png
- runs/dada-landing-walk/r3-first-screen-375.png
- runs/dada-landing-walk/r3-full-1280.png, r3-full-375.png

Measurements (tools/measure.py, live page):
| Width | Walk tile image | Walk tile legend bottom | Whole poster bottom | Fold | Scroll width |
|---|---|---|---|---|---|
| 1280 x 800 | image box left 678, width 263, top 191, bottom 375 | 405 | 655 | 800 | 1280 (none) |
| 375 x 812 | 541 to 704 | 812 | 1028 | 812 | 375 (none) |

At 375 the outputs and seats tiles lie below the fold (top near 830); only the walk tile is inside the first screen. At 1280 the whole poster is inside it.

- Mobile Floor, check_floor.py --web web: 360px: 12/12 hold 390px: 12/12 hold 430px: 12/12 hold PASS
- check_links: OK links: 4 page(s) checked (web)
- Palette: unchanged (Stance #854d0e, Breakers #be185d, Rules #374151, Critics #b91c1c; min delta-E 37.5; contrast on paper 5.96, 5.25, 8.96, 5.63). The outputs tile is ink on paper; the seats ring uses the same grey and the red.

Open, stated not fixed:
1. Phone: the outputs and seats tiles are below the fold; the first screen at 375 shows the walk tile only. The poster is not complete in the first viewport on a phone.
2. The walk tile is small within its tile at desktop (about 263 px wide); the graph is a constellation of islands (5 real edges join the 8 visited anchors).
3. The brief asked for "extraordinary artistic": this design is a plain grid of boxes. The panel should judge whether it is art or dashboard.
4. No human five-second test has been run.
5. The og card is the R2 walk card (not the poster).

## After R3 (applied, not re-judged)
- The outputs tile names the five files (Traversal Plan, Decision Records, Panel Reports, Anchor Ledger, Compliance Check). The seats tile says the red ticks are the four seats of this landing.
- Measured after the change at 1280 x 800: poster bottom 673 (was 655 with the shorter caption; the two-line tile claim adds 18 px), legend bottom 405, scroll width 1280. At 375 x 812: walk tile 541 to 704, legend bottom 812, outputs and seats tiles below the fold (poster bottom 1080).
- check_floor 12/12 at 360, 390 and 430; check_links OK (4 pages); validate_skills PASS.
- Not re-judged, per the Landing cap of three WHOLE rounds. The four seats' R3 objections that remain are listed in DESIGN-LOG.md, Resolutions, round R3.
