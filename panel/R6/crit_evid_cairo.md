- Anchor used: Alberto Cairo, *How Charts Lie* — lies by omission/selective framing; every figure must be retraceable to source under the stated procedure.
- Observed: Reproduced via `CHROME_ARGS=--force-prefers-reduced-motion`, staged `tools/measure.py` (no `web/` edits): folds at 1280x800/375x812, excerpt/link/sizes probes, cross at 1100. Audited `web/index.html:22-23`, `evidence-r6.md:7-23`, `panel/R1/crit_formal_arnheim.md:5`, Krug/Cairo R1 files, `DESIGN-LOG.md:287-295`.
- Findings:
  F1 [claim] Settled folds exact: 1280 img 603/1247, caption 776, excerpt 775, hero 784; 375 img 710/272, caption 779 (33px above fold), hero 843, phone caption link 44px — `evidence-r6.md:7-11`.
  F2 [claim] Quote is verbatim substring of Arnheim R1 F2 (`crit_formal_arnheim.md:5`); three excerpt links name-match local R1 files; full Lite gloss visible at 375.
  F3 [defect] `sizes` not laid-out img slots (`index.html:23`): measured 47vw at 1280/1100, 49-50vw at 375/500/650, not 66vw/58vw (tablet 89-90vw vs 92vw near); 66/58 are % of container.
  F4 [defect] Cross at 1100 irreproducible under stated procedure: reduced-motion errors "no animation" (`style.css:96`); `total:0` only without flag (41 steps) — split omitted, `evidence-r6.md:15`.
  F5 [defect] Links untraceable from pushed repo: `panel/R1/` untracked (`git ls-files` empty), so GitHub URLs 404 at this state; phone caption links Arnheim alone, three-seat excerpt hidden ≤650px.
- Verdict: OBJECT
- Requested change: F3 set sizes to rendered widths (~47vw/~50vw/~90vw) or restate basis; F4 label cross motion-enabled separately or withdraw; F5 commit/push `panel/R1/` with page and let phone caption reach all three credited seats.
