Anchor used: the install page's step 01 ("Add the skill", the npx command and its prerequisites) and the home hero line that sets the audience. Both are the points where a newcomer enters.

Observed:
- home 1280 and 375: hero-description opens "For designers who run agents from a terminal."; "52 seats" is the link text, its expansion exists only in aria-label (/what/#seats defines it).
- install 375: command box starts left of the text column (about x=5 against x=23) and wraps "-s / dada"; "Before you start: a terminal ... Node.js" now sits below the command.
- what 1280 and 375: "EDGES, FELT: RULES Kandinsky -> informs -> Dondis"; "Panel R16 verdict"; "walk certificate", "dotted edge", "Lite mode" unglossed in the intro paragraph.
- range 1280: "The traversal starts there."
- Positive: graph nodes carry full-name aria-labels; hero image has alt text; the no-terminal route exists on /install/.

Findings:
F1 [defect] /what/ 1280: "RULES", "anchor graph", "Panel R16 verdict" appear with no gloss for a newcomer.
F2 [defect] /what/ intro (375): "walk certificate", "dotted edge", "Lite mode" are used without gloss; the stop conditions are glossed, these are not.
F3 [defect] home 1280/375: "52 seats" is defined only in aria-label and /what/, so sighted readers meet it undefined.
F4 [premise] home hero: the first sentence gates out non-terminal designers; the no-terminal route is reachable only from /install/.
F5 [defect] install 375: prerequisites follow the command, so a reader without Node or a terminal copies first; the command wraps at "-s / dada" and the box sits outside the text column.
F6 [claim] range 1280: "traversal" is unglossed.

Verdict: OBJECT

Requested change:
F1: gloss RULES and "Panel R16 verdict" on first use in one clause each.
F2: gloss walk certificate, dotted edge and Lite mode in a parenthesis at first use.
F3: show "52 seats = critic seats, each arguing from its own books" in visible text on home, or link the expansion.
F4: add a one-line "No terminal? Start at /install/ (the skills/dada folder route)" beside the hero CTA.
F5: restore the prerequisite line above the command and keep the command on one line inside the column.
F6: replace "traversal" with "the order it is read in".

Blind spot: formal boldness; the tilted command box and rotated text blocks were not weighed against comfort.