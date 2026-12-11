Anchor used: The Society of the Spectacle, Thesis 4.
Observed: style.css:402-403; evidence-r26.md section 1, table, Caveats. Not re-measured; CSS and --fall values read (style.css:21-24, 105, 107).

Findings:
F1 [claim] OBJECT: the keyboard reveal is claimed, but witnessed only by element.focus(), not a Tab press (evidence section 1, "Not measured here").
F2 [premise] OBJECT: "680 ms for its whole length" conflicts with the Caveats, where reads after 1.3 s still show opacity 0. The CSS gives 680 ms (style.css:22, 107), so the late reads are unexplained. The rule's effect does not depend on the window.
F3 [defect] OBJECT: the 223 px void under the caption at 651 px is judged by no one; no working-tree screenshot exists.
F4 [claim] PASS: focused opacity 1, animation none at 375 and 651 px (section 1 table; style.css:402).
F5 [claim] PASS: picture and CTA boxes identical at all widths; summary top (744 to 688 px) inside the 800 px fold at 651 to 1000 px (table).

Verdict: OBJECT (F1, F2, F3).
Requested change: Tab-key witness at 375 and 651 px; correct the 680 ms premise or explain the 1.3 s reads; working-tree screenshots at 651 and 800 px before push.
