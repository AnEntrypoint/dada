# Evidence R0 (inherited artifact, premortem) — max2 run
Artifact: web/ (home, what/, range/, install/) at HEAD 1b2f3db. Rendered with tools/measure.py (headless Chromium, staged copy).
Screenshots (opened as files; measures below are the checkable form):
- runs/dada-gh-pages-max2/home-1280.png (1280x800 fold), home-375.png (375x812)
- runs/dada-gh-pages-max2/what-1280.png, what-375.png
- runs/dada-gh-pages-max2/range-1280.png, range-375.png
- runs/dada-gh-pages-max2/install-1280.png, install-375.png

## Mechanical baseline (preset all, 1280x800 and 375x800 folds)
- overflow ovf 0 both widths; contrast n=0 fails both; cross total 0 both (6 words, visBad 0 all)
- targets under24 [] both; mobile preset: ovf 0, tiny.n 0, body.n 0, h1InFold true both
- perf 1280: requests 5, kbTransferred 83, cls 0, lcp unmeasured (listed, not a pass); 375: 5 requests, 75kb
- check_floor.py --web web: PASS 12/12 at 360/390/430
- web_lint.py: 0 FAIL; WARN text-under-13px (12 sites, 11px/12px), font-families 4, eyebrow-kickers 1 (home index.html only, lint reads only web/index.html), decorative-numbering 1
- check_links.py: OK 4 pages

## Computed-style facts (probe-home/probe-range/probe-ids, rendered)
- .hero h1 em computed font-family first face = Georgia at 1280/375/1001/1100 (73.7px @1280, 37.6px @375)
- what h1 em and install h1 em also compute to Georgia first face
- --serif (Bodoni Moda) is declared and loaded in the Google Fonts URL on all 4 pages, but every rule that sets var(--serif) is overridden later at equal/higher specificity (.hero h1 em, .section-heading em, .install-invitation h1 em) or targets an h2 that no longer exists (install.css). No rendered element uses Bodoni Moda.
- Home datum (800 fold): caption bottom 726 @1280, 748 @1001, 721 @1100; summary bottoms 726/748/721 (same line, by construction). @375x800 caption bottom 789, summary bottom 560 (summary sits mid-phone, image below it).
- .hero-summary contains 0 links; text "Five outputs \u00b7 52 critic seats \u00b7 Anchor graph" is plain text at 12px mono.
- Range page @1280: docH 1016px, deliverable section 788px, body 110 words. The five kind words are printed twice on the first screen: in the h1 and again as the staggered .range-uses list (38-54px Georgia). No specimen of any kind is shown.
- What page @1280: docH 4083px; ids present: main, what, what-title (artifact rows, graph-art and seat-art have no ids).
- Install page @1280: docH 1363px.

## Premortem charge (R0)
Assume this run ships and is graded down. Panel seats: name the observable failure in the inherited artifact, tagged [defect]/[claim]/[premise]. A pass must still name what was probed.
