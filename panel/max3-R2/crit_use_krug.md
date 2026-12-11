# Critic: Usability (Krug) — max3 R2

Anchor used: *Don't Make Me Think* — five-second test, trunk test, what-is-clickable, don't make me decode.

## Probes (from r2-{home,what,range,install}-{1280,375}.png)

- **Five-second, home:** Both widths pass "what is this" ("A GRAPHIC DESIGN SKILL FOR AI AGENTS / CRITICS WHO PUSH BACK", "For designers who run agents from a terminal"). "What next" does not: see F2.
- **Trunk test, inner pages:** Passes at both widths on what/range/install — eyebrow ("WHAT YOUR AGENT GETS", "WHERE IT APPLIES", "INSTALL DADA") plus current-page nav state tells me where I am without thinking.
- **Legibility:** Body copy, headlines and the tilted command are readable at both widths, consistent with evidence (contrast n=0, tinyText=[]). Captions carry one link at both widths. Exceptions: F1, F3, F4 below.
- **R1 resolution, verified in renders:** R1-F1 hero pill gone, "See what your agent gets" is underlined text (evidence: computed transparent/underlined). R1-F3 phone nav is one line, What/Range/Install. R1-F4 desktop what/ seat-argue box wholly above fold (512–698@1280) and intro now correctly says "linked below". R1-F5 range phone identity specimen wholly above fold (607–732@375, chips visible in shot). R1-F6 caption down to one link ("This site's run record") both widths, objection link now inside the seat-argue block on what/1280.

## Findings

- F1 [defect] Desktop nav makes me decode words: every 1280 shot reads "Whatyou get", and install/1280 reads "Installthe skill" (current-page item) — the leading space inside `.nav-long` collapses because the links are `inline-flex`; the pill version instead spreads "Install / the skill / →" across 25px gaps like three separate buttons. Fix: restore a normal word space in non-pill nav links (e.g. `gap:.25em`) and tighten the pill gap to match.
- F2 [defect] First action still ambiguous on home/1280: the only pill-shaped, eye-first clickable is nav "Install", while the hero's next step "See what your agent gets", the inline "five stop conditions" link and the footer jump links all wear the same underlined-text treatment — in five seconds I am invited to install before I know what I get; at 375 the hero arrow also sits orphaned at the far right edge, detached from its label. Fix: give the hero next step the single salient treatment on home (or demote the nav pill there), and keep each action's arrow adjacent to its words.
- F3 [defect] Install/1280 signifier contradicts the layout: "Go to the install command ↓" points down at a command already visible beside it mid-screen, in a box tilted −1.2° whose left edge (654px, evidence) juts into the gutter toward the headline column. Fix: drop or retarget that link at widths where the command is in view (keep it at 375, where the command is genuinely below), and untilt the command box.
- F4 [defect] Range/1280 motion specimen fails first glance: a tall empty box with one small red bar at the top reads as broken or still-loading until I wait or read the caption below it. Fix: rest the specimen mid-fall (or label it inside the field) so its purpose is legible in the first second.
- F5 [claim] Phone nav ≥44×44 is not observable in the R2 shots — evidence states the min-width fix landed after the shots, and in the 375 renders What/Range still look narrower than 44px. Fix: re-shoot the four 375 pages post-fix so the claim is render-verified, not just source-verified.

VERDICT: OBJECT
Andon: yes
