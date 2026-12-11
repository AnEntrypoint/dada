# Critic: Usability (Krug), R21

Anchor used: Steve Krug, Don't Make Me Think: the five-second test (what is this, what do I do next) and "omit needless words".

Observed: r21-375.png, r21-900.png, r21-1280.png: H1 "Critics who push back.", one-line purpose, red underlined "See what your agent gets ->" and the Install pill all read in five seconds. The eyebrow removal helped: one clear line before the headline. r21-800.png: after change 2 the picture is a blank panel at y 618+ and the summary row (evidence: y 569) is not visible, although the 900 shot shows it. r21-what-375.png: H1 "Critics who push back. Five things you get back." and a parenthesis repeating "five stop conditions".

Findings:
F1 [defect] 800 px shot shows no summary row where the evidence table puts it (569); the row sits under animation beat40 (style.css line 106), so the table and the screenshot disagree.
F2 [defect] .hero-detail ("It makes, critics break it, and remakes until its checks hold, or says so.") restates the description above it; needless words, and "so." orphans at 375, 800 and 900.
F3 [claim] Moving the picture below the text at 651-1000 is acceptable: the first action stays in the fold at 700-900.
F4 [defect] what/ first screen: two headlines in one H1 and the repeated "five stop conditions" make the visitor decode before reading.

Verdict: OBJECT

Requested change: F1 re-shoot 800 and confirm the row is visible; F2 delete .hero-detail or merge it into the description; F4 cut the H1 to one phrase and the parenthesis to one mention.
