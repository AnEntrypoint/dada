Anchor used: home first screen (five-second test) and the install command block, checked by the trunk test on /what/.

Observed:
- Home 1280: eyebrow, H1, lede and red CTA are above the fold (r13-home-1280.png).
- Install 1280: the command is visible at y≈345 (r13-install-1280.png).
- /what/ trunk test: site name, section label, current nav state and Install pill present (r13-what-1280.png).
- Range: three DADA chips (y≈608-664) look like buttons; in range/index.html they are spans.

Findings:
F1 [defect] Range chips look clickable but are plain spans (r13-range-1280.png).
F2 [defect] /what/ has no in-content next step in its first fold; jump links sit on the fold edge (y≈795).
F3 [claim] The Cairo callout ("1100 × 733 variant, drawn 1107 px wide") must be decoded before acting (y≈614-765).
F4 [claim] The EDGES teaser ("RULES", "→ informs →") is notation the visitor decodes before "Five outputs".
F5 [claim] Home caption "NOT A RUN RECORD · READ ONE REAL CRITIC VERDICT ↗" (y≈721) uses undefined terms.
F6 [claim] Range prose "the graph ... traversed differently" and "The traversal starts there." are jargon in the first fold.
F7 [defect] Install 375: the command box starts at about x=5 against a 22 px margin; "dada" wraps alone (r13-install-375.png).
F8 [premise] "52 seats" (y≈611) is undefined where read. Evidence marks it overruled; my criterion: a link label is understood before the click.

Verdict: OBJECT

Requested change:
F1: drop the filled-button look or link the chips.
F2: add one content action to /what/'s first fold above the callouts.
F3: move the pixel note out of the fold or cut it to one sentence.
F4: say in one line what the graph is, or drop the RULES notation.
F5: use plain words; mark the external link.
F6: replace the graph and traversal sentences with the plain action.
F7: align the command box to the text margin.
F8: none.