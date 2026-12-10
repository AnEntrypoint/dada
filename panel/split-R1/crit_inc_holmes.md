Anchor used: *Mismatch: How Inclusion Shapes Design* (Kat Holmes) — exclusion is a person–design mismatch, often situational; a fix for one extends to many. (Seat file lists this title, not the prompt's.)

Observed: Skip link, `lang="en"`, descriptive hero alt, `aria-hidden` arrows, 3px `:focus-visible`, reduced-motion kills animation. Evidence: contrast `n=0`, floor 12/12. Reproduced: `measure.py --preset mobile` on install — tiny/under44 `n=0` at 360/390/430; `check_floor.py` PASS 12/12 (install, what).

Findings:
- F1 [defect] Range is orphaned: all four navs list only What/Install; home/what/install have zero `range/` links; no `aria-current`, plus self-links on what/install. A newcomer, keyboard or screen-reader user cannot discover page 03.
- F2 [defect] What-page link names are bare surnames / "line 327", repeated identically (Samara ×3, Müller-Brockmann ×2). Meaningless out of context in a links list or voice control.
- F3 [defect] Install step 03, "HOW YOU'LL KNOW IT WORKED", is a plain `<p>` outside the articles; heading navigation ends at 02, hiding the success test from screen-reader/phone scanning.

Verdict: OBJECT

Requested change: F1 — add "Where it applies" to every nav, mark current page, drop self-links. F2 — name work + destination in each link. F3 — make step 03 an heading/article like 01–02.