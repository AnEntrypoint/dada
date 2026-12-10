# Evidence split-R3 (re-seat after M26 fixes)

## M26 fixes since split-R2
- Krug F3: node-id links demoted to plain spans (16) — one clickable per authority (name link carries aria-label incl. graph line); visible line refs retained as text. Graph links now 26 anchors (+16 text refs).
- Bringhurst F2 residual: <=650px easing extended — install h1 computed @390: 47px, line-height 48.88px (1.04), letter-spacing -1.41px (-.03em); subpage h1s line-height 1.04 at <=650px.
- Debord F2: visible label added before the starter prompt: Sample brief: copy it whole. (copy target #starter-prompt unchanged, state hidden:0 verified).
- Shklovsky strengthened: subpage h1 ems rotate(-1.2deg) + margin-top -.06em (overlap, first screen); graph row 2 boxes translate ±38px at >=1151px; range kinds sizes vary per item (38/48/36/54/42px caps) with irregular indents 0/1.2/2.1/3.8/5.2em and weight/style variation; starter-prompt rotate(-2deg) translateX(10px).

## Debord F1 measured fold cost (his requested alternative)
Excerpt injected into home hero-type before .hero-summary (probe, not shipped): @1280 excerpt height 223px; caption 726 -> 972 (+246px, below 800 fold), summary 972, hero bottom 1092. @375 caption 1095 (fold 812). Excerpt-on-home breaks the first screen at both widths — the M13 frame swap stands on measurement.

## Measures at final state
- check_links OK 4 pages. check_floor PASS 12/12 all pages (360/390/430).
- Overflow ovf:0 all pages @390/1280. Contrast n=0 (R2 state; M26 changed no colours).
- Home datum unchanged: caption=summary=726 @1280 (M26 selectors do not touch home h1 em).
- web_lint exit 0 expected (no new dashes; re-run at close).

## Trades carried to this round
- Debord F4 (examples per kind): OVERRULE — range is an index page; worked examples are run outputs in other repos, unverifiable from this repo (Cairo standard); kinds now performed as a staggered display list linking the workflow text.
- Debord F3 (walls as tiles): OVERRULE stands — denominators + links + aria-labels + cluster text; demotion would bury the graph-art summary form panels passed at R13.
- Shklovsky: devices strengthened as above; first-screen overlap now on every subpage h1.
