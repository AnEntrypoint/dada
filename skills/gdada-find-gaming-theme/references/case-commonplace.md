# Case: Commonplace (first run, 30 Nov 2026)

Sources read: `design/master-prompt.md` (§1 to §27), `design/world-design.md` (§1 to §18), two concept images (`Commonplace_ A Living World Simulation.png` interior cutaway, `Commonplace_ Maplewood City Life.png` town view).

**Brief.** Life/social simulation; isometric hybrid (`world-design §10`); verbs: talk, flirt, hang out, discuss work, ask for help, walk, enter buildings; mood: "expressive, atmospheric, whimsical, slightly surreal, lived-in" (`§18`); "Illustrated Reality: a living illustrated graphic novel" (`§7`); "immediately distinguishable from The Sims" (`§7`); "distinct neighbourhood palettes" and "illustrated UI elements" (`master §14`); night "particularly atmospheric" (`§8`).

**Family.** I1 inked illustration; rival: cel-shaded flat (the Borderlands default).

**Measured art (theme_from_art.py, 14 colours, 197k samples):** ink share 0.306, warm share 0.588, mean lightness 0.353, mean saturation 0.487, edge density 0.234. Roles: ink `#050202`, shade `#4e3041` (plum), mid `#bb4d24` (terracotta), light `#e09e4d` (amber), paper `#fbdcb2` (cream), rose `#ab554c`, cool `#5b6378` (slate). Read by eye: a 2 px ink line with variable hand weight, halftone dots in the shadow of the sky and walls, window light as hard amber shapes, UI as cream plates with chamfered black frames, a hand-lettered ink logotype, a lighthouse poster repeated on a wall, a banner and a lamp-post flag.

**Rules ported.**
| Rule | Source |
|---|---|
| T1 ink outline on every object, 2 px outer / 1 px inner | both images; `§7 "expressive outlines"` |
| T2 one low warm key light from upper left at dusk | both images; `§8 "warm windows, illuminated storefronts"` |
| T3 two tones per surface and a halftone-dot terminator | images (sky, walls); `§7 "graphic shadows"` |
| T4 each neighbourhood has two accents the others lack | `master §14 "distinct neighborhood palettes"` |
| T5 exaggerated rooflines, awnings, signs, a clock tower | `§8 "exaggerated rooflines… storefronts"` |
| T6 characters are silhouettes with one signature shape (hair, jacket) | `§9 "strong silhouettes… individuals"` |
| T7 UI is cream paper plates with a chamfered ink frame and icon chips | images; `master §14` |
| T8 cutaway interiors: roof and near walls removed | interior image; `§10 "Interior View"` |
| T9 no plumbob marker; attention is shown by speech-bubble icons only | `§7 "distinguishable from The Sims"`; concept art shows bubbles |

**Signature devices (≥ 3):** halftone dusk shadows; neon and window glow through plum dusk; chamfered cream plates with an ink frame; the lighthouse motif; bubble icons as the only marker.

**Build check.** `scripts/theme_from_art.py` on a screenshot of the prototype against the targets above; the printed gap is in the commonplace repo's `prototype/THEME.md`.
