# Lessons: find gaming theme (append one per run)

**T1 (Commonplace, 30 Nov 2026). A measured gap beats a felt match.** Reading the concept art felt like "close enough"; `theme_from_art.py` on the build's screenshot said warm share 0.758 against 0.588 and edge density 0.075 against 0.234, and the independent critic scored it 5/10 and named the same two things. Rule: print the gap table in THEME.md before showing the build, and list each gap as an open item, never as a pass.

**T2. Measure the whole artefact and the part separately.** An interior screenshot (large flat planes) dragged edge density down; the town-only screenshot read 0.103. State which frame each number is from.

**T3. A checker's pairs name what carries text.** The first `check_theme.py` failed terracotta on ink at 3.95 : 1; that pair carries shapes, not text. Text pairs need 4.5 : 1, graphic pairs 3 : 1 (WCAG 1.4.11); pairs are overridable in `theme.json`.

**T4. Ban the genre's tell.** The concept art carried a Sims-style plumbob while the docs demanded "distinguishable from The Sims"; the theme dropped it (rule T9) and used bubble icons. Read the docs against the art, not only the art.

**T5. A bundler is a style risk.** `String.replace` treats `$$` as an escape; the build's money readouts lost their `$`. Use function replacements when inlining source.

**T6. Cool is a budget.** A dusk-lit warm scene collapses to brown; reserve one cool (teal/slate) for water, glass, roofs and asphalt and check warm share against the art.

**T7 (Commonplace v2, 30 Nov 2026). A second reference sheet can overrule the first.** The owner supplied a Style Guide sheet mid-project ("make art look more like this pic"). It was brighter and cleaner than the dusk concept art (mean lightness 0.655 against 0.353). Rule: put the new sheet in `design/`, measure it, version the theme (v1 kept, v2 supersedes by rule number), log the owner's words, and re-run the gap table. Do not blend the two sheets silently. A sheet may also carry a marker the docs forbid (the sheet's plumbob against "distinguishable from The Sims"): adopt the look, keep the doc's rule, and say so.

**T8 (Commonplace v3, 1 Dec 2026). Owner direction can be about content, not only look.** After the look was set, the owner's next notes were "people sprites and city generation need lots of fixing". A theme is not finished when the palette is: the sprite rubric and the generator's density decide whether the theme reads. Hand the theme to `gdada-sprite-quality` and `gdada-procgen` and log which of their rules each fix came from.

**T9 (Commonplace slice 4, 1 Dec 2026). A theme includes how much of it the player may change.** The owner called the first customiser "much better" and asked for far more options and a larger menu in the same breath as career and romance. Treat the creator's option lists as part of the theme data (one file the renderer, the generator and the UI share) and gate them with an option sheet, a phone-floor check and a distinctness measure, not only with a palette check.

