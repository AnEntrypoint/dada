# Critic: Inclusion (Mace), R13

- Anchor used: the install page's command-first reflow at 375 (runs/dada-gh-pages-max3/r13-install-375.png), and the global focus rule at web/style.css line 2.

- Observed:
  - style.css line 2: `a:focus-visible,button:focus-visible{outline:3px solid var(--red-deep);outline-offset:5px}`. The forced-colours focus override covers only `.showcase-section` and `.install-section`.
  - evidence-r13.md: "Focus-ring captures per tab stop (Mace F1) and spacing between adjacent phone targets (Mace F2): DEFERRED". Its "targets under24 []" line does not name the masthead links.
  - r13-install-375.png: command block first, prerequisites after; no focus state captured.
  - r13-forced-home-1280.png: "push back." renders black but stays italic and larger; the pill and "OPEN SOURCE EDITION" keep their borders.
  - r13-home-375.png: "Five outputs" and "52 seats" are 44 px boxes with about a 16 px gap.
  - r13-what-375.png and r13-range-375.png: the current page is bold, the others underlined.
  - r13-what-375.png: masthead "What" and "Range" are text links about 16 to 20 px tall, about 60 px apart centre to centre (visual estimate).

- Findings:
  - F1 [defect]: No Tab-press focus capture exists for any R13 page, so the named focus-visibility check cannot pass.
  - F2 [defect]: Forced-colours focus is overridden only on the showcase and install sections; home, what and range fall back to UA forced colours, which nobody captured.
  - F3 [claim]: Forced-colours home keeps its emphasis without colour (italic, size, borders), so colour is not the only channel.
  - F4 [claim]: The masthead "What"/"Range" pair at 375 passes the 2.5.8 spacing exception by estimate: the 24 px circles do not reach the neighbour.
  - F5 [defect]: That F4 pair is not measured; "under24 []" does not name it, so the spacing result rests on geometry alone.
  - F6 [claim]: The current page is marked by weight at 375, a second channel beside colour.

- Verdict: OBJECT

- Requested change:
  - F1: capture a focus ring after a real Tab press at each stop on home, /what/, /range/ and /install/, at 1280 and 375, and under forced colours.
  - F2: add a forced-colours focus rule for the home, what and range sections, or capture that the UA rule shows.
  - F3: none.
  - F4: none.
  - F5: measure the gap between the masthead "What" and "Range" links at 375, and record the result in the evidence file.
  - F6: none.
