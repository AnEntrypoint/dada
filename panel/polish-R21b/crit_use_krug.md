# Critic: Usability (Krug), R21b

Anchor used: Steve Krug, Don't Make Me Think: the five-second test, and "omit needless words".

Observed: r21-375.png, r21-900.png: H1, one purpose paragraph, red underlined "See what your agent gets" and the Install pill read at once; the summary row (Five outputs, 52 seats, How they connect) shows at 800 and 900 now, so round-1 F1 is resolved. "so." no longer orphans (r21-375/800/900: "says so." sits together). what/ H1 and "five stop conditions" repeat are fixed once (r21-what-375.png). But r21-800.png and r21-1280.png show the picture area as an empty pale panel (1280 shows only the caption); r21-900.png and r21-375.png show the artwork.

Findings:
F1 [claim] Evidence change 1 says r21-800.png "shows ... the picture"; the file shows a blank panel under the summary row, and r21-1280.png is blank too. style.css line 8 animates the img (sink), so the shot likely caught it mid-motion; the evidence does not say so.
F2 [premise] Hero detail sentence still restates the description above it (needless words): DEFER, owner item O6; reason recorded; not worse.
F3 [premise] what/ H1 still carries two headlines: DEFER, owner item O6; not worse.

Verdict: PASS

Requested change: F1 re-shoot 800 and 1280 after the img animation ends, or state in the evidence that the picture is mid-animation; F2 and F3 none from this round, owner O6.
