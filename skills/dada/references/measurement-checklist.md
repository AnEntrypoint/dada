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

## An instrument's frame declares its scrollbar

A probe that renders the page in an iframe inherits the frame's scrollbar. A page taller than the frame draws a 15px classic track, so `clientWidth` is 15px narrower than the width the probe was asked for, and every figure at that width is taken at the wrong width. The probe's frame now has scrolling off by default, and `--scrollbar` gives a classic desktop track on request.

Witness: round 1 read `clientW` 360 at a requested 375 and 1265 at 1280. With the frame fixed, the same probe reads 375 and 1280, and the phone figures at true width are 251 px picture, caption bottom 645 at 375 (the earlier figures were taken at 360). Evidence: runs/dada-gh-pages-max/evidence-r20b.md.

## A screenshot is taken at the layout width

A headless screenshot of a page taller than its window draws the window's own classic scrollbar, so a 375 px shot has about 360 px of page in it. The shot now passes `--hide-scrollbars`.

Witness: the round 2 shot runs/dada-gh-pages-max/r20b-375.png drew a 15px vertical track at the right edge; the probe at the same width reported `sbH 0` and `clientWidth 375`. Debord (round 2, F2) caught it and the re-shot draws the full width.

## An animated box is measured settled

A box with a running entrance animation reads a different position on each run. The sink animation at 1001 px read `top` 262 in one run and 24 in another, with transform `matrix(1,0,0,1,0,-238.08)`. With `--force-prefers-reduced-motion` the same box reads 262 on every run.

Witness: the 10-width comparison of the collapsed image rules (evidence-r20b.md, "Witness of the collapse") is identical only with the flag. Without it, one width differed by 238 px and the difference was the animation's timing, not the CSS.

## A probe's count says what it counts, and it has a fixture that fails

The contrast preset's `n` is the number of failing elements, not the number checked. A zero from it is a result only if the probe can fail. The fixture for this run injects `#9a9a9a` on `.hero-detail`: the probe reports 2 failures at 2.45:1, so the zero counts mean something.

The same probe reads each element's `backgroundColor` only. The `.hero` background is a `radial-gradient` (style.css:176), which it never samples, so its zeros cover flat backgrounds only. A probe states what it does not read in the evidence file.

Witness: evidence-r20b.md, "Gates" and the fixture line; Cairo round 2, F5.

## A copy edit re-measures the layout it sits in

A sentence that wraps one line more moves everything below it. The detail sentence "…and its walk certificate hold, or reports the run incomplete" wrapped to a third line at 375 and moved the caption from 805 to 829 (void +7 to -17). The fold figure had been measured before the copy edit.

A decline also keeps the state it was measured in. The R19 decline of the 375 void (caption 887) was measured on a three-line summary; after the summary shortened in R20 the caption measured 645, so the decline no longer held. A copy edit reopens every measured decline on that layout.

Witness: the fold table in runs/dada-gh-pages-max/evidence-r20b.md (805 then 829 then 805); evidence-r20.md (the R19 decline and the shortened summary).

## A figure printed on the page is measured at the final state

A number typed into a page is a claim that nothing checks. `what/index.html` said the caption "sits 216px above the fold at 375×812 (caption bottom 596)". No script wrote it, and the measured caption bottom at the final state was 805, 7px inside the fold.

Witness: Debord, round 2, F1. Fixed to "7px inside the fold… caption bottom 805". A printed figure is generated from the probe or re-measured at the final state, and the sentence names the procedure.

## A declaration no value depends on is removed with a witness

Stacked rules that a later rule always overrides change nothing when removed, but they make the cascade unreadable. Round 2 collapsed the hero's `.hero-art img` rules from 24 to 7 and round 3 removed 17 dead picture declarations (15 width and 2 margin rules at 650px and 1000px, overridden by a later rule).

Witness: the computed picture box and image (width, margins, height, edges, overflow, position) are identical at 360, 375, 390, 430, 651, 900, 1001, 1280, 1440 and 1700 before and after, with reduced motion. Evidence: runs/dada-gh-pages-max/evidence-r20b.md (collapse) and evidence-r20c.md (change 9).

## A capture waits for the paint it cites, and it takes the flags the measurement takes

A `--screenshot` capture fires on page load, not on paint. The hero artwork came out blank in two of three 1280 captures under the old path, and in three of eight with a compositor flag added, while the DOM reported the image complete. The old path also ran the page inside the probe's iframe and dropped the reduced-motion flag that the measurements used, so a row caught in its animation read at opacity 0. The capture now loads the site file directly, waits for document complete, every image's decode() and two animation frames, and applies the measurement's flags. Ten of ten captures at 1280 paint the artwork.

Witness: tools/measure.py (shot_cdp); evidence-r21b.md change 1 and evidence-r21c.md change 1; the artwork region of each capture reads dark fraction 0.379 when painted and 0.0 when blank.

Second witness (R25, 2026-12-11): the first Tab-press capture at 651 px was taken right after the page opened, and it showed no CTA. The CTA is painted by its load animation (beat-brief), so the capture waited 5 seconds and the same six Tab presses then showed the focus ring (solid 3px, 5px offset, focus-visible true). The capture waits for the paint it cites.
## A figure cited for a decision is measured in the state it decides

A decision that rests on a printed figure is only as sound as the state the figure was taken in. The 375 picture size was kept on the premise that the 191 px option "pushes the caption below the fold". Measured in the state the decision was made in, 191 px put the caption at 752, inside the 812 fold, with a void of +60. The judged +33 had been measured before the eyebrow triad was removed, and that removal had moved the caption up 27 px. The decision stood on corrected reasons.

Witness: evidence-r21b.md, "Decisions measured this round"; evidence-r21.md, the eyebrow and fold tables.

Second witness (R23, 2026-12-11): Mace's focus-shift objection was first measured under the reduced-motion flag, where the focus-within transform computes to none, so the first read showed no shift. The rerun with motion on read matrix(1.04969, -0.0256538, 0.0256538, 1.04969, -26, 10) and cleared the CTA by 13 px at 651 px. The objection is judged in the state it names.

## A layout change re-measures every figure printed anywhere, not only on its own page

Removing the eyebrow triad moved the home page's 375 caption from 805 to 778, which left the figure typed on what/ ("caption bottom 805, 812 minus 805 = 7px") stale. The change touched one page and the figure was on another. A layout change greps every printed figure that its numbers could move, and re-measures each one at the final state.

Witness: web/what/index.html, the figure changed to 34px and caption bottom 778 in round R21; the grep for the old numbers found it.

## An intrinsic size is read as the spec defines it

Under srcset, an image's naturalWidth is its file width divided by the density the browser chose. A 1536 px file chosen for a 1100 px sizes slot reads as naturalWidth 1100. Round R21 read that 1100 beside a "1536px source" claim and took it for a conflict. The served file (currentSrc) and the file's own width settled it: the 1536 px WebP at 1280 and 1440. A measure of what is served reads currentSrc and the file dimensions, and reads naturalWidth only with the density in mind.

Witness: range/index.html sizes="(max-width:1000px) 89vw, 1100px" over 720w, 1080w and 1536w sources; the probe at 1280 and 1440 reads currentSrc make-break-remake-v2-1536.webp and naturalWidth 1100; the density is 1536 over 1100, 1.396.

## A measurement expression is a function body, so it returns through return

The measuring tool wraps `--expr` as a function body. An expression written as an immediately invoked arrow, with no `return`, gives no output, and every read comes back empty. Round R22 lost a whole sweep to this: twenty layout reads returned nothing until each one began with `return`.

Witness: evidence-r22.md, the candidate table; the first sweep returned empty output at every width and the same expression with `return` in front returned the layout JSON.

## A candidate stylesheet rule is measured where it ships

A candidate written as a rule appended to the end of the stylesheet does not get the cascade the shipped rule gets. Round R22 appended the band rule and read a 358 px picture at 651 px; the same declarations in their shipped position read 363 px. The difference is a column gap the candidate applied (24 px, its own declaration) and the shipped page did not (16 px, from `.hero-content{gap:16px}` at style.css:324, later in the same breakpoint). A declaration that never applies is inert, and a candidate that measures a value the shipped page does not have is a different design.

Witness: evidence-r22b.md, the Cairo finding on the 358 and 363 px widths and the computed column gap; the box diff of the candidate file and the shipped file at 651 px.

## A stock value cited in a decision is read from the browser, not derived from the source

The round R22 evidence derived the band motion distance from the root rules as 8vw + 158 px, which is 230 px at 900 px. That is the desktop value. The band cascade sets `--over` to max(9.3vw, 42px) and `--cross` to 122 px. The computed value in the browser is 182.5 px at 651 px, 196.4 at 800, 205.7 at 900 and 215 at 1000. A figure a decision rests on is read from the rendered page with a probe that resolves the custom property, and the derivation is checked against that read.

Witness: evidence-r22b.md, the Cairo round-2 finding and its measured values; the probe that resolves `--bleed` through a margin declaration.

## A collision probe counts every element that carries text, not only the leaves

A probe that compares the rectangles of leaf elements (no children) skips any text element with a child node, such as a paragraph with a line break. The masthead caption is such a paragraph. The leaf-only probe reported no overlap at 1000 px, and a rectangle check of the caption against the nav links found the caption over "What you get" from 901 to 1080 px in the committed state.

Witness: evidence-r22b.md, the masthead rectangle table (901, 950, 1000, 1001, 1080 px hits; 1100 px clear); the leaf-only probe returned an empty list at 1000 px.

## A focus-order jump is a later target higher on the page and not to its right

The first focus check counted a jump only when a later target was above and to the left of the one before it. On the old tablet order that check read 0, although the caption was focused 124 px after a link lower on the page. The corrected check counts a jump when a later target sits more than 24 px higher and not to the right of the one before it, and it reads 1 at 651, 800 and 900 px on the same order. A focus check runs against a fixture that must fail before it is trusted.

Witness: evidence-r22b.md, the witness paragraph (the caption at y 889 after the "How they connect" link at y 1013, on the 2f38c66 stylesheet, 1 jump at 651, 800 and 900 px).

## A layout that moves artwork beside words is gated on every band width

The motion cross gate catches artwork that passes over a word. A layout that moves the artwork up beside the text is the case it exists for. In round R22 the top-aligned layout passed the gate with a 40 px sink and failed it with the stock 183 to 215 px sink, which crosses the build chip at every band width (cross 2, 1, 2 and 2 in place). A headline spanning both columns failed at every width, because the sink passes over the headline unless the gap below the headline is at least the sink distance.

Witness: evidence-r22.md, the candidate table (cross values per candidate and per sink distance) and evidence-r22b.md, the in-place stock cross.

## A target-size rule later in the file overrides an earlier breakpoint rule of the same specificity

The summary links were set to 44 px in the base rule and then to 24 px in a later rule of the same selector and specificity. A breakpoint override placed earlier in the file loses to the later rule. Round R22 needed the `.hero` prefix on the band override to win. Measure the computed height after an override, and read which rule sets it.

Witness: evidence-r22c.md, the link heights (24 px committed, 44 px after the override) at 651, 900 and 1000 px.

## A before value in an evidence table is measured, or printed as not measured

The round R22 evidence draft printed a before value at 700 px that had not been measured. It was replaced with "not measured" before any seat read the table, and the note says the value is not used in any decision. An evidence table that prints a number the run did not take is a fabrication, whatever the run meant by it.

Witness: evidence-r22.md, the 700 px row and its note; the corrected row in evidence-r22b.md.

## A cascade citation names the rule that wins at the computed value, not the rules whose selectors match

A selector that matches is not a winner. Before a decision cites the rule that overrides a declaration, read the winner from the rendered page: for each property, the last matching declaration in source order (with the media rules that apply) is the one that sets the computed value. A band fix is then written at a specificity above that list, and the list is read again after the fix.

Witness (R23, 2026-12-11): the R23 evidence cited style.css lines 153, 167 and 246 as the rules overriding the band button. The cascade read on the shipped page at 900 px gave a different answer: line 246 is the only winner for border-bottom-width (0px); line 327 wins font-size (13px), background (transparent), border-radius (0) and padding-bottom (8px); line 355 wins font-weight (600) and colour (red-deep); lines 153 and 167 lose on every property they set. The band button (a selector of specificity 0,3,0 in the band block) beat all three. The corrected citation is in evidence-r23.md.

## A range or extreme quoted in evidence is computed from the rows it summarises

A sentence that gives a range ("22 to 53 px") or an extreme ("closest at 801 px") is computed from the table it summarises, not typed from memory. Each bound is a row of the table, the extreme is the minimum over every row, and the sentence is checked against the table before the seats read it.

Witness (R24, 2026-12-11): the R24 evidence said the caption moves "22 to 53 px"; every row of its own table gives 23 px (489 to 512, 551 to 574, 571 to 594, 612 to 635). It also named 801 px as the closest focus gap at 10 px, while the 651 px row gives 8 px. Cairo R24 F1 and F2 caught both; the corrections are in evidence-r24.md.

## A cap that is assumed to bind is measured after it is applied

A layout constraint written to hold a box inside its column is read back from the rendered box after it is applied. A relative cap (max-width: 100%) is not assumed to bind a flex item whose column is wider than its text.

Witness (R24, 2026-12-11): a band button was given max-width: 100% to keep it inside its column. The rendered box stayed at 213 px wide at 651 px, and its right edge reached 243 px, into the focused picture at 219 px. The cap that bound was an absolute 182 px from 651 to 800 px (measured right edge 211 px, no overlap at 651, 700, 760, 790, 800, 801, 820, 900 or 1000 px).

## A flex container's justification does not centre a text run in an anonymous item

A text run inside a flex container with an element sibling becomes an anonymous flex item. That item takes the full content width, so justify-content on the container moves nothing inside it. The position of the run and of its sibling is read from the rendered boxes before a centring rule is kept, and a fix that changes the item's display (block, with text-align) is measured again.

Witness (R25, 2026-12-11): the band button (a flex container with a text run and an arrow element) was given justify-content: center at 800 px and below. The arrow stayed at 181 to 192 px, and the label at 52 to 189 px, so the rule moved nothing. Switching the button to display: block with text-align: center put the arrow at 131 to 143 px, on the second line after "gets" (651 px, measured). The first rule is kept in the log as the inert attempt.

## A state claim is measured in that state

A claim about how a state looks (focused, forced colours, hovered) is measured in that state. A capture taken without the state shows the resting style, and a CSS rule that would apply in the state is not a capture of it.

Witness (R25, 2026-12-11): the R25 evidence said the caption link "keeps its outline" in forced colours. The forced-colours capture was taken with no focus, and it shows the link underlined, with the figcaption span boxed by the forced-colours rule at style.css line 321. The outline appears on :focus-visible only, and no focused forced-colours capture exists. The claim is withdrawn in evidence-r25.md, and the focus outline is recorded as witnessed by the CSS rule only.

## A focus reveal is measured by real key presses, and again after focus leaves

A rule that shows a control while it has focus is measured with key events sent through the page (tools/tab_probe.py sends them over DevTools), not with element.focus(), which can read focus-visible without the key path. The state after focus leaves is measured too: an override that changes the animation's name restarts the animation when the override ends, so the control is hidden again for its whole length.

Witness (R26, 2026-12-11): at 651 px HEAD read opacity 0 at focus with the load animation running (currentTime 0). The first candidate (animation: none while focused) read opacity 1 at focus, and after blur the animation had restarted: opacity 0, currentTime 33 ms (a regression that Mace F1 named and the blur read confirmed). The final rule, opacity: 1 !important, keeps the animation running: focus reads opacity 1, and blur reads opacity 1 with the animation finished at 680 ms.

## A child's computed opacity does not show a hidden parent

A child's computed opacity is its own value. A parent that an animation fades still hides the child, so a reveal on the child reads opacity 1 while nothing is visible. The parent of the focused element is read with its animation state before the rule that reveals it is written.

Witness (R26, 2026-12-11): at 651 px, HEAD's focused summary link read opacity 1 while its parent .hero-summary read opacity 0 (beat40 running at currentTime 0), and the detail link read opacity 1 under .hero-detail at opacity 0 (currentTime 83). The reveal rule that holds the fix is on the parent with :focus-within.

## A selector for a direct child matches nothing when a wrapper sits between

A selector written as parent > child matches nothing when the element is one wrapper deeper. The rule reads as applied and changes no box, so the measurement shows the inert attempt as identical to the page. The parent chain of the element is read before the selector is written.

Witness (R26, 2026-12-11): the first band-placement candidate used .hero .hero-content > .hero-summary. The summary's parent is .hero-type (index.html:40 and :46), so the rule matched nothing and the boxes at 651, 800, 900 and 1000 px were identical to HEAD. The working selector is .hero .hero-type > .hero-summary, and the change to the boxes was measured after it.

## A wait for page animations ends when every one has finished, not when the first is missing

A wait for an animation that stops on a missing animation object (getAnimations()[0] is undefined before the first style pass) ends at once, and the read that follows happens mid-window. The wait ends on every page animation being finished, with a bounded loop.

Witness (R26, 2026-12-11): the first blur wait returned on the missing object and read the call to action at currentTime 0, opacity 0, which looked like a restart on HEAD. The corrected wait read HEAD at opacity 1 with the animation finished at 680 ms, and the candidate at opacity 0 restarted at 33 ms, so the regression was measured on the state it describes.

## A margin's share of a move is measured by removing it

When a rule moves a block and adds a margin, the two shares are measured separately: the same rule without the margin, then with it. A share read from arithmetic on the source (or from a remembered measurement) is not a share.

Witness (R26, 2026-12-11): Cairo's round-2 seat computed the links at 750 to 794 px without the margin. Removing the margin in a scratch copy gave 760 to 804 px (4 px past the 800 px fold); with it, 744 to 788 px. The placement moved the links 46 px (806 to 760) and the margin 16 px; the total is 62 px. The evidence file had written the placement as 62 px, and it is corrected in evidence-r26.md.

## A layout move is judged on every text block in its column, not only on the criterion it targets

A candidate that meets the criterion it was written for can still move the blocks it does not name. Each block in the column is read before and after the move, and a block that leaves the fold or moves more than the criterion allows is an objection, whatever the target criterion says.

Witness (R27, 2026-12-11): five band placements were measured against two conditions (summary inside the fold, void under 60 px at 651, 800 and 900 px). Candidate C met both: the void was 16 px at every width. Its figure rows 1 to 2 pushed the description down 103 px, and the detail box moved to 754 to 828 px at 651 px (partly below the 800 px fold). Candidate E met both conditions with the text column unchanged (detail 650 to 725 px). The check now records every text block's box per candidate.

## A probe that reads a page waits for the page's stylesheet

A keyboard or style probe that fires when the DOM is ready can read a page before its stylesheet has applied. The reading is then the browser's default (no animation, opacity 1), which looks like a fault in the page.

Witness (R27, 2026-12-11): the live Tab reading at 651 px showed animation none, opacity 1, no currentTime, which was unexplained. With the stylesheet held back by 1.5 s, the probe with no wait reproduced it (cssReady false, animation none, opacity 1; 2 of 2 runs). With the wait, the stylesheet applied and the animation ran (currentTime 150 and 67 ms). tools/tab_probe.py now waits for the stylesheet by default and records cssReady; --no-wait-css reproduces the early read.

## A measure applies only to the layout it describes

A gap measured between two boxes is meaningful only where both boxes sit in the layout the measure was written for. Applied outside that band, the same expression returns a number with no meaning.

Witness (R27, 2026-12-11): the void (summary top minus caption bottom) was measured at 1001 px as -111 px, because at 1001 px and above the summary sits in the first column and the figure stays where it is. The band result (26 px at 651 to 1000 px) is the figure printed in the evidence; the 1001 px row is reported as n/a.

## A stylesheet change bumps the version in every page that links it

A cached stylesheet is served for its cache window whatever the page's markup says. Each page that links the stylesheet is bumped together, so no page can keep the old layout under the new markup.

Witness (R27, 2026-12-11): the four pages linking style.css (index, what/, range/, install/) all carried ?v=28. Each was bumped to ?v=29 in the same change. The host sends cache-control max-age=600 for the stylesheet (measured in R26), so an unbumped link would keep the old sheet for up to ten minutes after a deploy.

## Post-edit hook findings on text the change did not touch are measured at HEAD before they block

A design hook that runs on every edited file reports findings on the whole file. A finding about text the edit did not change is checked against the same text at HEAD and against the contrast preset before it is treated as a defect of the change, and no ignore is recorded without that check.

Witness (R27, 2026-12-11): after the version-string edit, the post-edit hook reported 8 low-contrast findings on web/range/index.html and 5 on web/install/index.html. The contrast preset on both pages, at 651 and 1280 px, read fails [] at HEAD and in the working tree. No ignore was persisted; the findings are recorded as pre-existing and not caused by the change.


## A deferral reason is a claim, read back against its cited lines before it is filed

A reason written to defer an objection cites lines and offsets, and those are claims too. Each cited line and offset is read from the file before the reason is filed.

Witness (R28, 2026-12-11): the first DEFERRED reason for a tab-order objection said that at 375 px the figure would move above the text unless the phone stacking were rebuilt. The stylesheet already sets the phone order with CSS order properties (style.css:397: hero-detail 3, hero-summary 4, hero-art 5 at 650 px and below), so the claim was false. The caption link was also quoted at offset 4587, which is the figcaption; the link sits at 4752. A verification seat read both lines and OBJECTed. Both were corrected in the evidence file before the reason stood.


## A detector's contrast finding is checked against rendered text before it is treated as a defect

A static detector reads colours from the source and can report text that never renders. The finding is checked against the rendered page's computed colours before it is acted on or suppressed.

Witness (2026-12-11): the impeccable detector reported eight low-contrast findings on web/range/index.html (for example black text on #0d1322). The rendered page, walked for every text node with computed colour and its nearest opaque background at 1280 and 651 px, has no text in those colours. The only text below 4.5:1 is the red identity chip, "DADA*" at 30 px semibold (20 px on phones), a logotype specimen with a 13 px asterisk at 3.5:1; the wordmark passes the large-text 3:1 and logotypes are exempt. The findings were recorded as source-only and not as defects.


## A reading-order check sweeps every focus stop in DOM order, at every width including the band edges

A single-target focus probe reads one element and cannot show that the stops around it are in order. The sweep records every stop in DOM order and compares each with its position on the page.

Witness (Full run R0, 2026-12-11): the single-target probe read the call to action and the verdict link as correct at 651 px, and never reported the order between the summary links and the verdict link. The sweep (tools/tab_probe.py --sequence) found the inversion at 651 and 900 px: the verdict link (y 589) follows "How they connect" (y 668). At 390 and 1280 px the same sweep shows no stop above its predecessor. The band edges (1000 and 1001 px) are swept too, because the band's layout changes at 1001 px.


## Process findings, Full run R0 to R2 (2026-12-11): measurement

### A capture is evidence only when it postdates the last edit

- Rule: before a seat sees a screenshot, compare its modification time with the newest modification time of the files it shows (ls -l --time-style=+%H:%M:%S). A capture older than an edit is re-taken.
- Witness: the R1 captures (cta-R1-*.png) were taken at 13:48:50; the stray separator was removed at 13:49:35. All four R1 seats (Krug F2, Debord F2, Cairo F1, Mace F2) cited a separator that the DOM did not render (the verdict band holds one anchor). The correction: at 390 and 1280 the stale and current captures were byte-identical (md5), so only the 651 capture was stale.

### Confirm a dark-scheme capture by its pixels

- Rule: a dark launch can change what a probe reports without changing the capture. Confirm the pixels before citing a dark image; otherwise say the state is verified by computed values only.
- Witness: CHROME_ARGS=--force-dark-mode made the probe report the dark scheme (matchMedia dark true, body rgb(16,22,35)), while the screenshot from the same tool was light. No dark screenshot was cited.

### Measure the container, and count the visible copies of moved content at every width

- Rule: measure the container's box, not its first child's. After moving content, count its visible copies at every width.
- Witness: the baseline for the phone cost took the first link's bottom (466) instead of the summary's (518). The candidate's "+104 px on phones" compared a link with a container, and the candidate showed two visible verdict links at 390 px. The applied state shows one at every width (391 to 1280 px, measured).

### In a multi-column band, sort focus stops by column, then by position

- Rule: in a multi-column band, reading order is column-major: the left column top to bottom, then the right. A sort by y alone reports a row offset as an inversion.
- Witness: at 651, 800 and 900 px the stop "checks" (left column, y 688) is followed by "Five outputs" (right column, y 676). Two seats (Debord R2 F1 and F2, Cairo R2 F2) read that as a rise. The columns share a row, and the sequence is column-major at every width.

### Check focus on a real key press, and keep the capture

- Rule: focus is checked by real Tab presses, with a viewport capture at each stop, not by programmatic focus.
- Witness: the R2 check used focus({focusVisible: true}); Mace R2 F1 rejected it as not a key press. tools/tab_probe.py --sequence now takes --shot-stops DIR and saves a PNG after each press. Stop 5 (the CTA) shows the 3 px red outline at 651 and 1280 px, and stop 10 (the verdict link) shows it at 651 and 390 px.

### Check a hover fill against the page in both schemes

- Rule: a hover fill equal to the page background in either scheme hides the control. Check the hover against the page in both schemes, and check the rule order at equal specificity.
- Witness: the CTA hover fill (#101623, style.css line 154) equalled the dark page (#101623), so the hovered pill had 1.00:1 contrast against it (Debord R1 F1; Cairo R1 F2). The fix is a dark hover rule at the end of the file (line 396: fill #f2efe6, text #101623). A dark rule earlier in the file (line 186) would have won at equal specificity, so the fix sits last.


## Measurement findings, queue round R1 and R2 (Polish, lean)

- A figure carried from an earlier round is measured again against the state the round judges. Witness: the 200 to 230 px void under the picture was measured at R22, before the 17% enlargement at R23; three seats judged a figure the page no longer had (Cairo queue-R1 F2, Debord queue-R1 F4, Krug queue-R1 F2). From the DOM at 900 px the space is 26 px.
- A copy change that lengthens or wraps a link runs the Mobile Floor at once. Witness: the detail sentence became a 43 px inline link at 390 px; check_floor reported under44 n=1 at 360, 390 and 430 px; a 44 px box at 1000 px and below restored 12/12.
- A detector ignore is written only after the rendered probe has run in every scheme and width the detector flags. Witness: the range page's ignore was written after a light-scheme probe; the dark-scheme probe then found a real 3.03:1 failure in the DADA span, which is also in HEAD; the ignore was removed.
- A text-presence probe reports each match with its display, visibility and rendered boxes, because the first match can be a hidden copy. Witness: the masthead caption text matched a display:none paragraph and a footer gloss with the same words; a seat read the gloss as the caption (Krug queue-R2 F1), and the 1050 screenshot showed no caption.
- A capture or tab stop is named by its press count and its list index. Witness: stop-06 is the seventh press (list index 6), so a 12-press sequence over 13 focusable targets is not "13 stops" (Debord queue-R2 F2, Cairo queue-R2 F2).


- A measured state is measured again after a merge with upstream work on the same page. Witness: the push was rejected because another session had pushed two commits to the same web files; the rebase applied its description change, so the evidence line "the claim it repeats is unchanged" became false, and the merged summary moved (651 px: 765 to 787; 900 px: 732 to 707). No seat had judged the merged state, so the commit records it as measured and not seated.

## Measurement findings, queue round R3

- The first and last sibling of a wrapping run leads its line when the separator belongs to the item after it. Measure the first glyph of each wrapped line (x and y), not only the line ends. Witness: the dot opens line 2 at x 23 (390 px), x 45 (1001 px) and x 47 (1050 px) on origin/main; hiding the separators removes every leading dot.
- A focus ring is part of the target's extent: outline width plus offset (here 3 px and 5 px, 8 px in all). Compare the ring with the gap to the next target at every width where the target shrinks (24 px at 1001 to 1099 px, 44 px at 651 to 1000). Witness: row pitch 26 px with a 2 px gap before the fix, 32 px after; the Tab capture of Five outputs at 1050 px clears the row below (r3b-tab-1050/stop-07-1050.png).
- A colour the dark scheme does not override keeps its light-scheme value on the dark ground, and the probe must run in the dark scheme on every page, not only the page a change touched. Witness: the what/ labels .graph-fragment b measured 3.03:1 in dark at 390, 651 and 1280 px; round three had run the dark probe on index, install and range but not on what/, and found it only when it did.
- A hook's low-contrast finding is read against the scheme and media it applies in before it is triaged. A print rule sets a white ground in the same block as its dark text, and the dark tokens are paired with that white. Witness: 15 hook findings on range/ and what/ paired #000, #111 and dark tokens with white or the dark ground; the rendered probe is clean on both pages in both schemes, and the hook offers only a file-wide ignore for this rule.
- A merge brings in states no seat judged, so every probe runs on the rebased tree and on the upstream state it came from, to attribute a failure. Witness: after the rebase onto bfc24e8, index.html dark reported 54 failing elements (21, 12 and 21 at 390, 651 and 1280); the same 54 are on origin/main before the round's commit, from the poster legend.
- A gate that probes one named element fails when that element moves. The motion-cross probe reads .hero-art img and errors with "no animation on .hero-art img" once the sculpture moves; the gate then fails at every width on origin/main. Witness: measure.py --preset cross at 390 px on the scratch copy of origin/main (git archive), and cross_gate.py on the same tree.
- A gate probe is re-run after every change to the page it measures, and its failure is read before the page is blamed. Witness: cross_gate failed on origin/main at every width because of the probe's assumption, not the page's layout (see panel-protocol.md, the cross gate finding).

- A capture taken at the first real Tab press can show a page that has not finished arriving. The hero's four elements (hero-description, hero-cta, hero-detail, hero-summary) run a 500 ms entrance that finishes at 2.5 s, so the first forced-colours stop showed no hero text, and stop 07 of the same run showed all of it. Witness: tab_probe --forced-colors --sequence 8 at 390 px, stop-00-390.png against stop-07-390.png, and getAnimations() playState finished at 2500 ms. Read a stop only after every animation on the page reports finished.
- A push gate that starts with git diff --quiet on web and tools refuses a probe change before it runs any measurement. The exit 1 in 0.2 s on the uncommitted tree was that check, not a measurement failure. Commit the probe and the page, then run the gate. Witness: gate exit 1 with an empty stderr before the commit, exit 0 after it (validate_skills, cross_gate total 0 at 375, 390, 900, check_floor 12/12 at 360, 390, 430).
- A figure measured before a rebase onto upstream is measured again after it. The summary dots and row pitch were taken on bfc24e8 (dots at 150,437 and 23,489 at 390; pitch 26 px at 1001) and again on the rebased tree, where the dots are display none and the pitch is 52 px at 390 and 32 px at 1280. Witness: runs/dada-gh-pages-max/evidence-gate-R3.md, the hero table.
