# Evidence R1 — DADA GitHub Pages after moves M1–M6

Screenshots: fold-1280-after.png (1280x800), fold-375-after.png (375x812), opened by the conductor.
Measurements: tools/measure.py on staged copy; check_floor.py --web web.

## First screen, before -> after
- 1280x800: img bottom 935 -> 753 (fold 800); img right 1247 -> 1175; caption bottom 786, right 1208.
  Summary nav (.hero-summary) bottom 786, inFold true.
- 375x812: img right 467 -> 294 (viewport 375); img bottom 1013 -> 757; caption bottom 808 (fold 812).
  Summary nav bottom 597, inFold true.

## Presets after (1440 / 390, fold 800)
- overflow: ovf 0, past [] both widths (was figcaption/img past entries).
- contrast: n=0 both. targets: under24 [] both. structure: imgsNoAlt 0, dupIds [].
- perf: 5 requests, 168 KB at 1440 / 69 KB at 390, FCP 928/668 ms, LCP unmeasured by browser.
- cross (motion): violations [] total 0 both widths.
- Mobile Floor: PASS 12/12 at 360, 390 and 430 (was FAIL tiny.n=63); tiny n=0, under44 n=0.

## Claims/copy changes to judge
- Meta description and hero now say critic seats arguing from their own books; "No move quota: a run
  stops when its five stop conditions hold."
- Legend now prints the counting rules: 12 canon works tagged in the graph, 1 by Black designers
  (named); 52 critic seats, 50 authorities, 2 named erasure seats, 3-7 sit per run.
- Section headings are the SKILL artifact names: Traversal Plan, Decision Records, Panel Reports,
  Anchor Ledger, Compliance Check.
- Build-chip is plain text; graph-art authority names are links to their graph lines (44px targets).
- Head has canonical + og: absolute on https://anentrypoint.github.io/dada/ with the sculpture PNG.

Known margin: mobile caption bottom is 808 of an 812 fold (4px). Desktop caption bottom 786 of 800 (14px).
