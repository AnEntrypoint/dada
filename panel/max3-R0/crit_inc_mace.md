# Critic: Inclusion (Mace) (crit_inc_mace) — max3 R0 premortem WHOLE

Anchor used: *The Principles of Universal Design* (Ronald Mace et al.) — Principle 2, Flexibility in Use; Principle 4, Perceptible Information (perceive and operate in every mode); Principle 5, Tolerance for Error; Principles 6–7, Low Physical Effort, Size and Space.

Named check — focus visibility: `tools/measure.py` (staged copy) focused controls at 1280/375 on all four pages (harness `focus()` computing `:focus-visible`; no physical Tab in the instrument). Most compute `solid 3px`: `rgb(184,50,32)` offset 5px on paper (5.2–5.4:1), showcase `rgb(255,212,156)` (12.78:1 on `#081831`), install `rgb(231,206,148)` (11.46:1).

F1 [defect] Forced colours unhandled and unmeasured.
- Anchor: Principles 2, 4 — redundant coding in every mode.
- Observed: 0 `@media (forced-colors` blocks in `web/style.css`/`web/install.css`; no forced-colours run in evidence. Range `mark-chip--ink/--paper/--red` carry identical text “DADA*”, differing only by background — that differentiation collapses when backgrounds are forced (graph-bar labels survive).
- Requested change: add `forced-colors:active` (chips/bars: `CanvasText` border/label; focus: `Highlight` outline), measure in that mode, print the result.

F2 [defect] Footer focus marginal on its dark slab.
- Anchor: Principles 4, 5.
- Observed: all pages/widths, footer “DADA*”/“Source” compute `solid 3px rgb(184,50,32)` offset 5px over `#0a101d–#080d17` = 3.18–3.25:1 adjacent — barely over the 3:1 non-text floor.
- Requested change: `footer :focus-visible{outline-color:#ff6a4d}` (6.87:1 on `#080d17`; already dark-scheme focus colour).

F3 [premise] Target size/spacing (WCAG 2.5.8 duty): evidence figure is scoped.
- Anchor: Principles 5–7.
- Observed: evidence `targets under24=[]`; standalone controls measured 44–48px. Inline paragraph links measure 15–20px: home “five stop conditions” 137×20, what/ “What it requires of each” 203×15 at 1280, legend names 17px, Arnheim/Krug/Cairo 20px — all `inline` in `<p>`, the inline exception, not standalone failures.
- Requested change: state that exception beside `[]`; at 375 give legend/excerpt links ≥24px line-height/padding-block.

F4 [premise] Small text/reduced motion: checked, passes.
- Anchor: Principles 2, 4.
- Observed: computed visible text <13px = 0 everywhere at both widths (evidence `tinyText=[]`), despite 11–12px source sizes; reduced-motion sets `animation:none!important`.
- Requested change: none; keep measuring computed values.

VERDICT: OBJECT
Andon pulled: yes — F1, F2 block sign-off.