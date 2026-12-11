#!/usr/bin/env python3
import json
import math
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GRAPH = ROOT / "skills/dada/references/anchor-graph.md"
OUT_SVG = ROOT / "web/assets/walk-hero.svg"
OUT_JSON = ROOT / "web/assets/walk-hero.json"
OUT_RING = ROOT / "web/assets/seats-ring.svg"
PAPER = "#f2efe6"
NEUTRAL = "#7d766a"
INK = "#191915"

WALK = [
    ("oblique", "Oblique Strategies", (120, 92)),
    ("tzara", "Dada Manifesto", (262, 178)),
    ("gestalt", "Gestalt Principles of Perception", (398, 74)),
    ("arnheim", "Art and Visual Perception", (500, 196)),
    ("crit_formal_arnheim", "Critic: Formalist (Arnheim)", (470, 338)),
    ("crit_prov_debord", "Critic: Provocateur (Debord)", (292, 330)),
    ("crit_use_krug", "Critic: Usability (Krug)", (138, 318)),
    ("crit_evid_cairo", "Critic: Evidence (Cairo)", (84, 220)),
]

CATEGORY = {
    "stance": ("Stance", "#854d0e"),
    "rules": ("Rules", "#374151"),
    "break": ("Breakers", "#be185d"),
    "express": ("Expression", "#6d28d9"),
    "system": ("Systems", "#15803d"),
    "canon": ("Canon", "#475569"),
    "catalog": ("Catalog", "#1d4ed8"),
    "reason": ("Reason", "#0f766e"),
    "welcome": ("Welcome", "#c2410c"),
    "critic": ("Critics", "#b91c1c"),
    "lens": ("Lenses", "#a21caf"),
    "panel": ("Panel method", "#0e7490"),
    "adapt": ("Adaptation", "#4d7c0f"),
    "autonomy": ("Autonomy", "#a16207"),
    "process": ("Process", "#334155"),
}

NODE = re.compile(r'(\w+)\["([^"]+)"\](?::::(\w+))?')
EDGE = re.compile(r'(\w+)\s*(-->|-\.->)\s*(?:\|([^|]{0,160})\|\s*)?(\w+)')


def parse(text):
    nodes = {}
    for m in NODE.finditer(text):
        nodes[m.group(1)] = {"label": m.group(2), "cls": m.group(3) or ""}
    edges = []
    for line in text.splitlines():
        if '["' in line:
            continue
        for m in EDGE.finditer(line):
            edges.append({"from": m.group(1), "to": m.group(4), "dotted": m.group(2) == "-.->", "label": (m.group(3) or "").strip()})
    return nodes, edges


def srgb_to_lab(hex_color):
    r, g, b = (int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = lin(r), lin(g), lin(b)
    x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    y = (0.2126 * r + 0.7152 * g + 0.0722 * b)
    z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    def f(t):
        return t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = f(x), f(y), f(z)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)


def delta_e(a, b):
    la, aa, ba = srgb_to_lab(a)
    lb, ab, bb = srgb_to_lab(b)
    return math.sqrt((la - lb) ** 2 + (aa - ab) ** 2 + (ba - bb) ** 2)


def luminance(hex_color):
    channels = []
    for i in (1, 3, 5):
        c = int(hex_color[i:i + 2], 16) / 255
        channels.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


ALTERNATES = [
    "#ea580c", "#d97706", "#65a30d", "#16a34a", "#059669", "#0d9488", "#0891b2", "#0284c7",
    "#2563eb", "#4f46e5", "#7c3aed", "#9333ea", "#c026d3", "#db2777", "#e11d48", "#dc2626",
    "#57534e", "#475569", "#92400e", "#1f2937",
]


def choose_palette(used, trials=4000, seed=11):
    rng = random.Random(seed)
    names = [name for name in used if name != "Critics"]
    pool = {}
    for name, graph_hue in used.items():
        pool[name] = [graph_hue] + [c for c in ALTERNATES + [h for _, h in CATEGORY.values()] if c != graph_hue]
        pool[name] = list(dict.fromkeys(c for c in pool[name] if contrast(c, PAPER) >= 3.0))
    best, best_score = None, None
    for trial in range(trials):
        order = names[:]
        rng.shuffle(order)
        chosen = {"Critics": used["Critics"]} if "Critics" in used else {}
        for name in order:
            options = [c for c in pool[name] if c not in chosen.values()]
            if trial == 0:
                options = [c for c in options]
            scored = sorted(options, key=lambda c: (-min([delta_e(c, h) for h in chosen.values()] or [999]) if trial else 0, c != used[name]))
            chosen[name] = max(options, key=lambda c: (min([delta_e(c, h) for h in chosen.values()] or [999]), c == used[name]))
        floor = min(delta_e(a, b) for i, a in enumerate(chosen.values()) for b in list(chosen.values())[i + 1:])
        kept = sum(1 for name in chosen if chosen[name] == used[name])
        score = (floor >= 30, floor if floor < 30 else 0, kept, floor)
        if best_score is None or score > best_score:
            best, best_score = dict(chosen), score
    return best


def layout(nodes_drawn, edges_drawn, pinned, seed=7, iterations=320, width=600, height=420):
    rng = random.Random(seed)
    pos = {}
    for nid in nodes_drawn:
        if nid in pinned:
            pos[nid] = [float(pinned[nid][0]), float(pinned[nid][1])]
        else:
            pos[nid] = [rng.uniform(40, width - 40), rng.uniform(40, height - 40)]
    free = [n for n in nodes_drawn if n not in pinned]
    area = width * height
    k = math.sqrt(area / max(len(nodes_drawn), 1)) * 0.9
    temp = width / 8
    for step in range(iterations):
        disp = {n: [0.0, 0.0] for n in free}
        ids = list(nodes_drawn)
        for i, a in enumerate(ids):
            for b in ids[i + 1:]:
                if a not in disp and b not in disp:
                    continue
                dx = pos[a][0] - pos[b][0]
                dy = pos[a][1] - pos[b][1]
                d = math.hypot(dx, dy) or 0.01
                force = k * k / d
                if a in disp:
                    disp[a][0] += dx / d * force
                    disp[a][1] += dy / d * force
                if b in disp:
                    disp[b][0] -= dx / d * force
                    disp[b][1] -= dy / d * force
        for e in edges_drawn:
            a, b = e["from"], e["to"]
            dx = pos[a][0] - pos[b][0]
            dy = pos[a][1] - pos[b][1]
            d = math.hypot(dx, dy) or 0.01
            force = d * d / k
            if a in disp:
                disp[a][0] -= dx / d * force
                disp[a][1] -= dy / d * force
            if b in disp:
                disp[b][0] += dx / d * force
                disp[b][1] += dy / d * force
        for n in free:
            dx, dy = disp[n]
            d = math.hypot(dx, dy) or 0.01
            step_len = min(d, temp)
            pos[n][0] += dx / d * step_len
            pos[n][1] += dy / d * step_len
            pos[n][0] = min(width - 28, max(28, pos[n][0]))
            pos[n][1] = min(height - 28, max(28, pos[n][1]))
        temp *= 0.985
    return pos


def seat_ring_parts(parts, cx, cy, rx, ry, depth):
    seat_files = sorted(p.stem for p in (ROOT / "skills/dada/seats").glob("crit_*.md"))
    landing_seats = {"crit_formal_arnheim", "crit_evid_cairo", "crit_use_krug", "crit_prov_debord"}
    for i, seat in enumerate(seat_files):
        angle = 2 * math.pi * i / len(seat_files) - math.pi / 2
        ox, oy = cx + rx * math.cos(angle), cy + ry * math.sin(angle)
        ix, iy = cx + (rx - depth) * math.cos(angle), cy + (ry - depth) * math.sin(angle)
        hot = seat in landing_seats
        stroke = "#b91c1c" if hot else "#7d766a"
        width = (3.2 if hot else 1.4) if depth < 20 else (14 if hot else 5)
        parts.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>' % (ix, iy, ox, oy, stroke, width))
    return seat_files, landing_seats


def main():
    text = GRAPH.read_text(encoding="utf-8")
    nodes, edges = parse(text)
    visited = [w[0] for w in WALK]
    for v in visited:
        if v not in nodes:
            print("unknown visited node: " + v, file=sys.stderr)
            return 1
    vset = set(visited)
    neighbours = []
    for e in edges:
        for a, b in ((e["from"], e["to"]), (e["to"], e["from"])):
            if a in vset and b not in vset and b not in neighbours:
                neighbours.append(b)
    drawn = visited + neighbours
    dset = set(drawn)
    drawn_edges = [e for e in edges if e["from"] in dset and e["to"] in dset]
    walk_edges = [e for e in drawn_edges if e["from"] in vset and e["to"] in vset]
    pinned = {w[0]: w[2] for w in WALK}
    pos = layout(drawn, drawn_edges, pinned)

    def cat(nid):
        name, hue = CATEGORY.get(nodes[nid]["cls"], ("Other", "#000000"))
        return name, hue

    used = {}
    for nid in visited:
        name, hue = cat(nid)
        used.setdefault(name, hue)
    palette = dict(used)
    for nid in visited:
        nodes[nid]["hue"] = palette[cat(nid)[0]]
    for nid in neighbours:
        nodes[nid]["hue"] = NEUTRAL
    hues = list(used.items())
    if len(hues) > 1 and min(delta_e(a[1], b[1]) for i, a in enumerate(hues) for b in hues[i + 1:]) < 30:
        print("palette fails the 30 delta-E floor", file=sys.stderr)
        return 2
    min_de = min((delta_e(a[1], b[1]), a[0], b[0]) for i, a in enumerate(hues) for b in hues[i + 1:]) if len(hues) > 1 else (999, "", "")
    contrasts = {name: round(contrast(hue, PAPER), 2) for name, hue in hues}
    white_text = {name: round(contrast("#ffffff", hue), 2) for name, hue in hues}

    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 420" role="img" aria-labelledby="walk-title walk-desc">']
    parts.append('<title id="walk-title">The anchor graph, walked</title>')
    parts.append('<desc id="walk-desc">%d anchors the run visited, numbered in walk order, in their categories; %d neighbours they touch; drawn from the DADA anchor graph of %d nodes.</desc>' % (len(visited), len(neighbours), len(nodes)))
    def curve(e):
        a, b = pos[e["from"]], pos[e["to"]]
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = math.hypot(dx, dy) or 1
        sign = 1 if (len(e["from"]) + len(e["to"])) % 2 == 0 else -1
        bow = 0.22 * length * sign
        cx, cy = mx - dy / length * bow, my + dx / length * bow
        return 'M%.1f %.1fQ%.1f %.1f %.1f %.1f' % (a[0], a[1], cx, cy, b[0], b[1])

    for e in drawn_edges:
        if e in walk_edges:
            continue
        dash = ' stroke-dasharray="2 4" stroke-opacity=".7"' if e["dotted"] else ' stroke-opacity=".28"'
        parts.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.1"%s/>' % (curve(e), INK, dash))
    for e in walk_edges:
        dash = ' stroke-dasharray="6 5"' if e["dotted"] else ""
        parts.append('<path d="%s" fill="none" stroke="%s" stroke-width="3.5" stroke-linecap="round"%s/>' % (curve(e), INK, dash))
    for nid in neighbours:
        x, y = pos[nid]
        hue = nodes[nid]["hue"]
        parts.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="%s" stroke="%s" stroke-width="1"/>' % (x, y, hue, PAPER))
    for index, (nid, _, _) in enumerate(WALK, start=1):
        x, y = pos[nid]
        hue = nodes[nid]["hue"]
        parts.append('<circle cx="%.1f" cy="%.1f" r="25" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, PAPER, PAPER))
        parts.append('<circle cx="%.1f" cy="%.1f" r="20" fill="%s" stroke="%s" stroke-width="2.5"/>' % (x, y, hue, INK))
        parts.append('<text x="%.1f" y="%.1f" text-anchor="middle" dominant-baseline="central" font-family="Georgia,Palatino,serif" font-size="23" font-weight="700" fill="#ffffff">%d</text>' % (x, y + 1, index))
    seat_files, landing_seats = seat_ring_parts(parts, 300.0, 210.0, 292.0, 200.0, 13)
    parts.append("</svg>")
    ring = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 420" role="img" aria-label="%d critic seats; the four of this landing in red"><title>%d critic seats</title>' % (len(seat_files), len(seat_files))]
    seat_ring_parts(ring, 300.0, 210.0, 292.0, 200.0, 40)
    ring.append("</svg>")
    OUT_RING.write_text("\n".join(ring) + "\n", encoding="utf-8")
    OUT_SVG.write_text("\n".join(parts) + "\n", encoding="utf-8")

    manifest = {
        "graph_nodes": len(nodes),
        "graph_edges": len(edges),
        "visited": len(visited),
        "neighbours": len(neighbours),
        "drawn_edges": len(drawn_edges),
        "walk_edges": len(walk_edges),
        "walk_order": [{"n": i, "id": nid, "label": label, "category": cat(nid)[0]} for i, (nid, label, _) in enumerate(WALK, start=1)],
        "palette": {name: {"hex": hue, "contrast_on_paper": contrasts[name], "white_text_contrast": white_text[name]} for name, hue in hues},
        "min_pairwise_delta_e": round(min_de[0], 1),
        "min_pairwise_pair": [min_de[1], min_de[2]],
        "seats": len(seat_files),
        "landing_seats": sorted(landing_seats),
        "neutral_context": NEUTRAL,
        "neutral_contrast_on_paper": round(contrast(NEUTRAL, PAPER), 2),
    }
    OUT_JSON.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: manifest[k] for k in ("graph_nodes", "graph_edges", "visited", "neighbours", "drawn_edges", "walk_edges", "min_pairwise_delta_e", "min_pairwise_pair")}, ensure_ascii=False))
    print(json.dumps(manifest["palette"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
