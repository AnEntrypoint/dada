---
name: gdada-sprite-quality
description: Use when generated pixel sprites (units, soldiers, tiny figures) look "sloppy" or "C grade" to the owner. A grading rubric, a density budget, and an author-then-critic loop that stops self-congratulation.
---

# Sprite quality loop

Lessons from Tidewatch (3D box models baked to 16 facings):

1. **Look at the owner's actual complaint first at the size players see (1x, game zoom), not the author's 6x preview.** A figure that is fine at 6x can be a blob at 1x; the owner judges at 1x.
2. **Density is a budget.** If the sprite is 14 px tall, no amount of care draws faces, belts or weapon heads. Raise the pixel density first (we upscale small models 2x in the bake step, so 0.5-unit parts become 1 px), then ask authors to spend it on detail. Keep the on-screen size sane.
3. **A rubric beats "make it better".** Write it down (silhouette, anatomy, 3 details per unit, value structure, team colour area on every facing, facing consistency, era truth against concept art, pixel hygiene) and grade A/B/C per unit. Ship only A.
4. **Authors grade themselves too kindly.** After an author stops, a different agent who did not draw it grades every unit from renders (6x and 1x, 8 facings) next to the concept art and returns a defect list per unit; send it back to the author. Two rounds at least.
5. **One file per author, hooked by an `apply(UNITS)` list** so parallel agents never collide; the lead builds the shared bake once and reports honestly what was viewed and what was measured.
6. **Make a contact sheet of the real baked frames (from the final json), not of the intermediate sheet**; crop errors in sheet tools produced misleading previews once.

7. **Scale to the world after the density.** Dense figures grew past the buildings ("units way too large for building scale"). Decide the figure-to-storey ratio when you set the budget (a man is about one storey beside a house) and re-render pixel-aligned, not resampled, to fit.
8. **Thin things vanish.** Weapon shafts 2 px with bright heads; check the canvas edge at facings that point toward or away from the camera.
9. **A global finding is fixed in the shared tool.** A pale team ramp was fixed once in the bake and the renderer, not in three author files.
10. **Say which grades are self-grades.** Authors graded A- to B+ where the critic graded C+; four rounds still ended with self-grades for the best figures and no critic re-grade.
11. **Concept comparison is skipped unless required.** Authors skipped it in rounds 2 to 4; the brief must demand a "what still differs" line per unit.
12. **Battle legibility.** Hairline health bars shown only when hurt or selected, a soft team disc rather than rings, dust and smoke at half opacity, terrain quieter than figures.

Rubric used: see design/SPRITE-RUBRIC.md in the Tidewatch repo.
# Sprite rubric (every unit, every facing)

Graded A/B/C by a critic who has NOT drawn the sprite. A unit ships only at A. Look at facings 0,2,4,6,8,10,12,14 at 6x AND at 1x on green AND beside design/reference concept art.

1. Silhouette: unit kind is identifiable from a black silhouette alone, at 1x, at every facing; weapon/shield/mount extend past the body.
2. Anatomy: head, torso, arms, legs readable as separate shapes (value step between them); hands visible holding the weapon; feet/greaves/boots; no "box with a hat".
3. Equipment detail the era needs: helmet type with face/visor or brim, armour layers (mail/plate/tabard/belt/straps), shield device, weapon head, quiver, canteen, pack, cloak folds. At least 3 distinct details per unit beyond the body.
4. Value structure: at most 3 tones per material + one dark outline, a clear light side (top-left), no 1-pixel speckle, no noisy dithering; large clean colour blocks.
5. Team colour: one big readable area (tabard, shield face, cloak, plume) on EVERY facing, never speckle; faction emblem not required to be legible.
6. Facing consistency: the 16 facings look like the same figure turning (equipment on the same side, no pops, no clipped weapon at canvas edge).
7. Era truth against the concept art: costume/colour palette matches the era sheet; no medieval knight in revolution cut etc.
8. Pixel hygiene: no orphan pixels, no jagged 1px staircases on long weapons where a clean 2px line works, consistent outline.

13. **Dress by role, not by random colour (Commonplace people, 1 Dec 2026).** A police cap and badge, a white coat, a hi-vis vest, an apron and a tie told the player who a person was at 1x; random jacket colours on one body did not. Twelve outfits, nine hairstyles and per-person height, width and hat variation took near-twin pairs from 8% to 4.5% of all pairs.
14. **Measure distinctness with a lab, not a feeling.** `spritelab.js` renders a contact sheet at 3x and at game zoom (walk pose and back view) and prints mean silhouette IoU and near-twin pairs (IoU above 0.9 and mean colour distance under 40). The measure is self-run; an independent critic still has to grade the sheet.
15. **Draw the union once.** Stroke every body part thick in ink, then fill them all; internal lines stay thin. This gives the Style Guide's clean single outline without double lines where parts overlap.
16. **Customisation is a table, not code (Commonplace slice 4).** Put every part list in one module (28 hairstyles, 9 facial hair, 7 eye shapes...) that the creator, the NPC generator and the renderer all read, and draw an **option sheet** (every option of one kind on one body) before trusting it. The sheet caught overlapping rows in the tool itself and showed that two hairstyles (mullet, wavy) were too close to their neighbours; options that cannot be told apart at game zoom are not options.
17. **A 36 px swatch is not a touch target.** The phone check on the new creator flagged 18 colour swatches under 44 px; fix the size in CSS, not by dropping the check.

18. **Cache per look, not per frame.** A person or pet sprite is drawn once per (look, facing, pose) into an offscreen canvas and blitted; this took crowded streets from unusable to playable in software rendering. Key the cache by the look's own fields so a customiser change invalidates only that person.
19. **Small animals follow the same ink rule.** Pets use the shared outline-union and halftone shade, readable at the same zoom as people, with a facing and a motion flag; check a pet sheet next to a person sheet before shipping.
