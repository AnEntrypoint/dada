# Evidence split-R2 (re-seat after M25 fixes)

Procedures: measure.py per page, folds settled reduced-motion, check_floor per
page, check_links recursive, web_lint. Screenshots in runs/dada-gh-pages-split/.

## Fixes applied since split-R1 (M25)
- Nav: Where-it-applies added to every masthead; current page is aria-current span
  (no self-links); text nav links underlined + min-height 44; phone fit CSS at <=650
  (360px middle link was 39px wide -> now above 44; floor PASS all pages).
- Range: Editorial restored to h1 (5 kinds, matching meta/body list); kinds line
  performed as stacked display spans with stagger (Identity/Posters/Editorial/
  Interfaces/Motion), Editorial italic red.
- Subpage h1 em lines staggered (display block, margin-left .35em); graph row 2
  misregistered ±14px at >=1151px; starter-prompt rotated -1.2deg.
- Cluster bars: specificity fixed (.graph-row>div.cl-*), computed border-left now
  distinct per cluster (rules grey, break rgb(240,143,192), welcome rgb(240,160,90),
  lens rgb(232,121,249)); cluster name printed as text in each block's small line.
- Home caption link min-height 24px at >=1001px (targets under24=[] @1280);
  figcaption margin-top -4px compensation (pre-fix effective gap ~1px at 19px height).
  Datum re-measured exact: 726=726 @1280, 721=721 @1100, 748=748 @1001; phone
  caption 789 (23px above fold; phone h1 leading/tracking eased per Bringhurst F2).
- 42 graph links carry aria-labels (name — work (author), graph line N; node-id
  links: Graph line N: label). Visible text unchanged.
- Install step 03 is now article + h2 heading (was plain p). Phone order swap
  REVERTED: floor M9 (h1 in fold) outranks it; measured invitation-first @390:
  h1 bottom 306, command pre top 719 (< 844 fold) — command visible without swap.
- Excerpt moved to end of what page (after seat-art) and reset DM Sans 15px/1.65,
  max-width 55ch (computed font verified DM Sans).
- Emphasis unified to display family (Georgia) everywhere; size hierarchy retained
  (.8em red em vs 1em ink em on home) — Bringhurst F1 size part declined with trade
  (measured: 1em wrapped "Go further." and broke datum 728->826; .8em keeps datum).

## Measures at final state
- Home folds/cross/contrast unchanged-clean: cross total:0 @1280/375 (six words).
- Contrast n=0 all four pages @390/1280. Overflow past [] all pages sampled.
- check_floor PASS 12/12 on index, what, range, install (360/390/430).
- check_links OK 4 pages. web_lint exit 0.
- Targets @1280: under24=[].

## Overrules carried into this round (judge the trades)
- Krug F2 order swap: reverted (above); command in fold invitation-first.
- Debord F1 excerpt-on-home: frame-swap history M13 (hero crowded 3 rounds);
  caption links the objection directly; excerpt now closes what page.
- Debord F2 install promise: the "extraordinary...converges" text is the labelled
  sample brief (Copy brief: invoke the skill), not a claim about this page;
  success line prints the token test honestly.
- Kant F1/F2: "extraordinary" is sample-brief wording; the sink fall is the
  unpurposed moment (no CTA inside it), beats are the legibility contract.
  F3 agreed: measures in this file are hygiene, not aesthetic discharge.
- Bringhurst F1 size: above. Shklovsky F1 quarantine: stagger/misregister/rotate
  carry the device language to subpages (partial adapt).
