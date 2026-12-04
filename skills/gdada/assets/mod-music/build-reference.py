#!/usr/bin/env python3
"""Render every score in scores/ with the vendored gdmusic, then write the static site into site/.

    PYTHONPATH=tools python3 tools/build.py            # needs numpy, Pillow, soundfile
    PYTHONPATH=tools python3 tools/build.py --force    # ignore the render cache

Inputs : scores/<mode>/<id>.json   (gdmusic scores; the source of truth for the library)
Outputs: site/audio/<id>.ogg, site/spec/<id>.png, site/scores/<id>.json, site/tracks.json, site/figures.json, site/*.html, sitemap, robots, og.png
Everything shown on the site is computed here from the scores and the rendered audio; tools/check_site.py re-derives it.
"""
from __future__ import annotations

import hashlib
import html
import json
import shutil
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
SR = 44100
DOMAIN = "https://minecraft-mod-music.shadw.app"
TITLE = "Minecraft Mod Music"
JAR = "minecraft-mod-music-1.0.0.jar"

# One entry per mode. `ramp` colours the spectrogram strip on the dark page: (background, accent, highlight); `a`/`b` are the page accents.
GAMES = {
    "khemet": dict(name="Khemet", repo="minecraft-khemet", modid="khemet", line="Egypt in Minecraft", ramp=((15, 26, 34), (58, 166, 185), (247, 226, 160)), a="#e8c872", b="#3aa6b9",
                   blurb="Sand, lapis and gold: the desert by day and by stars, the shrines, the Duat under the sand, two pharaohs."),
    "olympia": dict(name="Olympia", repo="minecraft-olympia", modid="olympia", line="Greece in Minecraft", ramp=((13, 21, 34), (226, 119, 74), (243, 239, 230)), a="#e2774a", b="#4aa3df",
                    blurb="Marble, terracotta and Aegean blue: the agora, the olive groves, the temples, the Labyrinth, Olympus."),
    "asgard": dict(name="Asgard", repo="minecraft-asgard", modid="asgard", line="The Norse world in Minecraft", ramp=((16, 20, 25), (224, 70, 60), (222, 240, 246)), a="#8fc4d6", b="#e0463c",
                   blurb="Iron, ice and rune red: the fjord, the ravens, Yggdrasil, the barrows, Fenrir and the frost giant."),
}
ORDER = ["khemet_nile_dawn", "khemet_night_of_nut", "khemet_offering", "khemet_duat", "khemet_forgotten_pharaoh", "khemet_sun_pharaoh",
         "olympia_agora_morning", "olympia_olive_dusk", "olympia_temple_of_zeus", "olympia_labyrinth", "olympia_minotaur", "olympia_olympus",
         "asgard_fjord_light", "asgard_huginn_muninn", "asgard_world_tree", "asgard_barrow", "asgard_gleipnir_breaks", "asgard_frost_hall"]
# The cue each track is written for, and the trigger it is meant for. Nothing is wired into a mod yet: these are intentions, checked
# only against the mods' own content (boss bars exist for the four bosses named; the frost giant and the Draugr Lord have none).
CUES = {
    "khemet_nile_dawn": ("Day", "Desert and river, by day"),
    "khemet_night_of_nut": ("Night", "Desert, at night"),
    "khemet_offering": ("Shrine", "Near a god's shrine or offering altar"),
    "khemet_duat": ("Underground", "Inside pyramids and tombs, below the sand"),
    "khemet_forgotten_pharaoh": ("Boss", "While the Forgotten Pharaoh's boss bar is up"),
    "khemet_sun_pharaoh": ("Boss", "While the Sun Pharaoh's boss bar is up"),
    "olympia_agora_morning": ("Day", "Olive groves and Greek ruins, by day"),
    "olympia_olive_dusk": ("Night", "Evening and night among the olive groves"),
    "olympia_temple_of_zeus": ("Shrine", "In or near a temple of an Olympian"),
    "olympia_labyrinth": ("Underground", "Inside the Labyrinth"),
    "olympia_minotaur": ("Boss", "While the Minotaur's boss bar is up"),
    "olympia_olympus": ("High favor", "When a god has named you Champion of Olympus (favor stage 5)"),
    "asgard_fjord_light": ("Day", "Cold hills and shores, by day"),
    "asgard_huginn_muninn": ("Night", "Night, with ravens near"),
    "asgard_world_tree": ("Shrine", "At Yggdrasil, the rune circle and the god shrines"),
    "asgard_barrow": ("Underground", "In barrows and below ground"),
    "asgard_gleipnir_breaks": ("Boss", "While Fenrir's boss bar is up"),
    "asgard_frost_hall": ("Boss", "When a Jotunn or the Draugr Lord is near (neither has a boss bar yet)"),
}
E = html.escape


def sha(*parts) -> str:
    h = hashlib.sha256()
    for p in parts:
        h.update(p if isinstance(p, bytes) else str(p).encode())
    return h.hexdigest()[:16]


def engine_hash() -> str:
    h = hashlib.sha256()
    for f in sorted((ROOT / "tools" / "gdmusic").glob("*.py")):
        h.update(f.read_bytes())
    return h.hexdigest()[:16]


# ---------------------------------------------------------------- rendering
def spectrogram_strip(audio: np.ndarray, game: str, path: Path, cols=600, bins=44):
    """A print-like strip: log-frequency bins by time columns, paper to spot colour to ink. Writes a PNG."""
    x = audio.mean(axis=0) if audio.ndim == 2 else audio
    n = 2048
    hop = max(1, (len(x) - n) // cols)
    win = np.hanning(n)
    frames = np.stack([x[i * hop:i * hop + n] * win for i in range(cols) if i * hop + n <= len(x)])
    mag = np.abs(np.fft.rfft(frames, axis=1))
    freqs = np.fft.rfftfreq(n, 1 / SR)
    edges = np.geomspace(70, 9000, bins + 1)
    rows = np.zeros((bins, mag.shape[0]))
    for b in range(bins):
        sel = (freqs >= edges[b]) & (freqs < edges[b + 1])
        if sel.any():
            rows[b] = mag[:, sel].mean(axis=1)
    db = 20 * np.log10(rows + 1e-9)
    hi = np.percentile(db, 99.5)
    v = np.clip((db - (hi - 42)) / 42, 0, 1) ** 0.8
    v = v[::-1]  # low frequencies at the bottom
    r0, r1, r2 = (np.array(c, float) for c in GAMES[game]["ramp"])
    t = v[..., None]
    rgb = np.where(t < .5, r0 + (r1 - r0) * (t / .5), r1 + (r2 - r1) * ((t - .5) / .5))
    img = Image.fromarray(rgb.astype("uint8"), "RGB").resize((cols * 2, bins * 2), Image.NEAREST)
    img.save(path, optimize=True)


def render_all(force: bool):
    from gdmusic import analysis, summary
    from gdmusic.engine import render_score
    cache_p = SITE / "tracks.json"
    old = {t["id"]: t for t in json.loads(cache_p.read_text(encoding="utf-8"))} if cache_p.exists() and not force else {}
    eh = engine_hash()
    tracks = []
    files = {p.stem: (g.name, p) for g in sorted((ROOT / "scores").iterdir()) if g.is_dir() for p in g.glob("*.json")}
    for sid in ORDER:
        if sid not in files:
            raise SystemExit(f"score missing: {sid}")
        if sid not in CUES:
            raise SystemExit(f"cue missing: {sid}")
        if files[sid][0] not in GAMES or not sid.startswith(files[sid][0] + "_"):
            raise SystemExit(f"{sid}: id must start with its mode folder ({files[sid][0]}_)")
    extra = sorted(set(files) - set(ORDER))
    if extra:
        raise SystemExit(f"scores not in ORDER (add them to tools/build.py): {extra}")
    for sid in ORDER:
        game, p = files[sid]
        raw = p.read_bytes()
        key = sha(raw, eh, SR)
        ogg, png = SITE / "audio" / f"{sid}.ogg", SITE / "spec" / f"{sid}.png"
        score = json.loads(raw)
        if sid in old and old[sid].get("key") == key and ogg.exists():
            t = old[sid]
        else:
            print("render", sid, flush=True)
            audio, info = render_score(score, SR)
            rep = analysis.measure(audio, SR)
            x = np.clip(audio.T, -1, 1).astype("float32")
            with sf.SoundFile(str(ogg), "w", SR, 2, format="OGG", subtype="VORBIS") as f:  # chunked: one big write overflows libvorbis' stack on Windows
                for i in range(0, len(x), 8192):
                    f.write(x[i:i + 8192])
            dec, dsr = sf.read(ogg, dtype="float32")
            m = analysis.measure(dec.T, dsr)
            md = summary.summarize(score, info)
            t = dict(
                id=sid, key=key, game=game, duration_s=round(rep["duration_s"], 1), peak_dbfs=rep["peak_dbfs"], lufs=rep["lufs"],
                seam_ratio=rep["seam_ratio"], quiet_seconds=rep["quiet_seconds"], ogg_bytes=ogg.stat().st_size,
                ogg_peak_dbfs=m["peak_dbfs"], ogg_seam_ratio=m["seam_ratio"], sections=info["sections"], bars=info["bars"], summary=md,
            )
        meta = score["meta"]
        t.update(
            title=meta["title"], role=meta.get("role", "Music"), blurb=meta.get("description", ""),
            tempo=score["tempo"], meter=score["meter"], tonic=score["key"], mode=score["mode"],
            instruments=sorted({v["inst"] for v in score["layers"].values() if v.get("inst")} | ({"percussion"} if any(v["role"] == "perc" for v in score["layers"].values()) else set())),
            cue=CUES[sid][0], trigger=CUES[sid][1], n_layers=len(score["layers"]),
        )
        dec, _ = sf.read(ogg, dtype="float32")   # the strip is drawn from the decoded OGG, so it shows what is shipped
        spectrogram_strip(dec.T, game, png)
        shutil.copyfile(p, SITE / "scores" / f"{sid}.json")
        tracks.append(t)
    return tracks


# ---------------------------------------------------------------- banner art (generated SVG, one scene per mode)
def art(game: str, uid: str = "a") -> str:
    """A wide, quiet scene for each mode, built from gradients and flat shapes. Decorative (aria-hidden); cropped with `slice`."""
    u = f"{game}{uid}"
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity="{o}"/>' for x, y, r, o in
                    [(90, 40, 1.4, .8), (210, 90, 1, .6), (330, 30, 1.2, .7), (470, 70, 1, .5), (610, 36, 1.5, .8), (760, 80, 1, .6), (930, 34, 1.3, .7), (1080, 76, 1.1, .6), (1150, 28, 1, .5), (150, 150, 1, .4), (540, 130, .9, .4)])
    if game == "khemet":
        body = f'''<defs><linearGradient id="sk{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1822"/><stop offset=".55" stop-color="#17505c"/><stop offset=".86" stop-color="#d9a84e"/><stop offset="1" stop-color="#f3d78a"/></linearGradient>
<radialGradient id="su{u}"><stop offset="0" stop-color="#fff3c4"/><stop offset=".6" stop-color="#f6c65a"/><stop offset="1" stop-color="#e59a2e"/></radialGradient></defs>
<rect width="1200" height="420" fill="url(#sk{u})"/>{stars}
<circle cx="830" cy="292" r="128" fill="url(#su{u})"/>
<polygon points="190,350 330,196 470,350" fill="#0c1c25"/><polygon points="330,196 470,350 330,350" fill="#143240"/>
<polygon points="430,350 620,138 810,350" fill="#0b1a22"/><polygon points="620,138 810,350 620,350" fill="#14303c"/>
<polygon points="930,350 1030,236 1130,350" fill="#0c1c25"/><polygon points="1030,236 1130,350 1030,350" fill="#143240"/>
<path d="M0 350 C150 322 300 340 470 334 S780 318 980 338 S1130 330 1200 336 V420 H0Z" fill="#0a1419"/>
<path d="M0 384 C200 360 380 392 600 376 S960 360 1200 382 V420 H0Z" fill="#070e12"/>
<path d="M0 372 C200 358 420 376 640 366" stroke="#3aa6b9" stroke-width="3" fill="none" opacity=".55"/>'''
    elif game == "olympia":
        cols = "".join(f'<rect x="{x}" y="206" width="22" height="116" fill="#0b1426"/><rect x="{x + 17}" y="206" width="5" height="116" fill="#f3efe6" opacity=".16"/>' for x in range(660, 1040, 62))
        shimmer = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="2" fill="#f7c9a0" opacity=".35"/>' for x, y, w in [(160, 346, 120), (300, 362, 80), (90, 378, 150), (420, 392, 60), (230, 400, 110)])
        body = f'''<defs><linearGradient id="sk{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1428"/><stop offset=".5" stop-color="#2f4580"/><stop offset=".78" stop-color="#e2774a"/><stop offset="1" stop-color="#f4b27c"/></linearGradient>
<linearGradient id="se{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b4d86"/><stop offset="1" stop-color="#0c1d3b"/></linearGradient></defs>
<rect width="1200" height="420" fill="url(#sk{u})"/>{stars}
<circle cx="420" cy="236" r="78" fill="#fbe0b8" opacity=".95"/>
<rect y="322" width="1200" height="98" fill="url(#se{u})"/>{shimmer}
<polygon points="640,206 850,128 1060,206" fill="#0b1426"/><polygon points="700,206 850,148 1000,206" fill="#14233f"/>
<rect x="640" y="196" width="420" height="12" fill="#0b1426"/>{cols}
<rect x="624" y="322" width="452" height="14" fill="#0b1426"/><rect x="610" y="336" width="480" height="14" fill="#0e1a32"/>'''
    else:
        body = f'''<defs><linearGradient id="sk{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070c12"/><stop offset="1" stop-color="#1a3342"/></linearGradient>
<linearGradient id="au{u}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8fc4d6" stop-opacity="0"/><stop offset=".35" stop-color="#7fe0c4" stop-opacity=".7"/><stop offset=".7" stop-color="#8fc4d6" stop-opacity=".55"/><stop offset="1" stop-color="#e0463c" stop-opacity="0"/></linearGradient>
<filter id="bl{u}"><feGaussianBlur stdDeviation="16"/></filter></defs>
<rect width="1200" height="420" fill="url(#sk{u})"/>{stars}
<g filter="url(#bl{u})"><path d="M-40 120 C220 40 420 190 640 100 S1000 30 1240 110 L1240 170 C1000 90 800 190 600 160 S200 90 -40 190Z" fill="url(#au{u})"/></g>
<polygon points="0,330 150,190 250,270 380,150 520,300 640,230 760,330 0,330" fill="#0f1c26"/>
<polygon points="380,150 420,205 380,190 350,215" fill="#cfe4ee" opacity=".35"/><polygon points="150,190 180,230 150,222 130,240" fill="#cfe4ee" opacity=".3"/>
<polygon points="380,350 560,240 700,320 850,210 1010,330 1200,260 1200,420 380,420" fill="#0a141b"/>
<polygon points="850,210 880,250 850,242 828,262" fill="#cfe4ee" opacity=".3"/>
<path d="M0 372 C200 350 420 384 640 368 S1000 352 1200 372 V420 H0Z" fill="#060b0f"/>
<path d="M1010 372 C1022 300 1016 262 1000 210 L1040 210 C1030 260 1036 304 1048 372Z" fill="#05090c"/>
<ellipse cx="1020" cy="196" rx="120" ry="58" fill="#05090c"/><ellipse cx="950" cy="224" rx="70" ry="36" fill="#05090c"/><ellipse cx="1100" cy="226" rx="72" ry="34" fill="#05090c"/>
{"".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#e0463c"/>' for x, y in [(990, 190), (1040, 178), (1080, 214), (940, 222), (1020, 230)])}'''
    return f'<svg class="art art-{game}" viewBox="0 0 1200 420" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">{body}</svg>'


def mark() -> str:
    return ('<svg class="mark" viewBox="0 0 32 32" width="28" height="28" aria-hidden="true"><rect width="32" height="32" rx="7" fill="#14181d"/>'
            '<rect x="6" y="8" width="20" height="4" rx="2" fill="#e8c872"/><rect x="6" y="14" width="20" height="4" rx="2" fill="#4aa3df"/><rect x="6" y="20" width="20" height="4" rx="2" fill="#e0463c"/></svg>')


# ---------------------------------------------------------------- pages
def mmss(s: float) -> str:
    s = int(round(s))
    return f"{s // 60}:{s % 60:02d}"


def nav(cur):
    items = [("index", "Listen"), ("khemet", "Khemet"), ("olympia", "Olympia"), ("asgard", "Asgard"), ("mod", "The mod"), ("scores", "Scores"), ("about", "About")]
    a = "".join(f'<a href="{s}.html"{" aria-current=page" if s == cur else ""}>{n}</a>' for s, n in items)
    return f'<nav aria-label="Main">{a}</nav>'


BAR = """<div id="bar" class="bar" hidden role="region" aria-label="Player">
  <button id="bar-play" class="bar-play" type="button" aria-label="Play or pause" aria-pressed="false"><span class="ico" aria-hidden="true"></span></button>
  <div class="bar-who"><b id="bar-title">Nothing playing</b><span id="bar-sub"></span></div>
  <span id="bar-cur" class="time">0:00</span>
  <div id="bar-seek" class="bar-seek" role="slider" tabindex="0" aria-label="Position" aria-valuemin="0" aria-valuemax="0" aria-valuenow="0"><i class="head"></i></div>
  <span id="bar-dur" class="time">0:00</span>
  <button id="bar-mode" class="bar-btn" type="button" aria-pressed="true" title="Loop this track, or play on down the list">Loop</button>
  <label class="bar-vol"><span class="sr">Volume</span><input id="bar-vol" type="range" min="0" max="1" step="0.05" value="1"></label>
</div>"""


def page(slug, title, desc, body, cur, mode=None):
    url = f"{DOMAIN}/" if slug == "index" else f"{DOMAIN}/{slug}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#0b0d10">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="style.css">
</head>
<body class="m-{mode or 'all'}">
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <a class="brand" href="index.html" aria-label="{TITLE}, home">{mark()}<span>Minecraft <b>Mod Music</b></span></a>
  {nav(cur)}
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div><p>Scores by SolutionsAsService, rendered by <code>gdmusic</code>: the same score is always the same audio. Not affiliated with Mojang or Microsoft; Minecraft is a trademark of its owner.</p>
  <p class="small">Every figure here is computed from the scores and the rendered audio. How a track sounds, and how it plays in the game, is unverified until a person has heard it there.</p></div>
  <p class="foot-links"><a href="https://github.com/SolutionsAsService/minecraft-mod-music">Source on GitHub</a> · <a href="mod.html">The mod</a> · <a href="about.html">About</a></p>
</footer>
{BAR}
<script src="player.js" defer></script>
</body>
</html>
"""


def row(t, long=False):
    g = GAMES[t["game"]]
    return f"""<li class="row row-{t['game']}" data-id="{t['id']}" data-dur="{t['duration_s']}" data-play="audio/{t['id']}.ogg" data-title="{E(t['title'])}" data-cue="{E(t['cue'])}" data-game="{g['name']}" data-strip="spec/{t['id']}.png">
  <button class="pl" type="button" aria-label="Play {E(t['title'])}" aria-pressed="false"><span class="ico" aria-hidden="true"></span></button>
  <div class="meta"><a class="ti" href="t-{t['id']}.html">{E(t['title'])}</a><span class="sub"><b class="chip chip-{t['game']}">{E(t['cue'])}</b>{mmss(t['duration_s'])} · {t['tempo']} bpm · {E(t['tonic'])} {E(t['mode'].replace('_', ' '))}</span></div>
  <div class="strip" role="slider" tabindex="0" aria-label="Position in {E(t['title'])}" aria-valuemin="0" aria-valuemax="{int(t['duration_s'])}" aria-valuenow="0" style="background-image:url(spec/{t['id']}.png)"><i class="head"></i></div>
</li>"""


def rows(ts):
    return '<ul class="list">' + "".join(row(t) for t in ts) + "</ul>"


def sounds_json(game: str, ts) -> str:
    from export_pack import sounds_for
    return json.dumps(sounds_for(GAMES[game]["modid"], [t["id"] for t in ts]), indent=2)


def jar_info():
    p = SITE / "downloads" / JAR
    if not p.exists():
        return None
    return dict(name=JAR, size=p.stat().st_size, sha=hashlib.sha256(p.read_bytes()).hexdigest())


def build_pages(tracks, figs):
    by_game = {g: [t for t in tracks if t["game"] == g] for g in GAMES}
    total = sum(t["duration_s"] for t in tracks)
    jar = jar_info()
    pages = []

    # ---- home
    panels = "".join(f"""<a class="panel panel-{g}" href="{g}.html">{art(g, 'p')}<span class="shade" aria-hidden="true"></span>
  <span class="pn"><small>{E(GAMES[g]['line'])}</small><strong>{GAMES[g]['name']}</strong><em>{len(ts)} tracks · {mmss(sum(t['duration_s'] for t in ts))}</em></span></a>""" for g, ts in by_game.items())
    sections = "".join(f"""<section class="mode mode-{g}" aria-labelledby="h-{g}"><div class="mode-head"><h2 id="h-{g}">{GAMES[g]['name']}</h2><p>{GAMES[g]['blurb']}</p><a class="more" href="{g}.html">All {GAMES[g]['name']} tracks →</a></div>{rows(ts)}</section>"""
                       for g, ts in by_game.items())
    cue_cards = "".join(f'<li><b>{c}</b><span>{d}</span></li>' for c, d in [
        ("Day and night", "Inside each mod's own biomes the track follows the sun."),
        ("Shrines", "Near an altar, a temple or a rune circle, the shrine piece takes over."),
        ("Underground", "Below the surface with no sky overhead: the slow, sparse pieces."),
        ("Bosses", "A boss close by starts its own theme at once and loops until it is gone."),
        ("Heights", "Olympus plays on high ground, from y 130 up.")])
    dl = (f'<a class="btn btn-line" href="downloads/{jar["name"]}" download>Download the mod · {jar["size"] / 1048576:.1f} MB</a>' if jar else "")
    body = f"""
<section class="hero" aria-labelledby="h1">
  <p class="eyebrow">Fabric · Minecraft 1.21.4</p>
  <h1 id="h1">Music for Khemet, Olympia and&nbsp;Asgard.</h1>
  <p class="lede"><strong>{len(tracks)} tracks, {mmss(total)}.</strong> Written as data, rendered by code, and played by cue inside the mods: by day and by night, at the altar, underground, in the boss fight.</p>
  <p class="actions"><button class="btn btn-primary" type="button" id="play-first">▶ Play something</button> {dl} <a class="btn" href="mod.html">How the mod works</a></p>
</section>
<section class="panels" aria-label="The three worlds">{panels}</section>
{sections}
<section class="cues" aria-labelledby="h-cues"><h2 id="h-cues">What plays when</h2><ul>{cue_cards}</ul><p><a class="more" href="mod.html">Cues, commands and install →</a></p></section>"""
    pages.append(("index", f"{TITLE} · music for the Khemet, Olympia and Asgard mods", f"{len(tracks)} tracks for the Khemet, Olympia and Asgard Minecraft mods, played by cue: day, night, shrine, underground and boss. Listen, read the scores, get the mod.", body, "index", None))

    # ---- mode pages
    for g, ts in by_game.items():
        gi = GAMES[g]
        cards = ""
        for t in ts:
            cards += f"""<article class="card">{row(t).replace('<li', '<div', 1).replace('</li>', '</div>')}
<p>{E(t['blurb'])}</p><p class="when"><b>{E(t['cue'])}</b> {E(t['trigger'])} <a href="t-{t['id']}.html">Score and notes →</a></p></article>"""
        body = f"""<section class="modehero modehero-{g}">{art(g, 'h')}<span class="shade" aria-hidden="true"></span><div class="mh-text"><p class="eyebrow">{E(gi['line'])}</p><h1>{gi['name']}</h1>
<p class="lede">{gi['blurb']}</p><p class="small">{len(ts)} tracks, {mmss(sum(t['duration_s'] for t in ts))}. Mod: <a href="https://github.com/SolutionsAsService/{gi['repo']}"><code>{gi['repo']}</code></a>, namespace <code>{gi['modid']}</code>.</p></div></section>
<section class="cards">{cards}</section>"""
        pages.append((g, f"{gi['name']} · {TITLE}", f"The {len(ts)} {gi['name']} tracks for Minecraft: day, night, shrine, underground and boss, with scores and loops.", body, g, g))

    # ---- track pages
    for t in tracks:
        g = t["game"]
        gi = GAMES[g]
        secs = "".join(
            f'<li style="flex:{s["end_s"] - s["start_s"]:.2f}" title="{E(s["name"])}: bars {s["start_bar"]}–{s["start_bar"] + s["bars"] - 1}, {mmss(s["start_s"])}–{mmss(s["end_s"])}"><span>{E(s["name"])}</span><em>{mmss(s["start_s"])}</em></li>'
            for s in t["sections"])
        form = "; ".join(f'{E(s["name"])} (bars {s["start_bar"]}–{s["start_bar"] + s["bars"] - 1}, {mmss(s["start_s"])})' for s in t["sections"])
        sj = sounds_json(g, [t])
        meter = f'{t["meter"]}/4' if t["meter"] != 6 else "6/8"
        body = f"""<section class="trackhead trackhead-{g}"><p class="eyebrow"><a href="{g}.html">{gi['name']}</a> · {E(t['role'])}</p><h1>{E(t['title'])}</h1><p class="lede">{E(t['blurb'])}</p></section>
<section class="stage"><ul class="list list-solo">{row(t)}</ul><ol class="form" aria-label="Form of the piece">{secs}</ol></section>
<section class="facts"><dl><div><dt>Key</dt><dd>{E(t['tonic'])} {E(t['mode'].replace('_', ' '))}</dd></div><div><dt>Tempo</dt><dd>{t['tempo']} bpm</dd></div><div><dt>Meter</dt><dd>{meter}</dd></div>
 <div><dt>Loop</dt><dd>{mmss(t['duration_s'])} · {t['bars']} bars</dd></div><div><dt>Loudness</dt><dd>{t['lufs']} LUFS</dd></div><div><dt>Loop seam</dt><dd>{t['seam_ratio']} <small>under 1.5 is clean</small></dd></div></dl>
 <p><b>Instruments</b> {E(', '.join(t['instruments']))}.</p><p><b>Form</b> {form}.</p>
 <p class="dl"><a class="btn" href="audio/{t['id']}.ogg" download>Download OGG · {t['ogg_bytes'] // 1024} KB</a> <a class="btn" href="scores/{t['id']}.json" download>Download score · JSON</a></p></section>
<section class="use"><h2>In the game</h2><p><b>{E(t['cue'])}.</b> {E(t['trigger'])}. The sound event is <code>{gi['modid']}:music.{t['id']}</code>; the cue rules are in <code>assets/{gi['modid']}/music_cues.json</code> in the mod.</p>
<pre><code>{E(sj)}</code></pre></section>"""
        pages.append((f"t-{t['id']}", f"{t['title']} · {gi['name']} · {TITLE}", f"{t['title']}: {t['blurb']}", body, g, g))

    # ---- the mod
    cue_rows = "".join(f"<tr><th scope='row'>{E(t['title'])}</th><td>{GAMES[t['game']]['name']}</td><td>{E(t['cue'])}</td><td>{E(t['trigger'])}</td></tr>" for t in tracks)
    sha = f'<p class="small">SHA-256 <code>{jar["sha"]}</code></p>' if jar else ""
    dlbtn = (f'<a class="btn btn-primary" href="downloads/{jar["name"]}" download>Download {jar["name"]} · {jar["size"] / 1048576:.1f} MB</a>' if jar else "")
    body = f"""<section class="hero hero-mod" aria-labelledby="h1"><p class="eyebrow">Fabric mod · client side · version 1.0.0</p><h1 id="h1">Minecraft Mod Music</h1>
<p class="lede">All {len(tracks)} tracks in one jar, played by cue. It gives the soundtrack to installs of Khemet, Olympia and Asgard, and stands aside for any of them that already carries it.</p>
<p class="actions">{dlbtn} <a class="btn" href="https://github.com/SolutionsAsService/minecraft-mod-music/tree/main/mod">Source</a></p>{sha}</section>
<section class="two"><article><h2>Install</h2><ol class="steps"><li>Fabric Loader 0.16 or newer, Fabric API, Minecraft 1.21.4, Java 21.</li><li>Put <code>{JAR}</code> in <code>mods/</code> next to the mods you play: Khemet, Olympia, Asgard.</li><li>Play. Volume follows Minecraft's <em>Music</em> slider; vanilla music waits while a track plays.</li></ol>
<p class="small">Client side only: nothing to install on a server, and nothing changes in the world.</p></article>
<article><h2>Controls</h2><p>One command per mod, in chat:</p><pre><code>/modmusic            what is playing
/modmusic skip       fade out, pick the next
/modmusic off | on   silence the mod</code></pre><p class="small">Each mod that carries its own music has the same command under its own name: <code>/khemetmusic</code>, <code>/olympiamusic</code>, <code>/asgardmusic</code>.</p></article></section>
<section class="three"><article><h2>How it decides</h2><p>Once a second a client tick looks at the player: a boss within 48 to 64 blocks, an altar within 8, the height, whether the sky is open, the time of day, and the mod's own biome tags. The strongest cue wins: boss, shrine, high ground, underground, then day or night.</p></article>
<article><h2>How it moves</h2><p>A new track fades in over two seconds and out over three. A boss takes over at once and loops until it is gone. Anything else waits six seconds to be sure you have really moved on, and tracks are spaced by a pause of 25 to 75 seconds, like vanilla.</p></article>
<article><h2>It is data</h2><p>What plays where is a small JSON file per mod (<code>music_cues.json</code>): biome tags, boss ids, altar block suffixes, track lists. Change it in a resource pack and the music changes.</p></article></section>
<section class="builtin"><h2>Already inside the three mods</h2><p>Each mod also carries its own six tracks and the same engine, so it plays without this jar. A mod with its own music marks itself in <code>fabric.mod.json</code> and this mod skips it.</p>
<ul class="bi">{"".join(f'<li class="bi-{g}"><a href="https://github.com/SolutionsAsService/{GAMES[g]["repo"]}"><b>{GAMES[g]["name"]}</b><span>{GAMES[g]["repo"]} · 6 tracks</span></a></li>' for g in GAMES)}</ul></section>
<section class="prose wide"><h2>Every cue</h2><div class="tablewrap"><table><thead><tr><th>Track</th><th>Mod</th><th>Cue</th><th>Plays when</th></tr></thead><tbody>{cue_rows}</tbody></table></div>
<h2>What is checked, and what is not</h2><ul><li><b>Checked.</b> The mod and the three wired mods compile against 1.21.4 with the Mojang mappings; the jar holds {len(tracks)} Ogg files and every sound event in its <code>sounds.json</code> resolves to one; the three mods pass their own validation and lint.</li>
<li><b>Not checked.</b> Nobody has run a Minecraft client with this yet. The cue distances and heights are first guesses, the fades are untested by ear, and how the tracks sound under play is unknown.</li></ul></section>"""
    pages.append(("mod", f"The mod · {TITLE}", "Minecraft Mod Music: a Fabric mod with 18 tracks for the Khemet, Olympia and Asgard mods, played by cue. Download, install, controls, every cue.", body, "mod", None))

    # ---- scores
    ex = json.dumps(json.loads((ROOT / "scores" / "olympia" / "olympia_labyrinth.json").read_text(encoding="utf-8")), indent=1)
    body = f"""<section class="trackhead"><p class="eyebrow">The format</p><h1>Scores</h1><p class="lede">A score is one JSON file. The same score always renders the same audio, so the file is the music.</p></section>
<section class="prose">
<h2>What is in one</h2>
<ul><li><code>tempo</code>, <code>meter</code> (beats per bar: 3, 4, 5 or 6 here), <code>key</code>, <code>mode</code> (major, dorian, phrygian, lydian, mixolydian, aeolian, harmonic_minor …), and a <code>seed</code> for the small human wobbles.</li>
<li><code>layers</code>: a role (<code>lead</code>, <code>double</code>, <code>pad</code>, <code>bass</code>, <code>arp</code>, <code>comp</code>, <code>perc</code>, <code>sparkle</code>) and an instrument (<code>bowed</code>, <code>wflute</code>, <code>harp</code>, <code>kalimba</code>, <code>glass</code> …).</li>
<li><code>phrases</code>: a melody in scale degrees, <code>5,:1 1:1.5</code> meaning degree 5 an octave down for one beat, then degree 1 for a beat and a half. Every bar adds up to the meter.</li>
<li><code>progs</code> and <code>sections</code>: chords per bar and which layers play how loudly in each part. A section can change <code>mode</code>: The Sun Pharaoh turns from D harmonic minor to D major. The last section is a quiet chord pair that leads back into the first, so the loop closes.</li></ul>
<h2>Render</h2><pre><code>pip install numpy pillow soundfile
PYTHONPATH=tools python3 tools/build.py</code></pre>
<h2>A whole score: {E(next(t['title'] for t in tracks if t['id'] == 'olympia_labyrinth'))}</h2><p>In 5/4, so every phrase has five beats a bar.</p>
<pre><code>{E(ex)}</code></pre><p class="small">The renderer is <code>gdmusic</code>, vendored in <code>tools/gdmusic</code> from the gdada repository.</p></section>"""
    pages.append(("scores", f"Scores · {TITLE}", "How a Minecraft Mod Music score is written: key, mode, layers, phrases, sections.", body, "scores", None))

    # ---- about
    meas = "".join(f'<tr><th scope="row">{E(a)}</th><td>{E(str(b))}</td><td>{E(c)}</td></tr>' for a, b, c in figs)
    body = f"""<section class="trackhead"><p class="eyebrow">About</p><h1>What this is, and how sure</h1><p class="lede">A library of music for three Minecraft mods, with a player, the scores behind every track, and a mod that plays them. The Minecraft sibling of the Terraria Music library.</p></section>
<section class="prose"><h2>Measured</h2><p>From the rendered audio, computed by <code>tools/build.py</code> and re-derived by <code>tools/check_site.py</code>.</p>
<div class="tablewrap"><table><thead><tr><th>Figure</th><th>Value</th><th>How</th></tr></thead><tbody>{meas}</tbody></table></div>
<h2>Not verified</h2>
<ul><li><b>How it sounds.</b> Nobody has listened to these as music critics; the loudness and seam numbers show clean loops, not good music.</li>
<li><b>In the game.</b> The Java compiles against Minecraft 1.21.4; it has not been run in a client. Cue distances, heights and fades are first guesses.</li>
<li><b>Taste.</b> The tracks come from small rule-based instruments (flute, harp, bowed strings, music box), not recordings. The Egyptian, Greek and Norse flavour is in the modes and instruments, not in historical instruments.</li></ul>
<h2>Credit</h2><p>Scores and code by SolutionsAsService. Built with <code>gdmusic</code>.</p></section>"""
    pages.append(("about", f"About · {TITLE}", "What Minecraft Mod Music measures, what it does not, and who made it.", body, "about", None))
    return pages


def compute_figures(tracks):
    total = sum(t["duration_s"] for t in tracks)
    return [
        ("Tracks", len(tracks), "count of scores in scores/*/"),
        ("Total length", mmss(total), "sum of the decoded loop lengths"),
        ("Boss themes", len([t for t in tracks if t["cue"] == "Boss"]), "tracks written for a boss fight"),
        ("Worst loop seam", max(t["seam_ratio"] for t in tracks), "largest step across the wrap divided by the largest step beside it; under 1.5 is clean"),
        ("Highest peak", max(t["ogg_peak_dbfs"] for t in tracks), "dBFS of the decoded OGG; below 0 means no clipping"),
        ("OGG size", f"{sum(t['ogg_bytes'] for t in tracks) // 1024} KB", "sum of site/audio/*.ogg"),
    ]


# ---------------------------------------------------------------- og image
def make_og(tracks):
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), (11, 13, 16))
    d = ImageDraw.Draw(im)
    colw = 360
    for gi_, g in enumerate(GAMES):
        ts = [x for x in tracks if x["game"] == g]
        x0 = 40 + gi_ * (colw + 30)
        for i, t in enumerate(ts):
            sp = Image.open(SITE / "spec" / f"{t['id']}.png").resize((colw, 44), Image.LANCZOS)
            im.paste(sp, (x0, 200 + i * 66))
        d.rectangle([x0, 168, x0 + colw, 172], fill=GAMES[g]["a"])
    try:
        f1 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 76)
        f2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
        f3 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 26)
    except OSError:
        f1 = f2 = f3 = ImageFont.load_default()
    d.text((40, 36), "Minecraft Mod Music", font=f1, fill=(236, 234, 228))
    for gi_, g in enumerate(GAMES):
        d.text((40 + gi_ * (colw + 30), 134), GAMES[g]["name"].upper(), font=f2, fill=GAMES[g]["a"])
    im.save(SITE / "og.png", optimize=True)


def main():
    force = "--force" in sys.argv
    for d in ("audio", "spec", "scores"):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    tracks = render_all(force)
    figs = compute_figures(tracks)
    (SITE / "tracks.json").write_text(json.dumps(tracks, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    (SITE / "figures.json").write_text(json.dumps([{"label": a, "value": b, "how": c} for a, b, c in figs], indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    make_og(tracks)
    pages = build_pages(tracks, figs)
    for slug, title, desc, body, cur, mode in pages:
        (SITE / f"{slug}.html").write_text(page(slug, title, desc, body, cur, mode), encoding="utf-8", newline="\n")
    urls = [f"{DOMAIN}/" if s == "index" else f"{DOMAIN}/{s}" for s, *_ in pages]
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8", newline="\n")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8", newline="\n")
    print(f"built {len(pages)} pages, {len(tracks)} tracks")


if __name__ == "__main__":
    main()
