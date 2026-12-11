# Measurement checklist (web)

What the measurement seat runs, and what the conductor checks before any number reaches the panel. Every item
names the failure that put it here; the lesson numbers refer to `LESSONS.md` in PrometheusIntelligence/dada-lessons.

## Before the panel sees anything: check the instrument

- **Open every capture you hand to the panel**, on every run, not only the first. A headless browser whose window is
  smaller than the emulated viewport can return a capture tiled 2 x 2 on a later run; five seats judged one
  (shadw-MCP R1). Start the browser with a window at least the size of the largest viewport, and clip the capture.
- **Narrow headless captures lie.** Headless Chrome narrower than about 500 px lays out wide and crops (lesson 35).
  Emulate device metrics (DevTools `Emulation.setDeviceMetricsOverride`) or measure in a real viewport, and label every
  capture with the width it was laid out at.
- **Smooth scrolling moves captures.** A capture taken while `scroll-behavior: smooth` is still animating shows a
  header where it is not (lesson 45: five critics, a collision that did not exist). Disable it, or wait for `scrollY`
  to settle.
- **Every probe has a fixture that must fail.** Run each probe once on a page built to fail it. An inverted filter
  reported 0 undersized targets while 18 px cells sat at a 22 px pitch (shadw-MCP R1).
- **The build log is not the DOM.** A build script reported 40 pads while the DOM held 0 (lesson 45). Count in the
  rendered page.

## The first screen (websites)

- The landing graphic's **full bounding box**, bottom edge included, at 1280 x 800 and 375 x 812; no sideways scroll
  inside it; no tile overflowing (lessons 40-42). Measure the union of everything the hero is made of (headline,
  graphic, legend, call to action), not the graphic's top.
- The **five-second test**: from the first screen alone, name the site, three of its topics and the first action.

## Probes

| Probe | Pass | Why it is here |
|---|---|---|
| Horizontal overflow | `documentElement.scrollWidth - innerWidth == 0` on every page at every width | the most common phone defect |
| Text contrast | every visible text node ≥ 4.5:1 (≥ 3:1 large) against its nearest opaque background; **skip visually-hidden text** | screen-reader-only labels measured against the cell behind them gave 1.96:1 false positives |
| Contrast over images | sample the pixels under the text, not the CSS background | UGC's worst defect, found by a script, not a critic (lesson 43) |
| Target size and spacing (WCAG 2.5.8) | report targets under 24 px **that have another target within 24 px**, centre to centre | the inverted version passed failing targets |
| Focus visibility | after a **real Tab press** (a script `focus()` does not set `:focus-visible` in Chromium), the computed outline is visible against the surface *outside* the element | lesson 34; and a later `.x[attr]` outline at (0,2,0) silently replaced a `:focus-visible` ring (lesson 56) |
| `[hidden]` state | after every interaction, every `[hidden]` element computes `display: none` | an author `display` rule beats the attribute; add `[hidden]{display:none !important}` (lesson 55) |
| Smallest label | the smallest text in any figure, measured at the **narrowest supported viewport** | a figure's labels rendered at 3.5 px on a phone (lesson 50) |
| Data encoding | every grid line, tick, bar and animation extent derived from the data scale, checked against the figure it encodes | a time-driven flood kept growing after the data stopped (lesson 46) |
| Shared datum between breakpoints | any two boxes the layout aligns (caption/summary, baselines) measured equal at a width *between* breakpoints (e.g. 1001px), not only at 1280/1100 | an extrapolated container width hid a possible wrap for two rounds; the 1001px measure was exact only when finally taken |
| Motion cross word list | every visible hero word is scored; a selector matching nothing is itself a finding, and the scored count is printed (`0 of 6 scored words`) | a preset scored five words while a sixth sat unscored under the moving artwork; the evidence then claimed eight |
| Printed figures | every number on the page re-computed from its source after the last edit (Step 2g) | figures drift as later moves land |
| Claims about software | every sentence that states a limit, default or refusal checked against `file:line` | copy written from memory of the code overstated it (lesson 44) |
| Links | every internal link resolves; no page without an inbound link | a flagship page with no inbound link (lesson 52) |
| Page coverage | the measuring script enumerates every page the build wrote (`site/**/*.html`), never a list the conductor typed | LearnC measured 15 of 22 pages for three rounds; the 10.8 px drawing labels were on an unmeasured page and a critic found them |
| Printed commands | every command the page tells a reader to run is the command the build ran, run verbatim on files fetched over HTTP into an empty folder | LearnC printed an Objective-C command without the `-I`/`-L` the build added, then offered downloads that needed two files the page did not link |
| Quoted outputs | every output the prose quotes ("Prints 55", "56 bytes") is checked by the build against the real output as a whole line | a substring check passes "5" against "5.0" and "15" alike |
| Focus on drawn nodes | an SVG link's focus ring is a separate `.frame` rect painted last and outset from the box, measured against the glyphs inside it in every scheme | a stroke on the box was hidden under a same-colour band (1.00:1); after S4 enlarged the glyph, a frame on the box edge touched it (1.08:1 in dark) |
| Deploy config | `vercel.json` (root and site folder), `fluid.json`, root redirect and root-anchored `.vercelignore` exist and agree; the build fails otherwise | three LearnC-run sites shipped without `fluid.json` |
| Palette distinctness | every pair of category hues ΔE (CIE76) ≥ 30; each hue ≥ 3:1 on its background for marks and large text, 4.5:1 for small text; repeated for the dark palette; a CVD simulation still separates hub/other or equivalent by shape | Internet Structure graded A, "colors are just a bit too similar" (Internet Structure run, 2026-11-11) |
| Colour zones | each themed zone (dark hero, tinted category pages, era palette) passes the text-contrast probe on its own ground; the probe reads `color(srgb …)` values that `color-mix()` computes to as 0-1 channels | a probe that read them as 0-255 reported 1.11:1 on cards measuring 6:1 (Internet Structure R5) |
| First interactive payload | bytes transferred before the landing graphic (and any map) is usable, with the largest request named; for a redesign, record the before and after | Developer Map's old site fetched a 16.4 MB overview before its map could draw, and no other probe caught it (Developer Map run, 2026-11-12) |
| Linked figures stay linked | an SVG or figure whose parts are links is not `role="img"` (which makes children presentational); use `role="group"` with `aria-labelledby` title and desc, and check the links appear in the accessibility tree | 88 region and graph links were hidden from screen readers on Developer Map; Internet Structure had the same pattern (Developer Map R1, Holmes) |
| Tab cost of a figure | count real Tab stops through the landing figure; a figure of many links offers its few top-level destinations to Tab and leaves the rest to pointer and screen reader | 89 consecutive stops before the fix, 10 after (Developer Map R1-R2, Mace) |
| Reduced motion and forced colours | animation stops; meaning carried by colour survives `forced-colors: active` | write cells read as read cells in High Contrast (shadw-MCP R1) |

## Reporting

Give the panel one evidence file per round: what was measured, how, when (after which edit), and the raw numbers in a
file beside it. A number measured before the last edit is stale and is re-run, not reported.

## A phone app (Mobile run)

`tools/mobile-measure.mjs` renders the app's web build at iPhone 15 Pro, iPhone SE and Pixel 7 sizes and runs six probes. Run
`--selftest` first: it serves two pages built to fail every probe, and the tool exits non-zero if any probe reports clean.

- **targets**: every link, button, input and role=button element is at least 44 x 44 CSS px. A pressable row that looks big but
  renders 30 px tall fails here, not in the screenshot.
- **text** and **contrast**: nothing under 12 px; 4.5:1 against the nearest opaque background (3:1 for large text). Muted
  grey-on-dark is the usual failure on a dark theme.
- **chrome**: scrolled to the end, the last content row ends above the tab bar. A bar that covers the last card hides the action.
- **overflow**: no sideways scroll; no clipped text.
- **fold**: how far the first screen's content runs against the device height.
- **A web render is not an emulator.** Label every capture. Face ID prompts, secure storage, system fonts and safe-area insets
  are not shown, and a capture must never be described as an iOS or Android emulator when it came from a browser.
- **The contrast probe cannot read a gradient.** It composites `background-color` layers; a `linear-gradient` is a background
  image, so text on a gradient hero reads as the page colour behind it and passes. The first Autheo wallet redesign printed
  `contrast 0 / 474` while a teal chip sat at about 2.5:1 on the green hero, found by eye. Measure text on gradients by
  sampling pixels from the capture (`tools/pixcontrast.py`), or give such text a fixed light colour and say so.

## Fold and motion are separate runs

The settled fold is measured with `CHROME_ARGS=--force-prefers-reduced-motion`. The motion cross preset needs motion on, and it fails with `no animation on .hero-art img` when that flag is set. Run them as two commands, never in one batch.

Witness: a batch that combined both returned that error for every width. The same cross run without the flag returned totals at 375, 390, 900 and 1001.

## Evidence names the commit it measured

Start every evidence file with the commit SHA it measured. A figure taken on one commit is stale on the next commit that changes web/.

Witness: max-R13 to max-R16 cited figures from 6acccc5. ff7bb45 then shrank the hero with no panel round. The per-commit table in runs/dada-gh-pages-max/evidence-r18.md (every web/ commit, both widths) shows the change, and no earlier file said which commit it measured.

## A link's label names its target

`tools/check_links.py` confirms that a blob target exists in the tree. It does not check what the target is. The label has to say what the link opens.

Witness: after the dead-link repoint, three seats (Cairo F2, Krug F1, Debord F1) found "THIS SITE'S RUN RECORD" opening one critic's verdict. It is now "PANEL R16 VERDICT".

## Push gates run on the committed tree

Gate a push on what it sends. A gate that measures the working tree can pass while the pushed commit lacks the fix.

Witness: the first push ran its gate on a working tree that held an uncommitted CTA fix, and pushed d0c9f88 without that fix. The gate that now guards pushes runs `git diff --quiet -- web tools` first, then the validator, then `python3 tools/cross_gate.py --widths 375,390,900`. On the committed f97d18f it passes in 5.6 s. On the pre-change tree bdb54cb it exits 1 with totals 1, 2 and 1 at 375, 390 and 900. The fixture failing is what shows the gate measures something.


## A derived column states its formula
A report column that does not name its formula is read as the wrong one. max-R19 printed "void below caption" as 207 px and the panel could not reproduce it from the table. The value was fold height minus caption bottom (800 - 593), while the next column to the right was hero bottom minus caption bottom (713 - 593 = 120). Witness: runs/dada-gh-pages-max/evidence-r19.md, "Void formula (Cairo F1)". Write the subtraction in the header or the evidence file.

## A floor rule on a shared selector overrides the component's own padding
The Mobile Floor rule `.masthead nav a{padding-block:6px}` matched the Install pill, which is also a nav link. The pill's own `padding:12px` lost, and a 6 px vertical padding in an outlined box was measured at 375 (web/style.css line 331). The fix is a higher-specificity rule on the component, `.masthead nav .pill`. Witness: the computed padding of a.pill at 375 was 6px before the fix and 12px after, with the box still 44px tall. Read the computed value after every floor edit, not only the source.

## Measure a page with its own stylesheet loaded
`measure.py --web web/what` served the what/ page from a root that has no ../style.css, so the page rendered as browser defaults (h1 32 px, h2 24 px, body 16 px). A 1.50 ratio was reported from that. Measured with `--web web --page what/index.html` (the stylesheet resolves), the same page gave h1 73.7 px, h2 18 px, body 15 px, a 1.20 ratio. Witness: runs/dada-gh-pages-max/evidence-r19.md, round b section. Check computed style values against the source rule before any finding is declined on them.

## A rendered pair is measured in both colour schemes, with every media spelling rewritten

A rule inside `@media (prefers-color-scheme: dark)` does not render in a light browser, so a flagged pair in such a rule is measured as rendered in both schemes. To simulate the dark scheme, rewrite every spelling of the condition (spaced and unspaced, and in `and` clauses), then measure the minimum text contrast over every text element.

Witness (R20, live 14f9a00): the first dark simulation rewrote only the spaced form and reported the hero CTA at 3.03:1. Three unspaced rules at style.css lines 320, 329 and 356 had not been applied. With every spelling rewritten, the minimum is 6.39:1 at 375 and 1280, and the contrast preset reports 0 fails in both schemes. The false failure was in the simulation, not the page. Evidence: runs/dada-gh-pages-max/evidence-r20.md, "Correction on the way".
