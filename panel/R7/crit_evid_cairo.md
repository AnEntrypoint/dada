- Anchor used: Alberto Cairo, *How Charts Lie* — every printed number needs a stated source, method and honest limits; a figure no reader can reproduce under the stated procedure must not ship.
- Observed: Re-ran staged-copy measures (never editing /data/workspace/dada/web/): reduced-motion folds at 1280x800 and 375x812, widths 375/500/650/768/1000/1100/1280, and cross at 1100px with motion on. All evidence-r7.md:9-12 figures reproduced exactly; excerpt at web/index.html:22 checked against panel/R1/crit_formal_arnheim.md:5 and git ls-files panel/R1/.
- Findings:
  F1 [claim] 1280x800 settled: img x648 w600 right1247 bottom603, caption bottom776, excerpt775, hero784 — exact match to evidence-r7.md:9.
  F2 [claim] 375x812 settled: img x91 w177 right269 bottom693, caption bottom787 (25px above fold), hero851 — exact match to evidence-r7.md:11-12.
  F3 [claim] 768: img x34 w685 (89vw) reproduced; cross at 1100px motion-on returned total:0, violations:[] under tools/measure.py cross preset.
  F4 [claim] sizes at web/index.html:23, "(max-width:650px) 49vw, (max-width:1000px) 90vw, 47vw", ceilings the measured slots: 47.2vw@375, 47.8vw@500, 48.2vw@650, 89.2vw@768, 89.6vw@1000, 46.7vw@1100, 46.9vw@1280 — inside evidence-r7.md:19-20 ranges, never under-slotting the image.
  F5 [claim] Quoted excerpt is verbatim substring of panel/R1/crit_formal_arnheim.md:5 F2, "the navy caption band sits 4px from the fold"; Krug (F5) and Cairo (F6) R1 files concur on the fold-caption defect.
  F6 [claim] Excerpt and phone-caption links (web/index.html:22-23) to panel/R1/crit_formal_arnheim.md, crit_use_krug.md, crit_evid_cairo.md all resolve to tracked files per git ls-files panel/R1/.
- Verdict: PASS
- Requested change: none
