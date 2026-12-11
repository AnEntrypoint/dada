# Critic: Provocateur (Debord), round R9 whole, max3 DADA run

Scope: web/ at /data/workspace/dada, rendered state of home, what, range, install at 1280 and 375, and the R9 print PDFs. Read runs/dada-gh-pages-max3/evidence-r9.md first.

## Findings

### 1. Andon (record and shipped state): the disclosed provenance is false, and the judged state is not what is on main
- Location: runs/dada-gh-pages-max3/evidence-r9.md, LIVE STATE DISCLOSURE; web/style.css, desktop sculpture rule.
- Evidence claimed: `.hero .hero-art img{width:77.3%}` was "an unlogged rule ... not in any record". Git says otherwise. `git log -S'width:77.3%'` returns 03a8301 "Restore the judged hero picture width; fix the Install pill's phone padding" (Dec 11). `git show origin/main:web/style.css` carries `hero-art img{width:77.3%}`. The 77.3% rule is logged in history.
- The state this round judges (72%, `margin-left:12%;width:72%`) exists only as an uncommitted working-tree edit (`git diff --stat`: web/style.css, 1 insertion, 2 deletions). origin/main, which is what main ships, has 77.3%. Nothing in the R9 evidence says this.
- Measured on the working tree at 1280 (delay 2500): sculpture box 506.0 to 1139.3 (width 633.2); H1 box right 488.6; gap 17.5 px. Setting 77.3% on the same DOM gives width 679.8 and the same left edge (506.0), so the 72% versus 77.3% difference does not create a collision. The composition claim holds in both states. The record claim does not.
- Demanded change: correct evidence-r9.md to say the 77.3% rule was committed in 03a8301 and is on origin/main, and that the R9 state is uncommitted. Then commit the M53 state to main and push it, or state that the judged page is not the shipped page. Until one of those is done, the claim "M53 is the only state claimed" describes a page that does not exist on the branch.

### 2. Note: the composition holds as a claim, and the disclosure is the strongest part of it
- Measured and seen: at 1280 the H1 and sculpture sit side by side with no shared x-range (H1 glyphs end near 346 px, the box at 488.6; sculpture ink starts near 512). At 375 the sculpture sits centred (box 72 to 303) under the copy. Hero-detail top is 384.2 and hero-summary spans 444.7 to 541.7, inside the 812 fold. The figcaption bottom is 778.5 at 375 and 704.1 at 1280, both inside their folds.
- The caption "ILLUSTRATION, NOT A RUN RECORD" is true of the image, and "READ A REAL CRITIC VERDICT" routes to evidence. I accept this as the anti-spectacle move, not as decoration.
- Taste, not Andon: the layout is now a standard split hero (headline left, picture right, CTA and links beneath). The R7 overlap was productive tension, and this state trades it for a clean two-column hero. The page is closer to a brochure than before. This is a note on taste, and it is not a falsehood.

### 3. Note: the faint plate edge at 1280
- Location: home at 1280, the sculpture figure box (`.hero-art`, `picture` background).
- Measured: at y=262 the pixel at x=380 is (242,238,231) and at x=420 it is (239,235,229), a 3-level step; the plate edge starts at x=400 and runs to y=683. The edge sits inside the description column (57 to 489 px). Body text is not affected, since the plate is paper-toned and the contrast presets are clean. It is a faint seam and a craft note, not a blocker.

### 4. Note: stale open objection in the what page
- Location: web/what/index.html, "ONE OBJECTION, MEASURED: CRITIC EVIDENCE (CAIRO)".
- The box still says "Debord asks that the hero sculpture be labelled decoration" as an argued point. The hero now says "Illustration, not a run record". The box does not say whether the request was met, and the wording differs. Either record the answer or cite the new label.
- Its premise also does not hold on the rendered page: the poster is served from a 1536 px file (`make-break-remake-v2-1536.webp` is 1536 x 1024 on disk) and drawn at 1106.6 px (1280) and 1244.9 px (1440). That is a downscale, not an enlargement. The box is accurate in its numbers, but its "enlarging beyond its data misleads" argument does not apply to what is shown. Mark it resolved or say what remains.
- Unexplained: the measure tool reports naturalWidth 1100 for the 1536 candidate, while the file header says 1536. I did not resolve this. It does not change the verdict.

### 5. Verified true (no action)
- Presets on the working tree: home 1280 and 375, install, what and range at 1280 and 375. ovf 0, under24 [], tinyText [], contrast n 0, dupIds [], imgsNoAlt 0, h1InFold true, cross total 0 at both widths on home.
- Palette full-res integer-mean on the r9 PNGs reproduced exactly (paper, red, dark): home-1280 59.18/2.21/5.42; home-375 65.81/1.35/4.71; range-1280 11.79/0.66/3.83; what-1280 25.59/0.21/70.87; install-1280 11.42/0.18/83.70.
- Print PDFs for index, range, what and install render their first page without overflow. The print sculpture is not overlapped by the H1.
- Not re-measured: install pre bottom at 375 (765.4 claimed) and the 360, 390 and 430 Mobile Floor. Both are claims in the evidence, unverified here.

## Verdict

The composition is a legitimate claim and the R9 measurements reproduce. The record is not: it calls a committed, pushed width "unlogged", and the judged state is not on main. That is a blocking falsehood in the evidence and a broken promise about what ships. Fix item 1 before this round can pass.

OBJECT
