# Critic: Inclusion (Holmes), R12

- Anchor used: the /what/ page's Cairo callout (new in R12) and the "walk certificate" lede, read as premise-gates for a newcomer, plus the 375 range and install renders.
- Observed: what/index.html 1280 render, callout reads "drawn at 1107 × 440 CSS px ... (DPR 1, measured in round R12). R1 argues on: Debord asks..."; what/index.html source has <span class="node-id">line 327</span> through "line 332" in the seat-art block; what/index.html lede (1280 render) "until its five stop conditions hold and the walk certificate closes"; range 375 render "Specimens, not run records: each performs its kind here."; install 375 render "Already run agents from a terminal? This is the one command."; index.html 375 lede "For designers who run agents from a terminal."
- Findings:
  - F1 [defect] The R12 callout adds "DPR 1" and "round R12" and "R1 argues on" to public copy; a newcomer cannot parse them.
  - F2 [defect] Visible "line 327" to "line 332" labels in the seat-art spans are meaningless to a designer; R12 removed the aria fragments but left the visible ones.
  - F3 [defect] "walk certificate", "anchor graph" and the unkeyed "EDGES, FELT ... RULES Kandinsky -> informs ->" fragment are still on /what/ and were deferred; the page is the premise-gate for newcomers, so the mismatch stays for all of them.
  - F4 [premise] The home lede and eyebrow assume the reader already runs AI agents from a terminal; the install page glosses "terminal" well (375 render), but no line serves a designer who does not run agents.
  - F5 [claim] "performs its kind here" on range 375 is an unglossed phrase that reads as a riddle.
- Verdict: OBJECT
- Requested change:
  - F1: replace with "drawn at 1107 × 440 px on a desktop screen" and drop "DPR" and "round R12" from the public callout.
  - F2: delete the visible "line N" spans or move them to a title attribute.
  - F3: fix now in the same edit rather than deferring; replace "walk certificate" with a plain phrase and gloss "anchor graph" on first use.
  - F4: none; the terminal gate is honest and glossed on install.
  - F5: rewrite as a plain sentence such as "Examples, not run records: each one shows its kind of work."
