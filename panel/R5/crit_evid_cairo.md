- Anchor used: Alberto Cairo, *How Charts Lie* — a truthful visualisation shows its data honestly; every printed figure and label must let the reader verify it, and omission that misleads is a lie by selection.
- Observed: Reproduced settled figures with `CHROME_ARGS=--force-prefers-reduced-motion`, staged `tools/measure.py`, `--fold` 800/812. At 1280: img bottom 604/right 1247, caption = excerpt bottom 782, hero bottom 790 — all exact. At 375: caption bottom 768 (44px above fold), hero/`#what` top 792 (20px inside fold), Lite-short shown — exact. Cross at 1100px (motion on): `total:0`, no violations. Excerpt link target `panel/R1/crit_formal_arnheim.md` (web/index.html:22) exists on disk and states the “caption 4px” objection.
- Findings:
  F1 [claim] Settled fold figures reproduce exactly at 1280 and, except F2, at 375; cross at 1100px = 0/41 instants below 4.5:1.
  F2 [defect] Evidence-r5 prints 375 img right 256; reproduced value under the stated procedure is 259 (x101 + w158) — a stale, irreproducible figure.
  F3 [defect] Attribution names match DESIGN-LOG.md:153 (Arnheim + Krug + Cairo), but the link at web/index.html:22 opens only Arnheim's verdict; the Krug and Cairo R1 verdicts in panel/R1/ are unlinked, so the trace proves one of three credited seats.
  F4 [defect] At 375 the excerpt is `display:none` (web/style.css:266): caption carries the words unattributed, with no Panel R1 credit or link on phones.
- Verdict: OBJECT
- Requested change: F2 correct 256 to 259 (or re-measure and print that); F3 link all three R1 verdicts, or link the DESIGN-LOG resolution that names all three; F4 carry a short Panel R1 attribution in the phone caption.
