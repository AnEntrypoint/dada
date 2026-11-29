# Rigged creature lessons (gdada-rigged-creatures)

From the Pale Horizon camel and rider, 2026-11-29.

**GR1. Three.js (r160) skinning in your own shader needs `#include <skinning_pars_vertex>` outside `main`.** Without it `getBoneMatrix` does not exist and the body fails to compile while every rigid detail still draws: it looks like a creature that is only eyes and a bell. Read the console before the picture. Hand-writing the bone lookup does not work either: `skinIndex` is an integer attribute here; use the chunks.
**GR2. `SkeletonUtils.clone` keeps the skin working.** Clone the loaded scene per creature; do not share a skeleton between creatures.
**GR3. Palette slots per vertex (a custom `_SLOT` attribute becomes `_slot` in three) plus one material per instance** gives every player their own blanket, scarf and robe from one model. The lighting and fog uniforms stay shared by reference.
**GR4. The ink line must share the skeleton.** A static hull would not follow the pose; a second `SkinnedMesh` bound to the first's skeleton does, with no extra rig.
**GR5. A rider is a child of the mount's body bone**, so it inherits roll and pitch. A rope recomputed each frame from the hand to the halter reads as one thing and costs one cylinder.
**GR6. Rest poses are bone-rotation tables, verified by the model's own stretch test.** A kneel that tore the belly in the test would have shown in the camp scene; the test caught it first.
**GR7. Detail parts bolted to bones keep the sculpt simple** (see 3dada creature lessons CR12) and keep eyes, glints and bells crisp at any resolution.
**GR8. Studio views first.** Side, front three-quarter, back three-quarter, fixed camera, HUD off. Every body-shape and attachment defect was visible there.
**GR9. Count the budget when the model changes.** A mount at 23k triangles and a rider at 8k is about 31k per explorer; the whole world scene without them was about 100k. State the number in the log; verify frame time on a real GPU (not measured in headless software GL).
**GR10. Do not touch the animation system while the model is wrong.** Three passes tuned gait angles on a model whose legs did not connect; none helped. Fix the geometry, then the angles.
**GR11. A fine inner line is a constant-width screen line at a true boundary.** Draw it as `1 - step(fwidth(seam) * widthInPixels, seam)`, with the width tied to the pixel size, and only where the seam value is small. A fixed seam threshold draws fat bands wherever two parts' surfaces nearly coincide (knees, neck segments) and a thin line elsewhere.
**GR12. Two line weights, not one.** The outer silhouette (inverted hull, about 0.035 for a mount, 0.024 for a rider, widened with distance so it keeps its screen weight) and the inner part lines (hairline, within about 140 units) together read as inked cel art; one thick line everywhere reads as a cartoon sticker.
**GR13. A model rebuilt without its seam data renders as a solid ink silhouette.** A GLB built before the `_SEAM` attribute existed has `_seam = 0` everywhere, so the whole body is "boundary". Rebuild every model when a vertex attribute is added.
