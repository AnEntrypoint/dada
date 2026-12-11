# Critic: Usability (Krug), R22b tablet band, WHOLE round 2

- Anchor used: Steve Krug, Don't Make Me Think: the five-second test (what is this, what do I do next) and "make clickable things obviously clickable"; omit needless words.
- Observed: r22b-900.png and r22b-651.png. Headline "Critics who / push back." sits beside the picture, both in the first screen; the "A GRAPHIC DESIGN SKILL FOR AI AGENTS" line states what it is. The CTA "See what your agent gets" is small red underlined text (style.css line 327 makes .hero-cta transparent, 13px) at y 559 to 572, below a five-line paragraph; the outlined "Install the skill" pill in the masthead is the only button-shaped thing. The caption no longer collides with the nav; summary rows wrap with no stray dot.
- Findings:
F1 [claim] Picture-beside-headline plus masthead caption removal passes the five-second test: what it is is readable at once.
F2 [defect] First action is still a text link, pushed 115 to 152 px lower by the three-line headline; the pill outranks it. Round 1 F2 is deferred, not fixed, and the cost grew.
F3 [defect] hero-detail ("It makes, critics break it...") still restates hero-description: needless words, deferred to O6.
F4 [premise] The evidence says the summary is one line at 1000 px; its own table shows 59 px (two lines) at 651 to 900, as the screenshots show. Wrap is clean.
- Verdict: OBJECT
- Requested change: F2 make the CTA look like a button and sit above the paragraph or right after the headline; F3 delete hero-detail; F4 none.