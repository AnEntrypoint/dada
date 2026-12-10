Anchor used: Don't Make Me Think (Steve Krug) — trunk test, five-second test, obvious clickability, no needless choices.
Observed: All mastheads link What/Where/Install; current page is an aria-current span (what/range/install navs). web/style.css:359-361 underlines text nav, gives 44px min-height, bolds current. Install command pre top 719px inside the 844px phone fold (evidence); Copy setup unhidden at web/script.js:3. What excerpt now at line 156, after the five outputs (lines 49-81) and seat-art. My count, seat-art: 55 hrefs, 33 unique targets, 19 duplicated.
Findings:
F1 [defect] Range orphaned — discharged: linked in every masthead, current page marked.
F2 [defect] Command buried behind invitation/Explore — overruled, trade accepted: both still precede it, but the command is visible in-fold without scrolling, so no decoding before acting.
F3 [defect] What buries scanning; duplicate links —excerpt part discharged; seat-art still offers name and "line N" as two underlined links to the same target, forcing a pointless choice.
F4 [defect] Undecodable nav links — discharged: underlined, tall targets, current bold.
Verdict: OBJECT (F3 remainder only)
Requested change: F3 — one link per authority (name or line number, not both). F1, F2, F4: none.
