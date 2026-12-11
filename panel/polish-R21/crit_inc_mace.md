Anchor used: Mace et al., The Principles of Universal Design: Principle 4 (Perceptible Information, a second channel) and Principle 5 (Tolerance for Error), with Principle 6 (Low Physical Effort / size and space for approach and use).

Observed: style.css line 2 gives a:focus-visible a 3px red-deep outline, 5px offset. Link targets carry min-height 44px (hero-summary a, mark-link, hero-cta, nav). Order rules for the hero exist only at max-width 650 (line 397), so at 651-1000 the visual order follows the DOM. r21-375, r21-900 and r21-1280 show the three summary links underlined, which is a second channel beyond colour. r21-800 shows no summary row at its measured y of 569 and an empty picture frame from y 618. what/index.html line "(five stop conditions and the walk certificate before it may finish)" repeats the phrase it explains.

Findings:
F1 [claim] "Order now matches" rests on measurement; no real Tab press and no focus-ring screenshot exist, and r21-800 contradicts the 569/618 figures.
F2 [claim] Forced-colours focus is scoped to showcase/install only (line 333); the hero ring is not shown in any mode.
F3 [defect] what/ finish paragraph repeats "five stop conditions" inside its own parenthesis.
F4 [premise] Picture below the 800 fold is an acceptable price for focus order; it has alt text and carries no sole information.

Verdict: OBJECT

Requested change: F1 a real Tab-press screenshot at 800 and 375 with the ring visible, and a recaptured r21-800. F2 a forced-colours capture of the hero. F3 delete the repeated words. F4 none.