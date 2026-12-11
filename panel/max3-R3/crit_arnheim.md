# Critic: Formalist (Arnheim, visual force/balance) — max3 R3 WHOLE

Basis: `runs/dada-gh-pages-max3/evidence-r3.md` (delay 2500, palette PIL BOX 160x100), `r3-{home,what,range,install}-{1280,375}.png`, `r3-print-{index,what-index,range-index,install-index}-p1-1.png`, `web/style.css` + `web/install.css`.

## Andon F1 — what/ — inverted weight: empty fragment over a heavier evidence block, red arrows thrust at nothing
Location: `r3-what-1280.png` (fragment 512-601, seat-argue 619-788), `r3-what-375.png` (fragment 626-758, seat-argue 948-1327), `web/what/index.html:47`, `web/style.css:310,360,371`.
Saw: on the navy field (palette what-1280: dark 64.1%, red 0.0%, paper 19.0%) a paper strip (`.graph-fragment`, `background:var(--paper)`, no `color`, inheriting #f2efe6 from `.showcase-section`) carries four empty bordered boxes and two small red arrows — `→ informs →`, `→ basis of →` — pointing between invisible words. Directly below, the same paper rectangle with the same 3px red left border (`.seat-argue`, 619-788 @1280, wholly above fold) repeats the motif at greater text weight. The intended hierarchy (graph first, evidence second) is inverted in rendered weight: the meta-block is the legible mass, the graph is a void. At 375 the void is the last thing in the first screen and seat-argue drops below fold, so the inversion is also a displacement. A directed force (red arrows, left border) with no object it acts on is not tension, it is a hole. Corroborates the other seats' Andon (paper-on-paper, 1.00:1) as a composition failure, not only a contrast one.
Demanded change: set ink colour on `.graph-fragment` so Kandinsky/Dondis/Arnheim/Visual Hierarchy render, and demote or move seat-argue below the five outputs so the graph strip — once legible — outweighs the block that cites it. Re-shoot what/ at 1280 and 375 with words visible.

## Andon F2 — range/ print — specimen ranking inverted: Motion monumental, Identity absent
Location: `r3-print-range-index-p1-1.png`; `web/style.css:337` `.specimen--motion{order:-1}`, identity `order:-1` only ≤650px, order restored only ≥1001px.
Saw: on screen the ranking the headline promises holds at both widths — identity 588-735 @1280 and 652-777 @375, wholly above fold before poster and motion. In print, page 1 puts the Motion specimen directly under "Specimens, not run records": a 150px-tall empty field containing one small red bar, followed by a large blank lower half-page. The smallest-weight specimen (palette range-1280: red 0.5%) is given the largest field and the first position, while the ink/paper/red chip triad that should anchor the page does not appear on page 1 at all. Visual weight and stated rank ("Identity first.") point in opposite directions in the print medium.
Demanded change: identity-first order in all media including print (print order reset to identity → poster → editorial → interface → motion), and re-render the range print proof with the DADA* chips on page 1.

## Andon F3 — install/ print — tilt becomes collision: the command bar overprints the copy below it
Location: `r3-print-install-index-p1-1.png`; `web/style.css:341` `.install-steps pre{transform:rotate(-1.2deg) translateX(-18px); box-shadow:10px 12px 0 rgba(0,0,0,.35)}`, print reset `.install-section *{color:#111!important}` over `install.css` `pre{background:#25251f}`.
Saw: on screen the tilt works — @1280 (pre 443-525) the -1.2deg bar slants against the orthogonal step column and its offset shadow gives a single directed thrust. In print the same bar renders as a solid black slab, its shadow a grey block, overlapping the first lines of the paragraph beneath it, with the command unreadable inside it. The one element designed to break the grid instead breaks the text it sits on. Corroborates the other seats' Andon (≈1.23:1) in formal terms: force without legible counterform.
Demanded change: in print, remove transform/shadow and give `pre` a light ground (or exempt it from the universal reset) so the command reads plain; re-render the install print raster.

## Note F4 — home hero @1280 — balance holds; the 44px overlap is productive tension, narrowly
Location: `r3-home-1280.png`; evidence: sculpture overlap into type column 44px (img left 439, type right 483), caption bottom 593.
Saw: left column and right sculpture counterpoise correctly. `Critics who` in upright black roman is static weight; `push back.` in red italic (`.hero h1 em`, 0.8em, red) shears down-left and is answered across the frame by the sculpture's red RE (bottom-left of the stack) and the red plane triangles. The 44px overlap lets the sculpture's lower red triangle intrude under "they do not." and over the summary rule — the one place the two masses touch. It reads as intended pressure, not encroachment, because the intrusion is at the foot of the stack where the words have already ended. Red discipline is quantitative here: home-1280 paper 47.3% / red 1.9% / dark 4.0%, red confined to `push back.`, the CTA and RE/plane.
Demanded change: none blocking at desktop. Guard the overlap in any future resize: if the triangle climbs into the body copy it becomes collision (see F3).

## Note F5 — home hero @375 — phone sculpture at 56% loses its forces; balance collapses to a centred stamp over a void
Location: `r3-home-375.png`; `web/style.css:367` `.hero-art picture{width:56%}` @≤650px; evidence: caption bottom 596 @375, 216px clear to fold, palette home-375 paper 76.4% / red 0.7% / dark 1.4%.
Saw: centred below the copy at ~56% width, the stack shrinks to a small emblem. Cream MAKE on cream paper nearly merges with the ground; only black BREAK and red REMAKE carry weight, so the pyramid that anchors the desktop hero is truncated in value as well as size. Paper grain and torn edges vanish. Below the caption the first screen ends in empty paper (detail/summary wholly below fold, summary 898-1047). The directed tensions of F4 — overlap, counter-thrust — are all absent: symmetric, static, stranded.
Demanded change: restore scale on phone (let the sculpture bleed wider than 56%, accepting a tighter caption) or admit the phone hero is a logo, not the sculpture. Not blocking alone — the type column still carries the first screen — but it must not be claimed as the same composition.

## Note F6 — range/ on screen — ranking legible at both widths
Location: `r3-range-1280.png` (identity 588-735), `r3-range-375.png` (identity 652-777, poster 829+, motion last).
Saw: the three DADA* chips advance ink → paper → red left to right, ending on the saturated chip at the right — a small left-to-right thrust that matches "The traversal starts there." Identity is first, wholly above fold, at both widths. This passes; the failure is confined to print (F2).

## Note F7 — tape-diagonal sculpture thrust redraw (known DEFERRED) — deferral still holds at desktop, does not cover phone
Location: `r3-home-1280.png`, `r3-print-index-p1-1.png` (home print p1: sculpture large, centred); sculpture asset MAKE (cream) / BREAK (black, tape strip) / REMAKE (red RE).
Saw: the tape strip crosses BREAK diagonally toward the lower right and is clearly visible at desktop and in print, where it is the stack's only diagonal counter to three horizontal bands. It reads more as repair/mending than thrust — its right end stops bluntly on the A — but the hero's balance (F4) does not depend on it: the 44px overlap, the red RE weight and the two opposing red plane triangles already supply the directed forces. On phone (F5) the tape is invisible at 56%, but that is a scale loss, not a repaint loss; a thrust redraw at the same small size would still vanish.
Judgement: the deferral holds and does not block. Keep it deferred for a new painted asset; do not let the deferral excuse F5, whose first fix is size/bleed, not repaint.

## Note F8 — corroborated in passing: dead evidence link ends the seat-argue block without resolution
Location: `web/what/index.html:47` seat-argue links to `panel/R1/crit_prov_shklovsky.md`.
Saw: `panel/R1/` contains cairo, arnheim, debord, krug only — no `crit_prov_shklovsky.md` (it lives under `panel/max3-R1/`). Formally, the block's only outgoing thrusts are its two closing links ("Debord R1 ↗ Shklovsky R1 ↗"); one terminates nowhere and the other points at a prior run's file. A citation block whose exit vector dead-ends reads as decoration. Corroborates Debord/Krug/Holmes F3.
Demanded change: repoint both links to `panel/max3-R1/crit_prov_*.md` (or publish the files under `panel/R1/`).

## Verdict: OBJECT
