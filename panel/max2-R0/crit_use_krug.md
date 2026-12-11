Anchor used: Don't Make Me Think (Steve Krug) — five-second test, trunk test, one obvious action, obviously clickable things.
Observed: Masthead DADA* + DIRECTED AMBITION DESIGN AGENT and eyebrows 02/03/04 on inner pages; evidence-r0.md rendered measures/probes.
Findings:
F1 [defect] Home first screen offers four actions — nav Install pill, hero 'See what your agent gets', GitHub 'five stop conditions', illustration caption (bottom 726px at 1280x800) — no one obvious action.
F2 [defect] Range: h1 names five topics twice (h1 + .range-uses), no specimen, 110-word body; sole content CTA exits to GitHub workflow. Stranger can list topics, not what doing next gets them.
F3 [defect] Install: 'Bring your own ambition' h1 and hero CTA 'Explore the open source skill ↗' send visitor off-page; actual npx command and Copy setup (button hidden in markup) sit below hero.
F4 [defect] Clickability inconsistent: current-page nav item is non-link span, pill-styled on Install but a linked pill elsewhere; home wordmark href='#'; 12px hero summary has 0 links yet reads as navigation.
F5 [claim] Probed passes: home eyebrow/subcopy state site+topic in five seconds; inner h1s+eyebrows pass trunk topic test if header covered.
Verdict: OBJECT
Requested change: F1 one primary button per page; F2 name DADA+outcome in h1, show one specimen, CTA=Install; F3 hero CTA=copy/run command, unhide Copy; F4 style links/current consistently, remove fake-nav #/summary affordance.
