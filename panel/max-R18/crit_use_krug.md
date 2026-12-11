### Panel, WHOLE, max-R18 (artifact examined: https://anentrypoint.github.io/dada/)
| Critic | Anchor used | Observed | Verdict | Requested change |
|---|---|---|---|---|
| Critic: Usability (Krug) | Don't Make Me Think: five-second test, trunk test, one obvious next action | 1280 fold names the thing only in an 11px eyebrow; two next actions of unequal weight; caption link named "run record" goes to one seat file; CTA crosses the sink animation at 375 and 390 | OBJECT | Make Install the hero's primary action; relabel the caption link; cut the hero description to one sentence; stop the CTA being crossed during the entrance |

Findings:
F1 [defect] The caption reads "THIS SITE'S RUN RECORD ↗" (web/index.html:51) but links to panel/max-R16/crit_formal_arnheim.md, one critic's seat file. Trunk test: the label promises the run and the link delivers one seat. Change: relabel it to name a single critic's verdict, or link the run directory.
F2 [claim] Two next actions of unequal weight: the header pill "Install the skill →" (index.html:32) and the hero text link "See what your agent gets →" (index.html:45). The install step, which this audience needs, is only a header pill; the hero's one action leads to an information page. Change: make Install the hero's primary button and demote "What you get" to a secondary link.
F3 [claim] Needless words before the action: hero-description (index.html:44) is four sentences with two negations before the visitor learns what DADA does. Change: one plain sentence stating what it does.
F4 [defect] Motion cross: the CTA becomes visible while .hero-art img's sink animation (style.css:7-8) still crosses it at 375 (u=0.425, 416 px overlap) and 390 (u=0.425 and 0.45) (evidence-r18.md, motion cross). The first action is occluded during entrance on phones. Change: start the CTA's entrance after the sink ends, or lift it above the image, then re-run the cross preset.
F5 [claim] Trunk test on /what/: the h1 repeats the home headline "Critics who push back." (what/index.html:41, index.html:43), so the inner page gives no new where-am-I signal beyond the aria-current span. Change: give the inner page its own h1.
F6 [claim] At 375 the masthead caption that expands DADA is not in fold-375-live.png, and the asterisk gloss appears only in the footer (index.html:58). Change: expand the acronym inside the first fold.

Statements of meaning: At 1280 the first screen does answer "what is this" (eyebrow, index.html:37) and the header gives a working path to each page, so the trunk test passes on the home page. The phrase "run record" is never defined on the page.

Opinions: The MAKE BREAK REMAKE art is strange by design; my blind spot is favouring the familiar, so I defer to the art seats on it. Contrast findings (evidence F4) are outside this seat.

Andon pulled: no

Verdict: OBJECT