# Critic: Evidence (Cairo, visualization truth) — max3 R3 WHOLE

Basis: runs/dada-gh-pages-max3/evidence-r3.md audited line by line against web/ files, r3-*.png and r3-print-*-p1-1.png rasters, my own PIL BOX 160x100 palette runs, and my own tools/measure.py runs (--delay 2500, --fold 800 unless stated, plus author probe-r2.js repeats) per page at 1280 and 375, and skills/dada/scripts/check_floor.py --web web. Prior R3 seats' findings re-derived independently below; numbers they missed are F5–F9.

## Andon F1 — what/ graph fragment invisible on screen; evidence "contrast n=0" false
Claim: evidence-r3 "presets @1280+375 … contrast n=0" and "settled contrast n=0".
Measured (my contrast preset, per page): what/ n=8 at 1280 and n=8 at 375 — seven fails at 1.0:1, fg rgb(242,239,230) on bg rgb(242,239,230) (graph-fragment, .graph-fragment inherits paper colour onto its own paper background; ratio recomputed 1.00:1), plus .how-to-read at 1.7:1 (rgb(82,82,74) on rgb(21,47,83)). Rasters r3-what-1280.png / r3-what-375.png show empty boxes and only the red arrows. Home, install n=0 both widths; range/ n=1 at 375 (red chip paper on rgb(233,65,39) = 3.48:1, 20px).
Correction: ink colour on .graph-fragment and descendants, ≥4.5:1 for .how-to-read on navy, darken/red-size the 375 red chip; re-run contrast per page (not default home only) to n=0 and restate evidence per page.

## Andon F2 — install command illegible in print proof handed to the panel
Claim: evidence-r3 print reset "judge legibility on r3-print-*-p1-1.png".
Measured: r3-print-install-index-p1-1.png shows the command as dark text on the retained dark bar. My computation: print #111111 on pre background #25251f = 1.23:1 (screen #f2efe6 on #25251f = 13.4:1). Print block style.css:374 forces `.install-section *{color:#111!important}` and never clears the pre background from install.css.
Correction: in @media print give pre a light/transparent ground (or exempt it from the reset); re-render the install print raster.

## Andon F3 — seat-argue evidence link dead, wrong-run citations
Claim: what/ seat-argue block "ONE OBJECTION, MEASURED: CRITIC EVIDENCE (CAIRO)" links Debord R1 / Shklovsky R1.
Measured: `git ls-files panel/R1/` lists exactly 4 files (cairo, arnheim, debord, krug); panel/R1/crit_prov_shklovsky.md does not exist — the Shklovsky link 404s. The quoted matter ("eleven pixels", dx −11px @1280; "hero decoration") is in panel/max3-R1/crit_prov_shklovsky.md F3 and panel/max3-R1/crit_prov_debord.md F1, not the linked prior-run panel/R1 files.
Correction: retarget both links to panel/max3-R1/crit_prov_*.md (or add the files under panel/R1/).

## Andon F4 — print/tablet order puts Motion before Identity against "Identity first."
Claim: range/ headline "Identity first."; evidence geometry identity-first at 1280/375.
Measured: style.css:337 `.specimen--motion{order:-1}` (all widths), identity `order:-1` only ≤650px (line 346), reordering only ≥1001px (line 366). At 651–1000px and in print, motion orders first. r3-print-range-index-p1-1.png p1 shows the Motion specimen under "Specimens, not run records" with no identity specimen on the page. My DOM geometry confirms the scoped screen claims only: identity 588-735 / motion 845-1118 / poster 1170+ @1280 and identity 652-777 / poster 829+ / motion 1652-1913 @375, all exact as printed.
Correction: identity-first in all media including print, or scope the headline.

## Andon F5 (new, missed by other seats) — caption-bottom correction figures are wrong and delay attribution reversed
Claim: evidence-r3 "Caption bottom @1280: 593 at delay 2500 (662 at delay 1200 — font swap)"; "home caption bottom 593@1280 (207px clear)".
Measured (figcaption .hero-art, probe-r2.js and my probe, repeated): settled bottom @1280 is 618 (top 594, height 24) at delay 2500 in every run; clear of fold 800 is 182px, not 207px. The value 593 (top 569) appears transiently at delay 1200 during the sink entrance, mixed with 618 across repeats at the same delay — caption position is animation-phase dependent at 1200. 662 was never reproduced in any run at either delay. @375 bottom 596 at both delays is correct (clear 216px of fold 812).
Correction: restate settled caption bottom @1280 as 618 (182px clear), delete the 662/font-swap sentence or label 593 as the transient entrance value; state the sink-phase dependence at intermediate delays.

## Note F6 (new) — seat-argue and install-pre @1280 figures do not reproduce, conclusions unchanged
Claims: seat-argue 619-788 @1280, 948-1327 @375; install pre 443-525 @1280.
Measured (stable across delays 0/1200/2500): seat-argue 613-788 @1280 (top off by 6) and 948-1316 @375 (bottom off by 11); graph fragment 512-601 / 626-758 exact. Install pre @1280 is 435-517 (both edges off by 8; height 82 exact, transform matrix rotate −1.2deg/translateX −18px exact); @375 pre 730-807 exact.
Correction: re-measure and restate; fold conclusions (wholly above/below) still hold.

## Note F7 (new) — fold clearances of 2px and 5px are presented without the clearance
Claims: home phone "detail+summary wholly below fold … detail top >=814 by margin 212px"; install @375 pre 730-807 "wholly above fold".
Measured: detail marginTop is indeed 212px and detail top is 814, summary 898-1047 exact — but at the 812 fold the detail clears the fold by 2px, not by anything like 212px; install pre clears by 5px (807 vs 812). Separately, r3-install-375.png shows the pre box clipped at the viewport bottom, contradicting the DOM rect, so the handed raster does not prove the claim (basis unstated).
Correction: state fold clearances (2px / 5px) beside the margins, and re-shoot r3-install-375.png at the stated basis.

## Note F8 (new) — "largest image request" bytes claim unscoped; site-wide it is false
Claim: "hero avif largest image request 36,328 B @1280 / 28,996 B @375".
Measured: on home at DPR 1 those files are indeed the currentSrc selections (my probe: v2-720.avif rendered 626px @1280; phone-720.avif @375; file sizes on disk exact). Site-wide @1280 the largest image currentSrc is the range poster, make-break-remake-v2-1536.webp at 1094px rendered (my probe matches evidence's poster line) = 214,718 B on disk, 5.9× the hero figure. Scope and DPR are unstated in the claim.
Correction: scope the sentence to home/@DPR1, or state the site-wide largest request.

## Note F9 (new) — cross transient characterisation imprecise at 375
Claim: cross "transient during sink entrance only".
Measured (my cross runs, both delay bases): totals reproduce exactly, total=1 @1280 and total=1 @375, and the reconciliation with Mace R2 (his 7 at the older state) is plausible. But the @375 violation is the CTA at u=0.425 (mid-fall, visWorst 1.55:1), not entrance-only; @1280 headline violation at u=0, 1.14:1. The totals are right; the "entrance only" gloss is wrong for 375.
Correction: describe the 375 crossing as mid-fall at 42.5% of the sink.

## Verified true (my measurements, for the record)
Palette method reproduces all six evidence figures exactly (PIL BOX 160x100, paper mean>230, red r>150/g<110/b<90, dark mean<80): home-1280 47.3/1.9/4.0, home-375 76.4/0.7/1.4, range-1280 9.9/0.5/1.3, range-375 8.0/0.9/1.5, what-1280 19.0/0.0/64.1, install-1280 10.0/0.1/81.8. style.css 40,550 B, gzip 8,393 B, 767 brace pairs — exact. check_floor.py PASS 12/12 at 360/390/430 (my run). Overflow ovf=0, targets under24=[] tinyText=[], structure dupIds=[] imgsNoAlt=0 on all four pages at 1280+375 (my per-page runs). Sculpture overlap 44px (img left 439, type right 483) exact; hover area delta +62,295 px2 measured vs +62,294 claimed (rounding). Motion: field height 150px at both widths, planeFall translateY(104px) / 2.8s in CSS and caption — exact. Poster currentSrc 1536w at 1094px rendered @1280 — exact. "4 of 20 rows": SKILL.md Step 4 compliance list contains exactly 20 checkboxes (counted), what/ compliance spec shows exactly 4 ☐ items matching its caption. "52 seats": anchor-graph.md:957 states 52 seats / 50 authorities and skills/dada/seats/ contains exactly 52 crit_*.md files. Range geometry @1280/@375 and what/ fragment geometry exact (F6 excepted). Forced-colors selectors exist as claimed (style.css:321, 333), including section :focus-visible; live R3 re-verification still outstanding (evidence cites R2).

## Verdict: OBJECT
Blocking: F1 (graph fragment 1.00:1 on screen; evidence contrast claim false), F2 (install command 1.23:1 in print), F3 (dead Shklovsky R1 link, wrong-run citations), F4 (print/tablet Motion-first against "Identity first."), F5 (evidence caption-bottom figures 593@2500 / 662@1200 false; settled 618, 182px clear). Notes F6–F9 require restated figures (seat/install geometry offsets, 2px/5px fold clearances and mismatching install-375 raster, unscoped largest-request bytes, mid-fall cross gloss at 375).
