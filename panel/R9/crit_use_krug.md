- Anchor used: Krug, *Don't Make Me Think* — five-second test (what is this, what can I do), make clickables obvious, link labels say where they go, omit needless words, one dominant action.
- Observed: 1280 and 375 R9 folds; evidence-r9.md (phone caption bottom 775, 37px above fold; slots); index.html hero/caption markup and CSS link rules.
- Findings:
  F1 [claim] Five-second test passes for topic and first action: eyebrow, headline, and lede say a graphic-design skill for AI agents, checked by critics; "Install the skill" pill is visible top-right on both screens.
  F2 [claim] Excerpt below the artifact list in #what no longer competes on the first screen; required clickables are fixed — nav "What you get" underlined on both, phone caption underlined with plain label and arrow ("Illustration, not a run record — see the objection ↗"), desktop caption first span "MAKE / BREAK / REMAKE" underlined.
  F3 [defect] Hero inline link "five stop conditions" is same-colour with no underline in both screenshots (base `a{text-decoration:none}`, no hero-description rule) — a clickable the visitor cannot see is a clickable that does not exist.
  F4 [defect] Desktop caption link label "MAKE / BREAK / REMAKE" never says it leads to the Arnheim objection file, unlike the phone caption's plain label — destination must be guessed.
  F5 [defect] The lede makes the visitor decode before acting: a parenthetical gloss on "five stop conditions" plus the Lite-mode parenthesis (repeated in #what) are process words with no job in the first five seconds.
- Verdict: OBJECT
- Requested change: F3 underline `.hero-description a`; F4 give the desktop caption the phone's plain destination wording; F5 cut the Lite gloss from the hero lede (keep it once, where asked); F1–F2 none.
