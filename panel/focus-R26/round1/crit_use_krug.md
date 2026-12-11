Anchor used: Krug's five-second test and visible first action, applied to the CTA and summary links at 651-1000 px.
Observed: web/style.css lines 402-403 (both new rules); --fall .68s at 651-1000 (line 22); evidence table rows 651 and 800; caveats 1 and 3. Grep of style.css only; no browser re-measure.

Findings:
F1 [claim] PASS: the focused CTA reads opacity 1 at 375 and 651 (evidence focus table). Tab-key focus is not measured.
F2 [claim] OBJECT: caveat 3 reports opacity 0 after 1.3 s at 375 and 651, but the premise window is 680 ms, and beat-settled runs for --fall .68s with step-end (style.css lines 22, 107). Both cannot hold; the CTA's invisible span for non-focus users is unmeasured.
F3 [claim] PASS: at 651 all three summary links now sit above the 800 px fold (744-788); HEAD had 806-850.
F4 [defect] OBJECT: caveat 1 leaves a 223 px void in column 2 (caption bottom 512, links top 735). The links float away from the picture and CTA.

Verdict: OBJECT (F2, F4).
Requested change: F2: measure the CTA's opacity past 1.3 s and reconcile the window. F4: close the void by placing the summary under the caption, then re-measure at 651.
