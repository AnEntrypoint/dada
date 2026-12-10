# Evidence split-R1 (WHOLE, after M24 multi-page split) — four pages

Procedures: tools/measure.py staged copies per page (--page), folds settled
(reduced motion), cross/contrast/overflow/state presets, check_floor.py per
page, tools/check_links.py recursive, tools/web_lint.py. Screenshots:
runs/dada-gh-pages-split/home-1280.png, what-1280.png, install-390.png.

## Structure
- web/index.html — hero only (+ masthead/footer). First screen byte-identical
  geometry to the completed single-page run: img bottom 708, caption=summary=728
  @1280 (750@1001, 723@1100), caption 779@375 (33px above fold). Cross total:0
  (six scored words) @1280/375.
- web/what/index.html — former #what (artifacts, excerpt, graph-art, seat-art).
- web/range/index.html — former #range. web/install/index.html — former #install
  (+ script.js copy buttons; state hidden:0).
- Subpage titles promoted h2->h1 (artifact/step h3->h2) with verbatim-mirrored
  CSS selectors appended in style.css, so rendering is unchanged: floor PASS
  12/12 per subpage at 360/390/430 (only failure pre-fix was h1InFold).
- Masthead/footer on every page; nav What-you-get -> what/, pill -> install/,
  wordmark -> home. Per-page canonical/og:title/title/description.

## Measures per page (final state)
- overflow past [] at 390/1280 on what/range/install (home checked in prior run).
- contrast n=0 at 390/1280 on what/range/install; home n=0.
- check_floor PASS 12/12: home + what + range + install.
- check_links OK: 4 pages (graph #L surnames, blob paths, in-page anchors,
  og assets, local relative links all resolve).
- web_lint exit 0 (WARNs advisory: font families, eyebrow, numbering on home;
  lint scopes index.html only).
- Dark scheme (pre-split, same CSS): contrast n=0 under --force-dark-mode.

## Known deltas vs single page
- Home page now ends after hero+footer (no below-fold sections on home).
- Section URLs are directories: /what/ /range/ /install/ (GH Pages + Vercel cleanUrls).
- In-page #what/#install anchors replaced by page links (check_links verified).
