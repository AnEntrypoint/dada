---
name: gdada-find-gaming-theme
description: "GDADA 'Find gaming theme': reads a game's design documents and concept art, ports the design ideas (genre, camera, verbs, mood, setting, platform limits) into a theme brief, and develops a matching, distinctive art theme with checkable rules: pixel for a sidescroller, inked illustration for an isometric life sim, cel-shaded for a first-person interior, line-and-tone for a card game. Outputs THEME.md and theme.json (palette roles, ink, shading, UI, type, motion, sound mood), a one-object test sheet against the nearest rival style, and a new entry in gdada's art-styles list. Use at the start of any game run, when a game has design docs but no look, when concept art must be turned into rules, or when a game's art 'looks like every other game of its genre'."
---

# GDADA: Find gaming theme

A DADA derivative for the one decision every game makes before its first sprite: **what does it look like, and why does that look belong to this game and no other?** Fork of the `gdada` skill; it runs before the Art, Colossus, Place and NPC run types and hands them a style they can check.

Loading this skill means doing the steps. State in the final reply which steps ran, which were skipped, and what the person has and has not seen.

## Contract

1. **Read the design documents first, all of them, then look at the concept art.** Every file under the game's `design/` folder (or the paths the person gave). Concept art is *read* (opened and looked at), then *measured* with `scripts/theme_from_art.py`. A theme chosen without both is a guess; label it so.
2. **Ports, not pastes.** A design idea becomes a theme rule only with its source line: `world-design.md §7 "Illustrated Reality"` → rule T3. Every rule in `THEME.md` carries a source (a doc line, a concept-art measurement, or `assumption`). An unsourced rule is labelled *assumption*, never dropped and never believed.
3. **Concept art outranks the catalog.** If the person supplied art, the theme is the art's measured rules; the catalog only fills gaps. If there is no art, the catalog proposes and the person picks (`AskUserQuestion` with one rendered swatch each, or the nearest cheap equivalent).
4. **The theme is data.** `theme.json` is what the build reads (palette roles, ink weight, shade steps). Code never hard-codes a colour the theme owns; a check proves it.
5. **Distinct on purpose.** A theme passes only if it names at least three *signature devices* a stranger could spot in a screenshot and that the genre's default look does not have (the swap test, below).
6. **Credit.** Commits follow the repository's `CLAUDE.md`.

## Workflow

### F1. Ingest
List `design/`. Read every text file in full; open every image. Write the **Theme Brief** (template: [templates/theme-brief.template.md](templates/theme-brief.template.md)): genre, camera and projection, verbs, mood and tone words (quoted), setting and era, scale of detail (how many pixels a person is tall), platform limits (target frame budget, resolution, input), art references the docs name and the principle each stands for (not the surface), and what the docs say to avoid.

### F2. Classify the game against the catalog
Use [references/theme-catalog.md](references/theme-catalog.md): match **camera + verbs + detail scale + mood** to the nearest 1 to 2 families (e.g. sidescroller + fast verbs + 16 px figures → pixel; iso life-sim + conversation + 3 to 6 px/unit detail → inked illustration). Name the family and the nearest *rival* family; the rival is what the test sheet compares against.

### F3. Measure the art (if any)
`python3 scripts/theme_from_art.py design/*.png --colors 14 --json art-measure.json` prints the palette with shares, ink share, warm share, mean lightness and saturation, edge density. Copy those numbers into `THEME.md` as the *target*; the build is later measured against them with the same script on its own screenshots (`--json build-measure.json`) and the gap is printed. Reading the art by eye adds what the script cannot: line weight, light direction, how shadow is drawn, how the UI frames itself, what is left empty.

### F4. Develop the theme
Write `THEME.md` using this shape: **Name; Pick and why (owner's words); Rules T1..Tn** (each: rule, source, measure, reject); **Signature devices** (3 to 6); **Palette roles** (ink, paper, shade, light, accent, two neighbourhood/zone accents, UI plate, text); **Light** (direction, time of day, how a window glows); **Line** (weight at 1x, how it varies); **Shade** (steps, terminator, texture such as halftone); **Figures** (proportions, silhouette rule); **UI vocabulary** (plate shape, bevel, type, icon style, motion); **Sound mood** (one line); **Reject list**. Then `theme.json` from [templates/theme.template.json](templates/theme.template.json).

### F5. Prove it
- `python3 scripts/check_theme.py theme.json` (palette count, contrast of every text/plate pair ≥ 4.5 : 1, ink darker than every fill, signature devices ≥ 3, every role present). Exits 1 on failure.
- **One-object test sheet:** draw the *same* object (a building, a figure, a button) in the chosen theme and in the rival family, side by side, at 1x and 3x, and show the person (gdada Art rule). Log their pick with their words.
- **Swap test:** replace the theme's palette and line with the genre default; if a stranger still recognises the game from the screenshot, the theme is not carrying identity: strengthen a signature device and repeat once.
- **Silhouette test** for figures: flat one colour, still readable at 1x.

### F6. Hand off
1. Append the style to `gdada/references/art-styles.md` in its four-part shape (rules, measure, reject, used) when it is new; reuse the entry when it is not.
2. Write the pick into the game's `VISION.md` under *World and look*, quoting the person, and into `GDADA-LOG.md` as a Decision Record.
3. Name the next gdada run: pixel games → `gdada-pixel-style` and `gdada-sprite-quality`; 3D → `gdada-3d`; procedural worlds → `gdada-procgen`; sprites/people → gdada **Art**.
4. Re-run F3 on the finished build's screenshots; the printed gap is the theme's grade input.

### Stop test (all must hold, or name the gap)
T-S1 every design document read; T-S2 concept art opened and measured (or `no art supplied` stated); T-S3 `THEME.md` rules each sourced; T-S4 `check_theme.py` exits 0; T-S5 test sheet shown to the person; T-S6 swap test passed; T-S7 style filed in `art-styles.md` and `VISION.md`.

## Worked example, easy: a sidescroller → pixel

Design docs say: "fast 2D platformer, run and jump, 10-minute levels, runs on a phone, chunky and readable". Catalog: **Pixel (hard-edged, low palette)**, rival **cel-shaded**. Rules: 16 to 32 colours in 4 ramps, one pixel scale (figures 24 px tall, 1 art pixel = 3 screen pixels), no anti-aliasing, selective outline, 4-frame run cycle, parallax in three planes. Signature devices (so it is not "every pixel platformer"): the ground's *dither shadow shows the last place you stood*, enemies share one hue the player never wears, the sky changes ramp at each checkpoint. Measures: colours ≤ 32, pair distance between sprites, 1x silhouette read, frame ≤ 16.7 ms. Ports from the `gdada-pixel-style` skill for the build.

## Worked example, from concept art: Commonplace → inked graphic-novel isometric

See [references/case-commonplace.md](references/case-commonplace.md): two concept images and `world-design.md §7` became theme rules T1 to T9 with the measured palette (ink share 31%, warm share 59%) and a build that is measured against it.

## Files

- [references/theme-catalog.md](references/theme-catalog.md): families, fit signals, rules, measures, rejects, palette recipes.
- [references/case-commonplace.md](references/case-commonplace.md): the first run, source lines and measures.
- [templates/theme-brief.template.md](templates/theme-brief.template.md), [templates/theme.template.json](templates/theme.template.json).
- `scripts/theme_from_art.py` (measure art), `scripts/check_theme.py` (gate theme.json). Standard library only.
- [references/lessons.md](references/lessons.md): append one lesson per run.
