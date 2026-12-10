# Music for a game mod (scores, a site, a cue engine)

Read with "Music" in [SKILL.md](../SKILL.md) and [music.md](music.md) (the table, the motif, the long form, the render rules). This is the next step
for a **mod**: a soundtrack that plays by cue inside someone else's game, with a site to listen to it. First run: 18 tracks for three Minecraft mods,
[minecraft-mod-music](https://github.com/SolutionsAsService/minecraft-mod-music) (live at minecraft-mod-music.shadw.app); the full process and
formats are in [shadw-modding `docs/MUSIC.md`](https://github.com/SolutionsAsService/shadw-modding/blob/main/docs/MUSIC.md). The person's grade on it: "this music has been good".

## Process (each step has a measurement)
1. **Table first**, six cues per mode: day, night, shrine, underground, boss, special (second boss or high ground). No two rows share key, mode and lead instrument; metres differ on purpose (a waltz, a 5-beat labyrinth, a galloping 6); names come from the mod's lore. Bosses 100-140 bpm, the rest 56-92.
2. **Write scores** in `gdmusic` JSON (`tools/music`): meta, tempo, meter, key, mode, seed (the id), motif in scale degrees, layers by role (lead, double, pad, bass, arp, comp, perc, sparkle, gliss), phrases as `degree:beats` with `|` bars, progs as chord bars, sections with per-layer levels, `xform` and `rit`/`dyn`. Every bar adds up to the meter; chords and melody bars match. Form intro, A, B, C, A2, coda; 1:30-3:10.
3. **Render and measure**: 44.1 kHz stereo OGG in 8192-frame chunks, about -19 LUFS, decoded peak under -1 dBFS, loop seam under 1.5, length 60-240 s. A cache keyed by score and engine hash makes a rebuild render only what changed.
4. **Site** generated from the scores (`tools/build.py`), committed, deployed static: a page per mode and per track, a spectrogram strip from the decoded audio, one fixed player bar (loop or play-on, seek by click or key), dark theme with an accent per mode, serif headlines, no slanted text. A checker re-derives every figure and fails on a dead link, a missing favicon or a description the audio does not support. Test it in a headless browser against a Range-capable server.
5. **Cue engine** in the mod (Fabric, client only, no mixins): once a second look at boss range, altar blocks, height, sky, time of day and the mod's biome tags; stream the track with a 2 s fade in and a 3 s fade out; bosses loop and preempt, other changes wait 6 s, 25-75 s between tracks; chat commands `on | off | skip`. Cues are data (`music_cues.json`), tracks are `music.<id>` streamed sound events. A standalone mod carries every track and skips any mod that already carries its own.
6. **Wire** each mod with a script that writes the engine, cue data, `sounds.json` and OGGs, patches the entrypoint and `fabric.mod.json`, and is idempotent; then the mod's own validate, lint and build.
7. **Say the rung reached** for every claim: scored, rendered, measured, compiled, loaded in a client, heard by a person. Until a person has heard it and played it, the cue distances, heights and fades are first guesses; write that in the README.

## Rules that came out of the run (evidence, rule)
- **MM1.** "The title slanting looks weird, bad colors, a C plus" (the first site). Rule: a dark theme with one accent per mode, never rotated or slanted type; the music site is a listening room, so the player bar is always visible.
- **MM2.** The command was registered only on the first `init`, so a standalone mod would have shown another mod's command. Rule: the engine exposes the command root separately; compile every wired project after changing the engine.
- **MM3.** Page copy claimed "no minor third anywhere" over a minor-chord score. Rule: re-read every description against the score and measure what you claim.
- **MM4.** `sounds.json` with a `category` key is invalid. Rule: only `sounds` entries, `stream: true` for music.
- **MM5.** Python's `http.server` has no byte ranges, so Chromium could not seek and mis-estimated duration. Rule: test with a Range-capable server.
- **MM6.** The settings of a GitHub repository (default branch) may be blocked from the session. Rule: say so and give the owner the exact command rather than working round it.
- **MM7.** Build and compile can be rate-limited (Maven Central 429). Rule: a Central mirror through a Gradle init script, not a skipped compile.

## Replicating
Copy `minecraft-mod-music`, replace `scores/` and the `GAMES`, `ORDER`, `CUES` tables in `tools/build.py` and the `CUES` dict in `tools/wire_mods.py`, then build, check, wire and compile. For Terraria the renderer feeds the mod directly (`content/music`, `music_track`; see `terraria-mods.md`); no engine is needed.

## Banner art (graded A+ by the owner, 2026-12-04) and the site (graded A)
The three mode banners are saved as standalone SVGs in [`../assets/mod-music/`](../assets/mod-music) (`khemet.svg`, `olympia.svg`, `asgard.svg`, 1200x420), with `build-reference.py` (the full `tools/build.py`: `GAMES` palettes and ramps, `art()`, the page and player-bar markup, the OG image). Reuse them as the starting point for the next mode; do not redraw from memory.

What they are: one wide, quiet scene per mode, built only from gradients and flat polygons (no raster, about 2-3 KB each), seeded stars, a single big light source, three depth planes.
- **Khemet**: teal night to gold horizon, a huge low sun (r 128) half behind two pyramids whose lit face is a second, lighter triangle, a dark dune, one thin Nile line in the accent teal.
- **Olympia**: indigo to terracotta dusk, a pale moon (r 78) left, a temple on the right (pediment, eight columns each with one highlight stripe, stepped base) standing over a sea with a few shimmer dashes.
- **Asgard**: near-black to slate, a blurred aurora band (a gradient path under a Gaussian blur), jagged mountains with snow-cap highlights, a dark Yggdrasil silhouette with a few rune-red points in the crown.

Lessons (evidence: the first site graded "C plus", the second "A", its banners "A+"):
- **AG1. One scene per mode, one light, three planes.** The banner is the mode's identity; each uses the mode's two accents and nothing else, so the three read as a family with different weather.
- **AG2. Draw from flat shapes and gradients, never from effects stacked on a photo.** It stays sharp at any size, is deterministic, and is cheap to ship as inline SVG (`aria-hidden`, `preserveAspectRatio="xMidYMid slice"`, so it crops, never stretches).
- **AG3. Keep the light source away from the label.** The Olympia moon first sat behind the card label and killed its contrast; move it to the empty side (cx 420, cy 236) and check text over art at every card size.
- **AG4. Dark ground, one accent per mode, serif headlines, no rotated or slanted text.** The spectrogram strips use a per-mode dark ramp (background, accent, highlight) so the data is part of the art.
- **AG5. Unique SVG ids per instance** (`id + game + uid`), because the same banner appears on the home card and the mode page; duplicate ids break gradients.
- **AG6. Look at it.** Screenshot the page at desktop and 375 px (the hero title must wrap, not overflow) and read the console before claiming the design.
