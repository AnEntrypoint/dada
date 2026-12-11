# Critic: Usability (Krug), R22c tablet

- Anchor used: Krug, Don't Make Me Think: the five-second test (what is this, what do I do next) and "get rid of half the words, then half of what's left".
- Observed: r22c-651.png (the only round-3 capture; the evidence names r22c-900.png, which does not exist in runs/dada-gh-pages-max/). Headline, then a six-line description, then the CTA "See what your agent gets" at y 572 as a quiet red underlined text link. Then a three-line paragraph that restates the description (index.html .hero-detail). The summary row at the fold shows two of three links. The masthead pill "Install the skill" is the only button-shaped control.
1. F1 [defect] None: 44 px summary links (style.css:44) satisfy "obvious what is clickable"; the dead column-gap removal is harmless.
2. F2 [defect] The first action stays a 13 px text link below six description lines; at 651 px the loudest control is the Install pill, so two competing next steps. Third deferral.
3. F3 [defect] .hero-detail repeats .hero-description ("makes, critics break it, remakes until checks hold, or says so"): needless words, and it pushes the summary row (including "How they connect") past an 800 px fold at 651 px.
4. F4 [claim] The evidence's "r22c-900.png" capture is not in the folder; the 900 px claims rest on the table only.
- Verdict: OBJECT
- Requested change: F2 raise the CTA above the description or restore its button form in the band; F3 delete .hero-detail (or the description's second clause); F4 add the capture or drop the reference. Blind spot: I favour the familiar, so the unusual headline is not my objection.
