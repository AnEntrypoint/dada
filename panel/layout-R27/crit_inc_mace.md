Anchor used: The Principles of Universal Design, principles 4 (perceptible information) and 7 (size and space).

F1 [claim] PASS: void is 26 px at 651, 800, 900 and 1000 px. Evidence: evidence-r27.md, final figures table, void column.
F2 [claim] PASS: summary links end at 709, 699 and 682 px at 651, 800 and 900 px, inside the 800 px fold. Evidence: evidence-r27.md, final figures table.
F3 [premise] OBJECT: evidence-r27.md calls real Tab presses "not needed" because DOM order is unchanged. Focus visibility depends on position, so the premise is wrong. Cured by F4.
F4 [defect] PASS: tools/tab_probe.py (--height 800, 14 presses, 651 and 800 px) focuses "Five outputs" with focus-visible true, link opacity 1, parent opacity 1 (style.css:404).
F5 [defect] PASS: tools/measure.py --forced-colors at 651 and 800 px: links underlined, legible, in fold (scratchpad r27-forced-651.png, r27-forced-800.png).
F6 [claim] PASS: link boxes 44 px tall (style.css:44), so WCAG 2.5.8 size holds; unchanged in R27.
F7 [claim] PASS: link boxes start at 665 px (651) and 655 px (800); evidence's 656 and 646 are the summary box, so the 26 px void holds.

Verdict: PASS.
Requested change: correct F3 in evidence-r27.md. No CSS change.
