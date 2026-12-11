### Panel, WHOLE, max-R20 (artifact examined: https://anentrypoint.github.io/dada/ at f274559)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Usability (Krug) | Don't Make Me Think: five-second test, what is clickable, needless words | 1280 and 375 pass the five-second test: DADA wordmark, "A graphic design skill for AI agents", headline, CTA at 351-395 px. At 375 the three topics sit at 721-810 of an 812 fold, and below a 740 fold. | OBJECT | F1, F2, F4 |

Findings:
F1 [defect] index.html:48 (hero-summary) is ordered after the picture (style.css:324). At 375 x 812 it spans 721-810; at 360 x 740 its bottom is 804, so the topics are not in view on a common Android viewport. Requested change: order the summary directly after the CTA on phones. Measured with the same copy: summary 409-498, picture bottom 671, caption 748 at 375 x 812; summary bottom 498 at 360 x 740 (picture 664); summary 386-475 at 390 x 844. The picture stays complete above the fold, so the First screen rule holds. The R19 decline (caption 887) was measured on the three-line summary.
F2 [defect] The "five stop conditions" link (index.html hero-detail) is an inline box 137 x 20 px at 375 and 390. The CTA and summary links are 44 px. Requested change: a 44 px tap box at phone widths, re-measured at 44 or more.
F3 [defect] That link goes to github.com with no ↗, while the caption's external links carry ↗ (index.html:51). Requested change: add the mark.
F4 [claim] index.html:51 caption: "Illustration, not a run record. A real verdict from round 16". "Run record", "round" and "verdict" are undefined on the first screen. Requested change: "Illustration. Read a real critic verdict ↗". Line count not re-measured.
F5 [claim] Legibility probe at 375 (picture img 251 px): MAKE traces to the eyebrow "MAKE. QUESTION. GO FURTHER." (y 86) and to "DADA makes the work" (y 219): PASS. BREAK and REMAKE touch no label; "argues it out" and "revises" are paraphrases only. No change requested.

Statuses:
- M5 (summary two lines, picture kept at 241): repeated with refuting figures. On web/ at f274559 the img is 251 px, caption bottom 645 (evidence 638), summary bottom 810 (evidence 804). It still sits inside 812, so the status holds; the evidence figures are stale.
- Desktop picture offset (MET): 1280 picture bottom 715, caption 735, inside 800.
- Arnheim collapse of the stacked .hero-art img rules: due. Trigger fired; style.css now has 24 "hero-art img" occurrences on 23 lines.
- Other earlier findings: none repeated.

Andon pulled: no
