**Anchor used:** *Don't Make Me Think* (Steve Krug) — five-second test: “What is this? What's next? What's clickable?”

**Observed:** Settled evidence-r12: h1 in fold at 375/1280, but hero action is underlined text-action after 45-word lede (index.html:22); caption has two desktop anchors to one Arnheim file, phone label names no destination (index.html:23); excerpt prints “57px…(settled measure)” basis-free (index.html:36).

**Findings:**
F1 [defect] Checklist1: no filled dominant hero action; competing in-text/masthead links. → Ship M18 only if filled CTA is above fold at 375/1280.
F2 [defect] Checklist3: duplicate desktop caption links, one file; phone label destination-free. → Delete duplicates, don't CSS-hide; sole link names destination plainly.
F3 [defect] Checklist2 partial: `.node-id` underlined only on hover (style.css) — disguised on touch. → Underline at rest.
F4 [premise] M21 h1 *.82→*.9 risks undoing M18: 1280 hero bottom already 803. → Gate on CTA-in-fold at 1280, else scrap.
F5 [premise] M20 whole-box tint may imply box-click; only name links (index.html:37). → Tint non-interactive; link alone underlined.
F6 [claim] Checklist4 fails inherited; M19 below-fold basis fixes. → Print one-line basis, no new competing link.

**Verdict:** OBJECT — inherited fails checklist 1, 3, 4 (2 partial); M17/M19 accepted in direction, M18/M20/M21 only as gated above.

**Requested change:** → per finding.
