# shadcn in a DADA run

For a UI built from shadcn components (shadcn-svelte, shadcn-vue for Nuxt, shadcn/ui for React, Solid and others). The
design pack is `designpacks/shadcn-tokens.pack.json`; generate its stylesheet with
`python3 skills/dada/scripts/apply_pack.py shadcn-tokens --out src/tokens.css`. The custom-property names are shadcn's own
(`--background`, `--foreground`, `--primary`, `--muted-foreground`, `--border`, `--ring`, `--destructive`), so the
file drops into a project's `components.json` setup without renaming, and the validator has already computed every pair.

## What the two systems agree on

| shadcn rule | DADA anchor it meets | What the run does |
|---|---|---|
| Semantic colours only, never `bg-blue-500` | The palette comes from the topic; meaning never rests on hue alone | Add each topic hue as a named token in the pack (`--topic-basics`), measure it (ΔE ≥ 30 between categories, contrast in both modes), then use the token everywhere |
| Compose existing components first | Deletion review: the best move is often removing a competing system | Before a custom block, list the component that almost fit and why it did not |
| Variants before overrides | Frozen design system in Polish and Extend runs | A colour override on a component is a missing token: add the token, do not override |
| `gap-*`, no `space-x-*`, `size-*`, `truncate` | Mobile Floor: no sideways scroll | Run `check_floor.py`; these rules remove most overflow by construction |
| Forms as `Field` groups | Inclusion seat: labels, errors and order | Every field has a label, a message and a stated format |

## Where shadcn's defaults fail a DADA floor

- **The default button is 36px high.** The Mobile Floor needs 44px. Use `size="lg"` for touch, or set `min-h-11` once in the
  button variant, never per call site.
- **The neutral zinc palette is a house palette.** DADA forbids starting from one. The pack is a floor for contrast and
  structure; replace `primary` and add category hues from the topic before the first screenshot.
- **Overlays (Dialog, Sheet, Popover) stack themselves.** A hand-set `z-index` is how a toast ends up under a sheet; fixed
  layers must never overlap each other or content, measured at 390 x 844 with a touch pointer.
- **Tooltips are hover-only.** Gate hover, and give the same facts a tap path.

## Framework map (the same tokens, a different import)

| Framework | Package | Imports |
|---|---|---|
| Svelte 5 | `shadcn-svelte` (`npx shadcn-svelte@latest add`) | `import * as Dialog from "$lib/components/ui/dialog"`, `<Button>` |
| Vue 3, Nuxt | `shadcn-vue` | `import { Button } from "@/components/ui/button"` |
| React, Next.js | `shadcn/ui` (`npx shadcn@latest add`) | `import { Button } from "@/components/ui/button"` |
| Solid | `solid-ui` | `import { Button } from "~/components/ui/button"` |

All of them read `components.json` and write component source into the project, so the run edits real files and the
panel judges the rendered result, not the registry.

## Moves

1. **R0** on an inherited shadcn UI: list every raw colour, every override, every control under 44px. They are the first
   Frontier candidates.
2. Pick the pack, derive the topic palette, write the tokens, regenerate with `apply_pack.py`, then run
   `validate_designpacks.py`. A token that fails its own pair is fixed in the pack, not in a component.
3. Build screens from components; log each custom block under the component it replaced.
4. Judge it rendered, in both colour modes, at 1280 x 800 and 375 x 812 (Krug, Cairo, Mace as the floor seat).

The game-UI sibling is `gdada-shadcn-ui` in the GDADA repository.
