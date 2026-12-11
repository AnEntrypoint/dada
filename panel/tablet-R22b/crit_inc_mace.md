Anchor used: Mace et al., The Principles of Universal Design: Principle 6 (low physical effort), Principle 7 (size and space for approach and use), Principle 3 (redundant channels).

Observed: r22b-651.png, r22b-900.png: "52 seats" and "How they connect" wrap to stacked rows. style.css line 249 sets .hero-summary a to min-height 24px (overriding the 44px of line 96), row gap 2px. Focus ring (line 2): 3px solid #b83220, offset 5px. Forced-colours rules exist (lines 321, 333). Links are underlined; "push back." is red plus italic plus larger.

Findings:
F1 [defect] Summary links are 24px tall with 2px row gaps at 651-900 px; every other band target is 44px. The ring (3px plus 5px offset) is wider than the gap and lands on the neighbouring link.
F2 [claim] Forced colours: logged unverified. Rules are declared, but no render was captured; my duty stays open.
F3 [premise] The overrule rests on a computed outline from focus(), not a Tab capture. That proves the ring is declared, not seen; presence not disputed.
F4 [claim] Caption hidden at 1001-1099 px duplicates the footer line; accepted.

Verdict: OBJECT

Requested change:
F1: min-height 44px on .hero-summary a, or a row gap above 8px.
F2: capture 651, 900, 1000 px under forced-colors emulation.
F3, F4: none.