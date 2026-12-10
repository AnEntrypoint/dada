Anchor used: *The Principles of Universal Design* (Ronald Mace et al.) — Principle 4, Perceptible Information (redundant coding, never colour alone), and Principle 7, Size and Space for Approach and Use.

Observed: Named check `focus-visibility-Tab` (real Tab presses via CDP, 390/1280, all four pages): every stop is `:focus-visible` with a 3px solid outline at 5px offset (`web/style.css:2,184,335`). Own measures: contrast n=0 on all pages @390/1280; reduced-motion rule at `web/style.css:96`. The stated screenshots exist (1280x800, 390x844) but image vision is unsupported in this session, so I judged from DOM, CSS and measures.

Findings:
F1 [defect] `web/what/index.html:126` legend says bar colour encodes cluster, yet computed border-left is rgb(116,141,178) on all 10 graph blocks @390/1280; the `web/style.css:309` shorthand outranks `:310-313`, leaving only a 10% tint — colour alone, and misdescribed.
F2 [defect] Home caption link @1280 measures 404x14px (`web/index.html:53`): it passes WCAG 2.5.8 only via 169px spacing, but a 14px-high target fails Mace's ease of approach.

Verdict: OBJECT

Requested change:
F1: Fix specificity so per-cluster bar colours compute as the legend claims, and print the cluster name as text on each block, so it survives forced colours (where all bars computed rgb(0,0,0)); re-measure distinct computed colours.
F2: Give the caption link min-height of at least 24px; re-run targets @1280 to under24=[].
