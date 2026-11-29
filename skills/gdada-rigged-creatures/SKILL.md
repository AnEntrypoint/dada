---
name: gdada-rigged-creatures
description: "GDADA method for putting real skinned creature and character models (GLB from 3dada-creature-rig) into a Three.js game in the cel-shaded style: loading and cloning skeletons, a skinned cel shader with palette slots per vertex and one material per instance, an inverted-hull ink line that follows the same skeleton, animation by bone rotation, rigid detail parts bolted to bones, rider-on-mount parenting with a lead rope, rest poses as data, triangle and draw-call budgets, and the studio-view and in-motion checks that prove it reads. Use when a game's animals or people are piles of primitives, when legs or limbs look stuck on, or when several explorers need their own colours on one model. From the Pale Horizon (2026-11-29)."
---

# GDADA rigged creatures

The geometry comes from `3dada-creature-rig` (one continuous skinned mesh, measured). This skill is the **game side**: how the model is loaded, shaded in the cel style, animated, judged and budgeted. The owner's rule that started it: "we need to be real 3D models... make sure legs connect, make sense, all body parts". Style rules are `gdada/references/art-styles.md` guide 2 (cel-shaded): flat fills, two tones with a hard terminator, an ink line, flat shadow shapes.

Read [references/lessons.md](references/lessons.md) (GR1 to GR16) and `gdada/references/lessons-index.md`. Cite as `gdada rig GR4`.

## Pipeline

1. **Model first.** Build and measure the GLB (`3dada-creature-rig`). Do not start the shader until the model passes: watertight, one piece, joints buried, no tearing at the game's poses.
2. **Load once, clone per instance.** `GLTFLoader` (vendor `three/addons/loaders/GLTFLoader.js` and the two util files it needs, add an `importmap` entry `three/addons/`), keep the scene, `SkeletonUtils.clone` for each creature. Preload before the scene starts so creation stays synchronous.
3. **Skinned cel material** (`templates/creature.js`). A `ShaderMaterial` on a `SkinnedMesh`: in the vertex shader `#include <skinning_pars_vertex>` outside `main`, and inside `main` the chunks `skinbase_vertex`, `skinning_vertex`, `skinnormal_vertex` around your own `transformed` and `objectNormal` (GR1). Fragment: a `uPal[16]` uniform array indexed by the rounded `_slot` vertex attribute, the shared lighting (`cel()`), the shared haze (`applyFog()`). Stripes and weave are fragment maths on object-space position, keyed to a slot.
4. **One material per instance**, so each player's palette is its own (`uPal` is a fresh array per clone; the lighting uniforms are shared by reference).
5. **Ink lines, two weights** (GR11, GR12): an outer hull, then a hairline at the part boundaries from the model's `_seam` attribute. The hull: a second `SkinnedMesh` on the **same geometry**, bound to the **same skeleton** (`ink.bind(mesh.skeleton, mesh.bindMatrix)`), back faces only, vertices pushed out along the skinned normal by a thickness in object units. It deforms with the body for free.
6. **Animate by bone rotation about the joint.** Rest pose is identity, so `bone.rotation.x` is a swing about the joint. Find the *sign* of forward once (positive x on a bone pointing down moves the foot backward) and write it in a comment. Legs: a swing and a lift term per leg, pacing or trotting phase per side; root bone for the bob; body bone for roll and pitch; neck, head, ears and tail as small sines.
7. **Rest poses are data.** A kneel or sleep pose is a table of bone rotations, tested in the model's stretch check, applied by a `setRest(true)` that also lowers the root.
8. **Bolt on what cannot be sculpted** (eyes, glints, bell, halter, tassels, a scarf with a wave shader) as small meshes added to bones.
9. **Rider on mount.** The rider is its own model, added to the mount's **body bone** with a local offset, so it rolls and pitches with the animal. A lead rope is a stretched cylinder recomputed every frame from the hand bone to the halter.
10. **Budget.** Count triangles per creature (a mount about 23k, a rider about 8k) times creatures on screen, and draw calls (each creature: body, ink, rider, ink, plus bolts). Measure on the target machine; headless software GL is for correctness only.

## Two-entity riders and garments

A cloaked figure is the body GLB plus the cloak GLB, loaded and cloned separately and posed together by bone name (GR14), with the hull's own smooth normals (GR15) and a stated triangle budget (GR16).

## Judge

- `templates/studio-shots.js`: three fixed views (side, front three-quarter, back three-quarter) on plain ground with the HUD hidden, 900 x 620. Do this before any scene shot (GR8).
- Then one **in-motion** shot in the real scene (walking, with a companion in frame) and one at the extreme of each pose.
- Console first: a shader error leaves the details visible and the body invisible, which looks like "only the eyes render" (GR1).

## Does not do

Modelling (use `3dada-creature-rig`), cloth simulation, IK, blend trees, GPU instancing of skinned meshes (clone per creature; add instancing only if a crowd needs it and the budget says so).
