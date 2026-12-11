- Anchor used: Install step 01, the command `npx skills add AnEntrypoint/dada -s dada` (install/index.html), and the masthead nav that a phone reader uses to reach it.
- Observed: r14-what-375.png and r14-home-375.png show the nav as "What", "Range", "Install"; the `.nav-long` spans ("you get", ", where it applies", "the skill") are hidden. r14-install-375.png breaks the command across two lines, "-s" then "dada". r14-what-1280.png shows "EDGES, FELT", "RULES", "walk certificate", "Lite mode" and "anchor graph" with no definition. r14-install-1280.png tilts the copy target.
- Findings:
  F1 [defect] At 375 the nav drops its glosses, so "Range" alone does not say "where it applies" and "What" does not say "you get".
  F2 [defect] At 375 the copy target wraps mid-flag ("-s" / "dada"), so a newcomer can read it as two commands.
  F3 [claim] The what page uses "EDGES, FELT", "RULES", "walk certificate", "Lite mode" and "critic seats" without a definition, before the reader has the premise.
  F4 [claim] Critics are named (Kandinsky, Dondis, Arnheim, Debord, Shklovsky, Cairo) as a graph before the page says what a critic argues from.
  F5 [claim] The install command is tilted on desktop, which lowers legibility of the text a reader must copy exactly.
- Verdict: OBJECT
- Requested change:
  F1: keep a visible short gloss at phone width (for example "Range: where it applies") or give each nav link a visible second line.
  F2: set the command block to no-wrap with horizontal scroll at phone width, so the flag stays on its line.
  F3: add one-line definitions for those terms on the what page, or link them to the install glossary.
  F4: add one sentence before the graph that says a critic argues from its own book, then the graph.
  F5: remove the tilt from the command text at all widths, or keep it on the frame only.