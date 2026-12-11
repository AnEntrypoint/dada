### Panel, WHOLE, max-R20 (artifact examined: https://anentrypoint.github.io/dada/ at f274559)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Evidence (Cairo) | How Charts Lie: every printed figure reproducible from its own measurement | Phone and 1280 figures in evidence-r20.md were measured at a narrowed layout (F1); the phone summary separator dangles at line end (F2) | OBJECT | Re-measure with the scrollbar hidden and correct the evidence-r20.md rows (F1); keep each separator with the item after it (F2) |

Findings:
F1 [defect] measure.py's iframe shows a 15 px scrollbar when the page is taller than --fold. fold.js at W=375 gave clientWidth 360, so the evidence "375" row is a 360 layout, and its "390" row (picture 251, caption 645) is a 375 layout. With html{scrollbar-width:none} injected, true values: 375: picture 251, caption bottom 645, summary 721 to 810 (2 px margin, not 8); 390: picture 261, caption 628, summary 705 to 794; 1280: picture 680, bottom 715, caption 735. The last-row decision holds; its figures do not.
F2 [defect] At 375 the "·" after "52 critics" is the last box on line 1 (x 234 to 242), and "How they connect" wraps to line 2. At 390 the same (x 235 to 243). Visible in r20-375.png.
F3 [claim] Legibility probe (SKILL.md:43), first screen at 375 (251 px picture) and 1280: the black BREAK slab is traceable end to end and touches the MAKE row above and the red RE below. Its K is covered by translucent tape at both widths. PASS, occlusion noted.
F4 [claim] style.css:177, :180, :320, :329, :356 match the evidence citations; the figcaption link target exists. Cross total 0 at all six widths.

Statuses:
- MET "phone summary inline so separators do not hang": refuted by F2.
- "picture kept at 241 px at 375" (M5): kept, but 251 px at true width (F1).
- "desktop picture offset 116 px at 1280": holds at true width (bottom 715, caption 735).
- Declined 900 band, 375 void, low-contrast pair, Vignelli: not repeated.

Andon pulled: yes. Phone and 1280 figures do not match the layout they name; re-measure before the verdict is final.