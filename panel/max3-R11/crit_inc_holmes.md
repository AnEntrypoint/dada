- Anchor used: the phone home page (web/index.html at 375 px, r11-home-375.png) and the what page's source-graph nodes (web/what/index.html). Exclusion is a mismatch: a phone reader or screen-reader user with a gap is the same gap for everyone.

- Observed: at 375 px the nav shows "What" and "Range" only (nav-long is clip-path hidden). 26 aria-label values on what/ end in "(graph line N)". Checklist rows on what/ carry a bare "☐" in an unhidden span. what/ uses "walk certificate", "anchor graph" and "freeze" with no gloss (r11-what-1280.png). install/ glosses terminal, Node.js and npx inline; range/ glosses "graph" and "moves".

- Findings:
  - F1 [defect] what/index.html: 26 aria-labels read "(graph line 29)" and similar, a source line number, not a name, to a screen-reader user.
  - F2 [defect] index.html at 375: visible "What" and "Range" carry no qualifier; the accessible name keeps "where it applies", so sighted phone users lose what Range covers.
  - F3 [defect] what/index.html: "walk certificate", "anchor graph" and "freeze" are unglossed on the page a newcomer reads first.
  - F4 [claim] index.html lede and "52 seats" use "critic seats" before any gloss; the lede's first sentence now answers part of it.
  - F5 [defect] what/index.html Compliance Check: the "☐" spans are not aria-hidden, so each row starts with a ballot-box read-out.
  - F6 [claim] at 375, hero-detail and hero-summary stay at opacity 0 until the sink ends (evidence, Cross 375); prefers-reduced-motion (style.css line 26) shows them at once.
  - F7 [premise] the evidence measures motion, contrast and targets; no screen-reader pass was run on the R11 edits, so the aria findings rest on markup alone.

- Verdict: OBJECT

- Requested change:
  - F1: drop "(graph line N)" from the aria-labels; keep author and title.
  - F2: give the 375 nav a short visible qualifier rather than hiding it.
  - F3: one-line gloss at first use of each term on what/.
  - F4: none.
  - F5: aria-hidden="true" on each "☐" span.
  - F6: none.
  - F7: run a screen-reader pass on the R11 pages before a later seat relies on the aria claims.
