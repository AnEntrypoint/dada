# Critic: Inclusion (Mace) — max3 R8 WHOLE

Site: web/ (home, what/, range/, install/) at /data/workspace/dada. Basis: evidence-r8.md read in full; r8-home-{1280,375}.png, r8-what-1280.png, r8-range-1280.png, r8-install-{1280,375}.png and r8-print-{index,what-index}-p1-1.png viewed directly; Cairo R8 seat read (panel/max3-R8/crit_cairo.md OBJECT); my own tools/measure.py re-runs noted below with their file state labelled. Prior seat: panel/max3-R7/crit_mace.md PASS (notes only).

Playwriter: attempted first via gm (playwriter_browsers / browser_tabs), per gm rules. It cannot start in this environment: gate pid 193449 port 9632, debug port 10132 never opens, "browser exited (46) before opening debug port 10132... The user dev cannot run snap applications on this system", tabs: none. Identical failure to R4-R7, re-confirmed this round. All live evidence is from tools/measure.py and the supplied rasters, not Playwriter. Flagged for the gm worker, not a site defect.

Live-file divergence (stated plainly, per brief): the handed captures are the captured state — web/style.css 42,007 B with the desktop sculpture at width:65%. The live file has since moved under the panel: 42,070 B, mtime 2026-12-11 08:36:55, carrying `.hero .hero-art img{width:72%}` (style.css:380) plus an appended `@media(min-width:1001px){.hero .hero-art img{margin-left:12%}}` at the tail. I judge the captures; every live probe below is labelled live-state and is used only to classify divergence, never as capture evidence.

## Cairo R8 OBJECT classified in this lens: transient, not content loss

Cairo's Andon is an evidence falsehood: claimed cross total=1 @1280 at 65% does not reproduce (his 9 repeats: total=10; the rejected 58% copy also total=10), and a correction is owed in evidence-r8. That stands in the Evidence seat. Its site impact in the Inclusion lens is narrower:

- The cross preset drives the sculpture sink at 41 instants (--fall .78s at 1280, style.css:21). Cairo's stable violations sit at u=0-0.525: headline u=0 ratio 1.24 and u=0.025 ratio 1.12, description u=0.175 ratio 1.11, detail u=0.3-0.525 ratio 1.11-1.24 — mid-fall instants, none at the settled end state.
- Viewed directly, r8-home-1280.png settled is legible: headline, description and detail all read against the paper ground; the sculpture crowds the left column's lower rows and its red flag/rule cross the detail baseline zone, but no essential glyph is ink-obscured in the settled frame.
- @375 the separation is clean in both raster (sculpture small, below the CTA, no overlap) and measure (total=1 @375 reproduced by Cairo, cta u=0.425 ratio 1.55, one instant).
- Print is sequential with no cross at all (below).
- Nothing semantic moves: DOM order, text content and AT exposure are untouched by the sink, and prefers-reduced-motion kills the animation outright (style.css:26, animation:none !important), so motion-sensitive readers never see a crossed word.

Classification: NOTE in this lens, not Andon. A sighted low-vision reader loses the hero words against artwork ink for a fraction of a sub-second fall at desktop, then gets them back settled; no essential content is permanently invisible, unreachable or illegible in settled screen, phone, print or AT modes. Demanded fix, carried: separation at desktop must hold through the whole sink, not only at rest — achieved by placement, then proved by a fresh capture and cross re-run. The live margin-left:12% state points that way (my live probe, below), but it is unscored until re-captured. The evidence correction (total=1 @1280 and the 58% rationale) remains owed regardless of this seat's verdict.

## Verification

1. Presets (live-state probes, mine): contrast on what/ — n=0, fails=[] at 1280 and 375, with the b-inclusive selector (tools/measure.py, the R7 discharge, unchanged). Targets on home — under24=[], tinyText=[] at 1280 and 375. Overflow — ovf=0, past=[] at 1280 and 375 on the live margin-shifted file, so the mid-panel calibration did not push content off-canvas. Matches evidence-r8's mechanical line on the points I re-ran; the mobile/check_floor lines are author's, on a state the phone rules in the live diff only tighten (install H1 30px <=650px), and the r8-install-375.png raster shows the full command box in frame.
2. Fragment b: PASS, held. My live computed probe on what/ @1280: both relation words — "→ informs →" and "→ basis of →" — compute rgb(184,50,32) (#b83220) at 13px/700 on rgb(242,239,230) (#f2efe6), the R7 arithmetic 5.20:1, clearing 4.5:1. Viewed in r8-what-1280.png they are legible dark-red on cream, and in r8-print-what-index-p1-1.png legible on the white print ground (5.97:1 per R7 arithmetic, colours unchanged). The words carry the relation in text, not colour alone.
3. Separations: phone clean (above); install fold separation holds in the raster (command pre fully in frame @375, both wrapped lines and border visible), slogan subordination renders as claimed in r8-install-{1280,375}.png (italic display below the terminal qualifier, H1 largest) — separation of hierarchy by size/weight/position, not colour alone. Desktop sculpture/text separation is the one failure, transient-only at the captured state (Cairo section). Nav comma attached in the rasters ("Range, where it applies", home/what/range @1280), unchanged from R6/R7.
4. Print: r8-print-index-p1-1.png viewed — sequential layout, headline/description/sculpture/caption each in its own band, caption legible, no cross possible; r8-print-what-index-p1-1.png viewed — fragment complete with relation words legible, Cairo box whole, Traversal Plan begins on p1. No content lost, cut or reordered on the viewed p1s. The R7 carried print-tail note (range/what p1 stranded tails) strands no content and is not re-measured here; it remains carried, not blocking.
5. Live-state cross (divergence evidence only, NOT scored): `python3 -I tools/measure.py --web web --preset cross --widths 1280 --delay 1200 --fold 800` on the live 42,070 B file returns total=0, violations=[], crossed=0 on headline/description/detail/caption. The margin-left:12% calibration appears to separate the sculpture from the left column through the sink. This does not retroactively score the captured r8 rasters; it demands a re-capture in the next round to score it.

## Findings

- NOTE (non-blocking, demanded): desktop sculpture/text separation fails transiently mid-sink at the captured state (Cairo total=10 @1280, ratios 1.11-1.24 at u=0-0.525 of the .78s fall) while holding settled, at @375, in print, in AT and under reduced-motion. Fix by placement and prove by re-capture; the live margin-left:12% state measures cross total=0 but is post-capture and unscored here.
- NOTE (evidence, carried to the Evidence seat): evidence-r8's cross total=1 @1280 and 58%-rejection rationale are false as printed (Cairo Andon); correction owed. In this lens the falsehood's site impact is the transient note above, not lost content.
- NOTE (non-blocking, carried from R7): print p1 tails strand sheet space on range/what; nothing lost or illegible. Forced-colors remains source-verified only (style.css forced-colors blocks unchanged; no live render claimed — Playwriter cannot start, further below).
- NOTE (tooling, gm worker): Playwriter still cannot start (exit 46, snap restriction, debug port 10132 never opens) — fifth consecutive round; every live-DOM seat is forced onto measure.py. Not a site defect.
- Closed/held: fragment b inside the contrast preset and passing (5.20:1 screen, legible in print); contrast n=0 and targets clean on my re-runs; install slogan subordinated with the command in frame @375; nav comma attached.

No Andon in this lens: at the captured state no essential content is invisible, unreachable or illegible for any reader in settled screen at either width, in print, or via AT/reduced-motion; the desktop crossing is confined to mid-animation instants of a .78s decorative fall and resolves to a legible settled frame. Cairo's evidence Andon stands in his seat and the correction/recapture above is demanded, but it does not convert a transient separation defect into lost content here.

## Verdict

PASS
