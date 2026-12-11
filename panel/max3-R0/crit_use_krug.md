# Critic: Usability (Krug) — max3 R0

Anchor (all findings): *Don't Make Me Think* (Steve Krug) — five-second/trunk tests, obvious signifiers, one obvious action, omit needless words.

**F1 [defect] Two first actions on home.** Anchor: one obvious action. Observed: nav pill "Install the skill" y23–70 h47 @1280 (y7–51 @375; `tools/measure.py`, fold 800/812) competes with hero CTA "See what your agent gets" y551–599 / y323–367, plus 5 more visible main links above the fold — 10 choices before acting. Requested: demote hero CTA to secondary; keep Install as the single pill action, or vice versa.

**F2 [defect] Dead pill on install/.** Anchor: clickable things must not lie. Observed: `header .pill` is `<A href=install/>` on home/what/range, `<SPAN href=null>` on install, same size/position (y23–70 @1280, y7–51 @375). It looks clickable and does nothing, on the conversion page. Requested: plain `aria-current` span for current page, as what/range do; reserve `.pill` for links.

**F3 [defect] `↓` and `.text-action` change meaning by page.** Anchor: conventions/signifiers. Observed: `↓` means page change in nav, hero CTA→`what/`, range CTA→`../install/`, but in-page jump on install→`#install-command` (command y739–779 vs CTA y441–485 @375; y377–392 vs y600–644 @1280, sideways/backwards). `.text-action` is underlined on home, `deco=none` on range/install. Requested: `↓` only in-page, `→` for navigation; one `.text-action` style everywhere.

**F4 [defect] Needless words before action pays off.** Anchor: omit needless words. Observed: `.hero-detail` y617–691 h74 @1280 (y367–460 @375) — stop conditions, lite mode — with mid-sentence GitHub link h20, then `.hero-summary` y701–760 "52 seat definitions · Anchor graph" jargon links. Requested: move qualifiers/summary to what/; first screen keeps what-it-is, what-next, one link.

**F5 [defect] what/ trunk test: location clear, exits not.** Anchor: trunk test/obvious links. Observed: current-page span + eyebrow say where I am, but main has 39 links; from y1757 @1280 bare surnames ("Kandinsky", "Dondis") link to GitHub anchor-graph lines, "Samara" twice to L56 (y1890, y2024). Requested: label "in the anchor graph ↗" or keep one graph link per group.

VERDICT: OBJECT
Andon pulled: yes — F2 dead pill on install page.
