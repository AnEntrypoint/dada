# Critic: Usability (Krug), R25

- Anchor used: Krug, Don't Make Me Think. Make clickable things obviously clickable, and spend no thought on the next step. Five-second test, first action visible.
- Observed: r25-651.png and r25-900.png. At 651 px the red-outlined button reads "See what your agent / gets →" with the arrow now on the label's last line, centred in the pill. At 900 px it is one line. The H1 is above the button, the button is above the description, and the nav has "Install the skill →". The evidence file's measurements (182 x 58 at 651 to 800, 228 x 44 above 800, no focus overlap, keyboard outline 3px) match what the screenshots show. The prompt states no fact the evidence or artifact lacks.
- Findings:
F1 [claim] R24 F3 is fixed: the arrow is no longer detached, and the button still reads as a button. No change.
F2 [claim] The first-screen answer holds in five seconds. The H1 and "A GRAPHIC DESIGN SKILL FOR AI AGENTS" say what this is, and the one filled-border button says what to do. At 651 px the wrapped label leaves "gets →" alone on line two; this is cosmetic and not worth blocking.
F3 [premise] The repeated hero-detail, and "How they connect" below the 800 px fold at 651 px, are deferred (O6, summary row). The state does not make them worse, so I do not repeat them.
- Verdict: PASS
- Requested change: none
