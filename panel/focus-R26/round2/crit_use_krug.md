Anchor: Krug's five-second test and first-action visibility.

F1 [claim] PASS: the call to action shows on keyboard focus at 651 and 375 px (opacity 1 at focus, three runs each; opacity 1 after blur at 680 ms). Evidence: "Keyboard witnesses" and "Blur" tables. Its reveal ends at 680 ms of the animation clock, which starts 0.4 to 2 s after navigation ("Animation clock"), so it shows within five seconds. The start delay is harness-specific.

F2 [defect] OBJECT: at 651 px the summary links sit in column 2 under the picture, after a 223 px blank ("The void under the caption"; style.css:403). They are reachable (744 to 788, inside the 800 fold) but detached from the text they summarise. Requested change: close the gap or keep the summary beside the detail.

F3 [defect] PASS: summary and detail show on focus inside them. Parent opacity was 0 at HEAD and is 1 at focus (evidence "Parents at focus, 651 px"; style.css:404).

F4 [premise] PASS: the unmeasured hero items are not animated links. The masthead and figure caption have no animation rule (style.css grep); the build chip is a span (index.html:37).

Verdict: OBJECT on F2 only. Requested change: F2.
