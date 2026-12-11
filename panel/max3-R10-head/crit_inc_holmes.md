Anchor used: The install page's step 01 "Before you start" block (web/install/index.html), which explains terminal, Node.js and npx in place, read against the home hero's audience line "For designers who run agents from a terminal" (web/index.html).

Observed:
- r10b-install-375.png: terminal, Node.js, npx and $dada are explained where they appear; the no-terminal fallback is small text under the command.
- r10b-home-375.png: the masthead caption is not rendered at 375; DADA* is expanded only in the footer.
- r10b-home-1280.png, r10b-what-1280.png: "critic seats", "anchor graph", "stop conditions", "Cairo, How Charts Lie" and "RULES" chips are unglossed; range/ glosses "the graph" in line.
- r10b-range-375.png: nav reads "Range" and "Install" alone (.nav-long is display:none at 650px).
- r10b-install-375.png: the command box starts left of the 23px text margin.
- evidence-r10b.md, cross preset at 375: detail word enters over 4116 px of ink, worst 1.28:1 at first visibility, visBad 0.

Findings:
F1 [defect] The first screen names one audience (terminal users) with no visible path for anyone else; the fallback is only on install/.
F2 [defect] At phone width the only expansion of the DADA* mark is in the footer.
F3 [claim] First-screen jargon (critic seats, anchor graph, stop conditions, Cairo, RULES chips) is unglossed on home and what.
F4 [claim] Phone nav drops "where it applies" and "the skill", so "Range" and "Install" lose their qualifiers for sighted and screen-reader users.
F5 [claim] The 375 detail word over ink is a transient the evidence records no visible failure for; a situational limit (glare, low vision), not a defect.
F6 [claim] The 375 command box overhangs the text margin; visual only.

Verdict: OBJECT

Requested change:
F1: add one line under the home audience sentence naming the no-terminal route, linking to install/#install.
F2: show the masthead caption or a DADA* gloss within the first screen at 375.
F3: gloss critic seats, anchor graph and stop conditions where first used, or link them to range/.
F4: give phone nav links an accessible name carrying the qualifier (visually hidden text, not display:none).
F5: none.
F6: none.