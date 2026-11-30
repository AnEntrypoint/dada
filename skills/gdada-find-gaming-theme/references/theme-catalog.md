# Theme catalog (families a game can be matched to)

Used in step F2. Each family gives **fit signals** (what in the design docs points here), **rules** (checkable), **palette recipe**, **measures**, **reject**, and **how to be distinct** inside the family. A family is a starting point; a game's theme adds its own rules and at least three signature devices. Families grow: append a new one with the same five fields when a game needs it, and file the game's own style in `gdada/references/art-styles.md`.

## P1. Pixel sidescroller (the easy example)
**Fit:** 2D side view, run/jump/fight verbs, short levels, phone or web, "chunky", "readable at a glance". Figures 16 to 32 px tall.
**Rules:** 16 to 32 colours in 4 to 6 ramps (3 to 4 tones each); one pixel scale for everything; no anti-aliasing and no rotation of sprites; selective outline (dark tone of the fill) only where a shape meets a same-value ground; 3 parallax planes with the far plane lowest in contrast; one light direction; animation in 4 to 8 frames with anticipation frames larger than the settle.
**Palette recipe:** pick the sky ramp first (it sets mood), then ground, then a player hue no enemy and no background uses.
**Measure:** distinct colours; sprite pair distance; 1x silhouette read; frame time; `scripts/theme_from_art.py` on a screenshot against the target.
**Reject:** mixed pixel sizes, soft gradients, colour-only enemy telegraphs, pure black outlines on everything.
**Distinct by:** a mechanic-linked device (shadow that remembers, a hue reserved for danger, a ramp that changes per checkpoint). Ports: `gdada-pixel-style`, `gdada-sprite-quality`.

## P2. Pixel top-down or isometric RPG
**Fit:** overhead view, exploration, dialogue, 12 to 24 px figures, many tiles.
**Rules:** as P1 plus tile plan (variety score), ground lighting quantised in 6 to 7 steps with ordered dither, three-tone shading and dark outlines on procedural volumes. **Distinct by:** per-region palette and a signature prop family. Ports: `gdada-pixel-style` (steps 1 to 10), `gdada-procgen`.

## C1. Cel-shaded 3D (first-person or third-person)
**Fit:** walkable 3D space, hard light, lamp-lit interiors, a limited-colour target. Rules are in `gdada/references/art-styles.md` #2 and `gdada-3d`.

## I1. Inked illustration, isometric or 3/4 (graphic-novel look)
**Fit:** a simulation or story game about a *place and its people*; docs say "illustrated", "graphic novel", "handcrafted", "expressive outlines"; many buildings and characters on screen; conversation and routine verbs.
**Rules:** a near-black ink line on every object (2 px outer, 1 px inner at 1x; the ink is a warm black, never `#000` against `#fff`); two tones per surface plus a halftone-dot terminator where the shade begins; one low warm light (dusk or golden hour is the default key, night is the showpiece); colour blocking by neighbourhood (each zone gets two accents the other zones do not use); exaggerated rooflines, awnings, signs; hand-painted texture only as flat marks (brick courses, shingles), never noise; UI as paper plates with an ink frame and chamfered corners.
**Palette recipe:** measure the art; ink, a plum shade, a terracotta mid, an orange light, a cream paper; one cool (teal or slate) reserved for water, glass and sky so warm objects pop.
**Measure:** ink share 25 to 35%; warm share ≥ 50%; edge density 0.2 to 0.3; contrast of UI text ≥ 4.5; the swap test.
**Reject:** photoreal lighting, smooth gradients, cartoon-mobile bubbles, an outline whose weight changes at random, a plumbob-style marker (it ties the look to The Sims).
**Distinct by:** halftone shadows, neon and window glow punching through purple dusk, a recurring local motif (a lighthouse on posters, banners, a sign).

## I2. Bright storybook cel, isometric (life sim, cozy)
**Fit:** a cozy or social sim whose reference sheet shows bright cream paper, rounded panels, chibi people and a green world; customisation (body, hair, outfit, expression) is a core promise.
**Rules:** one clean dark-navy outline (about 2.3 px), flat two-tone cel shading (no halftone, no dither), pastel facades with coloured roofs, a gentle daylight-leaning key light (night kept as a showpiece), chibi figures (head 1.3x, big glossy eyes, short body), UI as cream rounded panels with a dark border, slate buttons and a yellow active state, cutaway interiors on a garden backdrop.
**Measure:** `theme_from_art.py` on the sheet and the build: mean lightness about 0.65, saturation about 0.55, warm share about 0.6, edge density about 0.19.
**Reject:** halftone grain, a brown dusk cast over everything, outlines of random weight.
**Distinct by:** the customiser (a `look` command so saves replay), a local motif, per-neighbourhood accents. Compare with I1: I1 is grainy and dusk-lit, I2 is clean and daylight-lit.

## V1. Voxel / low-res 3D
**Fit:** building and destruction verbs, modding, "blocky". Rules: one voxel size, 3 shade steps by face normal, no textures larger than the voxel, an ambient-occlusion approximation baked per vertex.

## T1. Line and tone (engraving, woodcut)
**Fit:** card, puzzle, text-heavy or historical games. Rules: one ink on paper, hatching carries shade, no fills except a single spot colour. Measure: share of paper left empty (≥ 40%).

## B1. Poster / Bass graphic (flat vector)
**Fit:** abstract puzzles, arcades, rhythm. Rules: 4 to 6 flat colours, geometric figures, strong diagonals, no outline or a single uniform one.

## L1. Low-poly 3D (PS1 look)
**Fit:** horror, nostalgia, tiny budgets. Rules: affine texture wobble, vertex snapping, 128 px textures, fog as the draw distance. Reject: modern smooth shadows.

## Matching rule of thumb
camera × detail scale × mood → family. Side view at 24 px → P1. Overhead at 16 px → P2. Interior at 1 m eye height with lamps → C1. A town seen from above with people and shops and "illustrated" in the docs → I1. If two fit, take the one whose *measures are easier to pass on the target platform*, and make the other the rival in the test sheet.
