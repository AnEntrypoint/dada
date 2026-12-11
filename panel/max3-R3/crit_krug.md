# Critic: Usability (Krug) — max3 R3, whole site

Basis: `runs/dada-gh-pages-max3/evidence-r3.md`, screen rasters `r3-{home,what,range,install}-{1280,375}.png`, print rasters `r3-print-*-p1-1.png`, and source/probe checks noted per finding. Widths judged: 1280x800 and 375x812.

## Five-second test

Home @1280: PASS. Eyebrow "A GRAPHIC DESIGN SKILL FOR AI AGENTS" names what it is before the headline "Critics who push back." can confuse; subcopy "For designers who run agents from a terminal... DADA makes the work, argues it out, revises until checks hold" names the action; pill "Install the skill →" and red "See what your agent gets →" give two obvious next moves. Trunk test (logo/nav covered) still passes on the hero alone.

Home @375: PASS with a note (F5). Same eyebrow, headline, subcopy and "See what your agent gets →" all sit above the fold. But the bottom of the first screen is empty beige: evidence puts the detail/summary wholly below the fold (summary 898-1047 @375), so a scanner's first screen ends in void after "This site's run record ↗".

What @1280/@375: FAIL on first-screen scanning (F1, F6). The visitor meets the repeated headline plus a paragraph, then the graph fragment and the seat-argue meta-block (619-788 @1280, wholly above the fold) before any of the five outputs the page exists to describe.

Range @1280/@375: PASS. "Identity first. Then posters, editorial, interfaces and motion." plus three legible "DADA*" chips (ink/paper/red, identity 588-735 @1280 and 652-777 @375, wholly above the fold) let a first-timer name the thing and the starting point. Tracing one mark end to end works on screen here: wordmark → chips → "The traversal starts there."

Install @1280/@375: PASS on screen. "Bring your own ambition.", "01 Add the skill.", prerequisites spelled out in plain words, and the command visible above the fold at both widths (pre 443-525 @1280, 730-807 @375). Print fails (F2).

## Findings

### F1 — Andon (blocking) — what/ — graph-fragment words invisible on screen
Evidence: both `r3-what-1280.png` (fragment 512-601) and `r3-what-375.png` (626-758) show only empty bordered boxes and red "→ informs →" / "→ basis of →"; the names and words are paper-coloured on paper. Cause verified in source: `.showcase-section{...color:#f2efe6}` inherited into `.graph-fragment{...background:var(--paper)}` with no colour override. The print raster proves the words exist ("EDGES, FELT: RULES Kandinsky → informs → Dondis RULES / RULES Arnheim → basis of → Visual Hierarchy RULES") only because `@media print{.showcase-section *{color:#111!important}}` rescues them. A scanner cannot trace Kandinsky → informs → Dondis on screen, and at 375 this broken fragment is literally the last thing in the first screen.
Demanded change: give `.graph-fragment` an explicit ink colour on screen at both widths and re-shoot both rasters showing "Kandinsky", "Dondis", "Arnheim", "Visual Hierarchy" legible without entering print. If the fragment stays, link its names like the full graph below does.

### F2 — Andon (blocking) — install/ — print command illegible
Evidence: `r3-print-install-index-p1-1.png` shows the black command bar with "npx skills add AnEntrypoint/dada -s dada" in near-black on near-black, unreadable at raster size. Cause verified: print forces `.install-section *{color:#111!important}` while `pre` keeps its dark `#25251f` background (the transparent-background print rule does not list `pre`). The one thing a print reader needs from this page — the exact command to type — is the one thing print destroys. Screen is fine at both widths.
Demanded change: in print, reset `pre` background to transparent/white (or keep paper text on the dark bar) and re-render the install print proof with the command plainly readable.

### F3 — Andon (blocking) — what/ — seat-argue link target does not exist
Evidence: seat-argue links "Debord R1 ↗" and "Shklovsky R1 ↗" to `panel/R1/crit_prov_debord.md` and `panel/R1/crit_prov_shklovsky.md`. Verified live: Debord URL returns 200, Shklovsky URL returns 404; `crit_prov_shklovsky.md` is absent locally and untracked in git, while the Debord file is tracked. A first-timer who trusts the block's one concrete citation path hits a dead end and reads the whole "critic evidence" claim as decoration.
Demanded change: publish the Shklovsky R1 file or remove/repoint that link, then verify every seat-argue and run-excerpt href returns 200 and record the check in the next evidence file.

### F4 — Andon (blocking) — range/ — print order puts Motion before identity
Evidence: `r3-print-range-index-p1-1.png` page 1 leads with the "MOTION, LIVE" specimen and its caption ("Motion: a red plane falls 104px over 2.8s...") directly under the intro; the identity chips the headline promises first ("Identity first.") do not appear on page 1. Cause verified: base `.specimen--motion{order:-1}` with no print reset; only the `@media(min-width:1001px){order:1}` and phone rules fix screen order, print inherits -1. Screen order is correct at both widths, print contradicts the page's own first sentence.
Demanded change: add a print order reset restoring identity → poster → editorial → interface → motion (or DOM order) and re-render the range print proof starting with the three DADA* chips.

### F5 — note — home/ and all pages @375 — phone nav labels lose their meaning
Evidence: `@media(max-width:650px){.nav-long{display:none}}` reduces nav to "What", "Range", "Install →" at 375 on every page. "What" alone does not say what-you-get, and "Range" alone does not say where-it-applies; the pills and hero rescue wayfinding, but Krug's rule is that labels must be self-evident without the hero. Separately, on desktop the current-page label renders merged — "Whatyou get" on what/1280 and "Installthe skill" on install/1280 in the rasters — while linked versions space correctly.
Demanded change: restore meaningful short labels at phone width (e.g. keep the full phrases by tightening masthead spacing, or rename to self-evident words) and fix the current-page span spacing so desktop labels never merge.

### F6 — note — what/ — seat-argue block and graph fragment do not earn their first-screen place
Evidence: above the fold @1280 the visitor gets "ONE OBJECTION, MEASURED: CRITIC EVIDENCE (CAIRO)" followed by insider process prose — "R1 argues on: Debord calls the hero decoration, Shklovsky calls the fix eleven pixels. Caption margins, hover delta and specimen geometry were re-measured for round R2; the final state is re-measured again before this page may finish." Rounds R1/R2 are never defined on the page, one of its two links is dead (F3), and @375 the block (948-1327) is below the fold while the broken fragment (F1) occupies the visible slot instead. Neither block helps a scanner answer "what do I get?"; both spend goodwill on process diary.
Demanded change: move seat-argue below the five outputs (or cut it to one plain outcome sentence: the poster image was stretched, the source was enlarged) and either gloss or demote the graph fragment ("EDGES, FELT:" is unexplained cluster jargon) so the five outputs lead the page.

### F7 — note — home/ @375 — dead space and small load-bearing type
Evidence: `r3-home-375.png` shows roughly the bottom quarter of the first screen empty after the run-record link (detail pushed ≥814 by the 212px margin per evidence), and the single line that answers "what is this?" rides in the 11px letterspaced eyebrow. Both are readable in the raster, so this is polish, not failure — but the void reads as "nothing more here" to a phone scanner.
Demanded change: pull the summary/detail into the first phone screen or fill the space with the "Five outputs · 52 seats arguing from books · Anchor graph" links that are visible @1280 but below the fold @375.

## Verdict

OBJECT — four verified Andons (F1 invisible graph words on screen, F2 illegible print install command, F3 dead Shklovsky link, F4 print range order) must be fixed and re-proved in rasters before this round passes. The home five-second and trunk tests, range screen order, and install screen flow are genuinely strong at both widths; the failures are concentrated where a first-time visitor is asked to trust invisible boxes, a dead citation, and print output.
