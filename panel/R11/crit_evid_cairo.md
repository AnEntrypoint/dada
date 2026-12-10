- Anchor used: Alberto Cairo, *How Charts Lie* — a printed figure misleads unless source, method, denominator and limits let any reader reproduce it.
- Observed: Staged `tools/measure.py` under `CHROME_ARGS=--force-prefers-reduced-motion`, folds 800/800/812 (evidence-r11.md:3-4), reproduced every settled figure at 1280/1100/375; raw datum difference 0 at desktop widths before rounding.
- Findings:
  F1 [claim] 1280×800: img x575 w672 bottom664 right1248, caption = summary = 683, hero bottom 803 — matches evidence-r11.md:7-8.
  F2 [claim] 1100: img x493 w577 bottom662 right1070, caption = summary = 681, hero 801 — matches evidence-r11.md:9.
  F3 [claim] 375×812 (client 360 at 375, 1265 at 1280, evidence-r11.md:4): img x60 w241 bottom699 right300, caption bottom 755, hero 830; 812−755 = 57px, verifying web/index.html:36.
  F4 [claim] Nominal slots reproduced: 375 64.2%, 650 65.3%, 768 89.2%, 1280 52.5% (evidence-r11.md:12), consistent with the `sizes` string on `<source>`/`<img>` at web/index.html:23.
  F5 [claim] Excerpt quote at web/index.html:36 is verbatim panel/R1/crit_formal_arnheim.md:5 F2; Krug illegibility (panel/R1/crit_use_krug.md:8) and Cairo 4px premise (panel/R1/crit_evid_cairo.md:9) are correctly separated.
- Verdict: PASS
- Requested change: none
