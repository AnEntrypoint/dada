- Anchor used: Alberto Cairo, *How Charts Lie* — every figure traceable to its source, nothing misleading by selection or omission; a reader must reproduce the number.
- Observed: web/index.html:37-38; evidence-r0.md:22-26; my counts of 52 crit_*.md seats, canon subgraph anchor-graph.md:107-120, and all 16 node-id targets.
- Findings:
  F1 [claim] "52 critics" reproduces only as seats: anchor-graph.md:957-960 says "52 seats, 50 authorities" (Shklovsky, Pater twice); counting distinct authorities gives 50, and the page never defines critic = seat.
  F2 [claim] "12 canon works" reproduces by counting 12 :::canon nodes at anchor-graph.md:108-119, but "12" appears nowhere in that file, and "1 by Black designers" (blackAnth, :115) rests on author identities the graph does not encode.
  F3 [claim] "16 of 52 shown" reproduces exactly: 4 rows × 4 names, 16 node-id links, each resolving to the named authority's line (L327 Wölfflin, L302 Miller, L9 Fletcher).
  F4 [defect] "2 from outside the Western canon" and "2 argue for those the canon leaves out" (index.html:37) are not reproducible from the cited graph: no node is so tagged, :::lens (:297-302) holds six works, and :697-702 also have Escobar/Tanizaki questioning the canon via Walters — the selection rule is omitted.
  F5 [defect] "Seat files on disk: 52" (evidence-r0.md:26) holds only under F1's definition: the directory has 55 entries (README.md, witnesses.md, personas.json + 52 crit_*.md).
- Verdict: OBJECT
- Requested change: F1/F5 print "52 seats (50 authorities)"; F2 print the counting rule or tag the one work in-graph; F4 state the two-and-two selection rule in the legend or drop those counts.
