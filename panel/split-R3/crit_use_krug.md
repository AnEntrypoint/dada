Anchor used: Don't Make Me Think (Steve Krug) — trunk test, five-second test, obvious clickability, no needless choices.
Observed: All mastheads link What/Where/Install, current page an aria-current span; my measure at 390px: nav heights [44,44,44], web/style.css:359-361 underline/bold-current intact. Install <pre> top measured 726px (inside 844px fold), Copy setup unhidden. What seat-art: measured a.node-id 0, span.node-id 16, span text-decoration none (web/style.css:385); name links carry aria-label including graph line.
Findings:
F1 [defect] Range orphaned — discharged: linked in every masthead, current marked.
F2 [defect] Command behind invitation/Explore — overruled, trade accepted: both still precede it, but command at 726px is visible in-fold without scrolling or decoding first.
F3 [defect] Duplicate name/line links — discharged (adapted): line refs now plain non-underlined text, one clickable per authority; no pointless choice.
F4 [defect] Undecodable nav links — discharged: underlined text nav, 44px targets, bold current.
Verdict: PASS
Requested change: F1 none; F2 none; F3 none; F4 none.
