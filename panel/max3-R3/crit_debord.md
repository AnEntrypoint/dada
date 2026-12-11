# Critic: Provocateur (Debord, Society of the Spectacle) — max3 R3 WHOLE

Judged on rendered state: r3-{home,what,range,install}-{1280,375}.png, r3-print-*-p1-1.png, web/*.html + style.css/install.css, evidence-r3.md re-checked with my own counts.

## Andon F1 — what/ graph-fragment strip is invisible on screen (specimen is not what it says)
Location: web/what/index.html:47 `.graph-fragment`; web/style.css:360 + `.showcase-section{color:#f2efe6}`.
Measured: fragment sets `background:var(--paper)` (#f2efe6 light) and no `color`, inheriting #f2efe6 from the navy section — paper-on-paper, ratio 1.00:1 (my computation). Screenshots r3-what-1280 and r3-what-375 both show only empty bordered boxes and the red `<b>` arrows: "EDGES, FELT", Kandinsky, Dondis, Arnheim, Visual Hierarchy, the four RULES chips and the "the whole graph below ↓" link render at 1.00:1, i.e. 0 legible tokens except "→ informs → / → basis of →". (The edge content itself is true: anchor-graph.md:406 `kandinsky -->|informs| dondis`, :408 `arnheim -->|basis of| vh` — the strip just cannot be read on screen; print is legible only because the print reset forces #111.)
It should be: `color:var(--ink)` on `.graph-fragment` (as `.seat-argue p` already does), giving ≥4.5:1 in light mode. Evidence-r3's "contrast n=0" fails against this block alone.

## Andon F2 — install command illegible in print
Location: web/install/index.html:53 `<pre><code id="install-command">`; print block `.install-section *{color:#111!important}` over install.css `.install-steps pre{background:#25251f}`.
Measured: #111111 on #25251f = 1.23:1 (screen is #f2efe6 on #25251f = 13.4:1). r3-print-install-index-p1-1.png shows a black bar with the command effectively unreadable — the one string the install page exists to deliver cannot be read from the print proof evidence-r3 hands the panel ("judge legibility on r3-print-*-p1-1.png").
It should be: in print, pre gets a light ground or the reset exempts it (background #fff / color #111 kept readable).

## Andon F3 — seat-argue evidence link is dead; citations mix two runs
Location: web/what/index.html:47 seat-argue links.
Measured: `panel/R1/crit_prov_shklovsky.md` does not exist — `git ls-files panel/R1/` lists exactly 4 files (cairo, arnheim, debord, krug), so the Shklovsky ↗ link 404s on main. The quoted content is real but lives elsewhere: "eleven pixels" is panel/max3-R1/crit_prov_shklovsky.md F3 (dx −11px @1280), and Debord's "hero decoration" is panel/max3-R1/crit_prov_debord.md F1, not the linked panel/R1 Debord F4 (a prior run's file). A block headed "ONE OBJECTION, MEASURED: CRITIC EVIDENCE" cites evidence the reader cannot reach, retargeted at the wrong run's R1.
It should be: both links to panel/max3-R1/crit_prov_*.md (or the files added under panel/R1/), and the Cairo/720px→1,100px figure (true: max3-R0 Cairo F4, rendered 1,107px) cited to its actual source.

## Andon F4 — print rendering puts Motion first, contradicting "Identity first."
Location: web/range/index.html:39 headline; style.css `.specimen--motion{order:-1}` (all widths), identity `order:-1` only ≤650px, explicit ordering only ≥1001px.
Measured: screen claims hold at the two measured widths (r3-range-1280/375: identity chips are the first specimen in viewport) — but at 651–1000px and in print (page width falls in that band) motion orders first. r3-print-range-index-p1-1.png page 1 shows the Motion specimen directly under "Specimens, not run records", with no identity specimen on the page at all.
It should be: identity-first ordering in all media (incl. print), or the headline scoped to where it is true.

## Note — claims that checked true (measured)
Home headline "Critics who push back." with triad eyebrow MAKE. QUESTION. GO FURTHER. renders at both widths; caption "Illustration, not a run record" present and honest. Counts verified: 52 crit seat files (54 .md incl. README+witnesses), 12 `:::canon` works, 1 by Black designers (Anthology, line 115), 20 Step-4 compliance rows, 5 outputs listed. Motion caption numbers exact in CSS: field 150px, planeFall translateY(104px), 2.8s. Poster srcset carries 1536w at 1100px slot. style.css 40,550 B / gzip 8,393 B / 767 brace pairs — all three match evidence-r3 exactly. what/ print p1 and home print p1 are legible.

## Note — spectacle residue
Interface specimen is three aria-hidden decorative bars; its caption's "one obvious action kept in the same place" is true only of the masthead pill, not anything inside the specimen. Seat-argue still carries the R2-era sentence "re-measured for round R2; the final state is re-measured again before this page may finish" into the R3 submission — a changelog about the process, not evidence on the page. Masthead current-page labels lose their space on screen ("Whatyou get", "Installthe skill" in r3-what/install-1280).

## Verdict: OBJECT
Blocking: F1 (graph-fragment invisible on screen, 1.00:1 — evidence contrast claim false), F2 (install command illegible in print, 1.23:1), F3 (dead Shklovsky evidence link, wrong-run citations), F4 (print/tablet order puts Motion before Identity against the headline).
