# Critic: Inclusion (Holmes) — max3 R8 WHOLE

Basis: runs/dada-gh-pages-max3/evidence-r8.md; viewed fresh r8-{home,what,range,install}-{1280,375}.png and r8-print-{index,what-index,range-index,install-index}-p1-1.png; prior Holmes verdict panel/max3-R7/crit_holmes.md PASS. My own runs this round: contrast and targets presets on all 4 pages at 1280/375, check_floor, <b> and .install-slogan computed-style probes, overflow/structure spot checks, and cross preset — all on a functional reconstruction of the captured state (copy of web/ with the captured 65% sculpture-width rule appended and the later margin rule removed; not byte-identical to the captured file, 42,064 B vs 42,007 B, but inclusion-equivalent in every rule that touches text). Live-file runs are reported separately as divergence (F2) and are not the basis of the verdict.

File-state divergence, measured: web/style.css on disk now is 42,070 B, 798 brace pairs, gzip 8,587 B (sha256 230577c8…), against captured-state evidence of 42,007 B / 796 / 8,584 B. The captured `@media(min-width:1001px){.hero .hero-art img{width:65%}}` rule is absent live; effective live desktop sculpture is 633.2 px wide (72%) with margin-left 105.5 px (12%), x=506.0 at 1280, against captured 571.7 px wide, x=444.5. Author edits landed mid-panel after the r8 capture (captures 08:25, live style.css 08:36). Everything below judges the captured state; F2 covers the live state.

## Measured (my runs, captured reconstruction, delay 2500 unless named)

- Contrast preset, selector including <b>: n=0, fails=[] on index/what/range/install at 1280 and 375 (8/8).
- Fragment <b> probe on what/ at both widths: "→ informs →" / "→ basis of →" compute to rgb(184,50,32) on rgb(242,239,230), 13 px weight 700. Recomputed sRGB ratio: 5.20:1, passes AA normal text (4.5:1), exact to the claimed hundredth.
- Targets preset: under24=[], tinyText=[] on all 4 pages at both widths (8/8).
- check_floor on the captured reconstruction: PASS 12/12 at 360, 390 and 430.
- Install slogan (new in R8, captured and live): computes rgb(212,198,159) on rgb(25,25,21), 17 px italic, text "Bring your own ambition." as a non-H1 <p class="install-slogan"> below the qualifier. Recomputed ratio 10.39:1. Legible in r8-install-1280/375 and in the install print p1.
- Overflow ovf=0 and structure dupIds=[], imgsNoAlt=0 on spot-checked home/install at both widths; install title "DADA: Critics who push back. Install" and single-H1 structure as claimed.
- Separations, settled: at 1280 (delay 2500) the sculpture rect (x 444.5–1016.1) overlaps the text-column rects (right edge 488.6) by ~44 px geometrically, but carries no ink under any word letterform at rest — no cross-preset violations after u=0.525 of the fall (F1), and r8-home-1280 shows no struck-through letters: standfirst, detail line and summary links all read clean against paper, the red shard passes beside "REMAKE", clear of the "five stop conditions" line. At 375 the sculpture sits below the CTA with caption and run-record link separated and legible. Nav comma attached at 1280 on all pages in the rasters; link targets separated by gap and clean under the targets preset.
- Prints viewed fresh: r8-print-index p1 (hero type, then sculpture full-width below it, caption legible — sequential, nothing under ink); r8-print-what p1 (fragment relation words, Cairo box and first row dark on white, legible); r8-print-range p1 (identity chips dark/light/red on white, legible); r8-print-install p1 (tilt removed, command dark on white inside its box, slogan italic legible). No print inclusion defect above note level.

## Findings

### F1 — note (in this lens) — cross failures at 1280 are transient entrance only; settled state is legible. Cairo's evidence OBJECT stands in its own lens and is not overturned here.
Evidence: Cairo R8 OBJECTed the claim "cross total=1 @1280 at 65%" — warm total=10 with fold 800. I reproduce that on the captured reconstruction: fold 800, delay 1200, total=10 twice; without fold total=7 three times (headline u=0 ratio 1.15; description u=0.175 ratio 1.33; detail u=0.3–0.5 ratios 1.15–1.33). I also reproduced Cairo's cold-state anomaly once: my first captured cross run returned total=1 (headline u=0 only), after which runs pinned at 7/10. At 375 total=1 (cta u=0.425) reproduced, as Cairo found.
Site impact in the inclusion lens: the fall duration at 1280 is 780 ms, so every violation sits in roughly the first 0.41 s of the entrance (u ≤ 0.525); no violations occur in the second half of the fall or at rest. The settled raster is the state a reader actually reads, and it is clean (separations above). Under prefers-reduced-motion the fall does not run at all — the cross preset errors "no animation on .hero-art img" with CHROME_ARGS=--force-prefers-reduced-motion — so motion-sensitive users never see a crossing. The words remain in the DOM and in assistive order throughout; nothing is removed, only visually crossed for under half a second during page load.
Severity: note in the inclusion lens — a sub-second entrance obscuration that resolves to full legibility and is exempted by reduced-motion excludes no one from any settled content. This does not rescue the evidence claim: "total=1 @1280" as printed is false on the captured state (Cairo's Andon in the evidence lens stands, and the Trout R7 cross gate is not discharged by these figures). Demanded change: none for inclusion beyond correcting the evidence figures; if the panel treats the cross total itself as a blocking gate, that block belongs to the evidence/Trout seats, not to settled legibility.

### F2 — note — live files diverge from the captured state mid-panel; this PASS does not transfer to them.
Evidence: divergence measured above — live 42,070 B / 798 pairs vs captured 42,007 B / 796; live sculpture 633.2 px at 72% with margin-left 12% (105.5 px, x=506.0) vs captured 571.7 px at 65% (x=444.5). My live cross runs (delay 1200) return total=0 twice, so the author's margin calibration appears to clear even the transient crossing — but there is no raster, geometry or evidence file for the live state, and its larger sculpture (72%) reverses the captured ink reduction other seats judged.
Severity: note against the captured state; blocking against shipping the live state on the back of this verdict. Demanded change: recapture and re-evidence the live configuration (or revert to the captured 65% state) before any PASS is carried forward.

### F3 — note, carried — home @375 first screen still closes on blank paper.
Evidence: r8-home-375 viewed fresh — caption and run-record link end well above the 812 fold, first screen closes on empty paper (evidence-r8 carried geometry, hero-detail top 838.03 @375). Nothing clipped; targets and floor pass on my re-runs. Unchanged from R5–R7; wastes the phone first screen, excludes no one.

### Carried note, unchanged — desktop nav links compute display:block by flex-item blockification.
Evidence: comma attached in all r8 desktop rasters; no inclusion effect (pixels, rectangles and link text all read correctly). No change demanded.

## Judgment (fresh, captured state)

Contrast n=0 on 8/8 with <b> covered (fragment words 5.20:1 computed and recomputed), targets clean 8/8, floor 12/12 at 360/390/430, new install slogan 10.39:1, settled separations clean at both widths, and all four print p1s legible with nothing clipped, unreachable or unreadable. The cross failures Cairo measured are real but confined to the first ~0.4 s of a 780 ms entrance, with the settled state legible in the handed raster and no fall at all under reduced-motion — a note in this lens, while Cairo's evidence OBJECT on the false total=1 claim stands untouched. The live-file divergence (F2) means this verdict covers only the photographed 65% state.

PASS
