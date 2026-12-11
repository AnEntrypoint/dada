# Critic: Usability (Krug), R23 tablet band

- Anchor used: Steve Krug, Don't Make Me Think. The five-second test (what is this, what do I do next) and "make clickable things obviously clickable"; get rid of half the words, then half of what is left.
- Observed: r23-651.png and r23-900.png. The CTA "See what your agent gets" now sits under the headline, inside the first 800 px (evidence: CTA top 351 at 651, 387 at 900). It is small red underlined text, not a button. The masthead "Install the skill" pill is the only button-shaped thing on the screen. The description (index.html .hero-description) and .hero-detail say the same thing twice. An empty block sits under the caption. The evidence calls the CTA a 13 px plain link; style.css (lines near 246) still holds pill rules that the screenshots show are not applied.
- Findings:
F1 [claim] The CTA move works: the first action is now visible within five seconds, and it no longer sits below two paragraphs. This answers my R22c F2 on position.
F2 [defect] The CTA is the weakest-looking clickable on the screen. The picture now dominates (+17%) and the pill in the masthead out-shouts the CTA, so the visitor sees two competing next steps, "Install" and "See", and the less prominent one is the main one.
F3 [defect] Needless words: .hero-description and .hero-detail repeat "makes, critics, revises/remakes, checks hold or says so". Half of this copy can go.
F4 [defect] The headline "Critics who push back." does not say what this is. The answer is only in the 13 px mono eyebrow "A GRAPHIC DESIGN SKILL FOR AI AGENTS". "52 seats" and "Five outputs" are insider terms.
F5 [premise] The picture is an illustration, but it takes the largest area and says nothing about the next step. The empty block under the caption is dead space.
- Verdict: OBJECT
- Requested change: F2 make the CTA a visible button (the button form was tried and lost to the later rules at style.css lines 153, 167, 246; remove those rules rather than drop the form), or demote the masthead pill. F3 delete .hero-detail. F4 make the eyebrow line the second line under the headline. F5 none.
