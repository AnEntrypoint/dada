#!/usr/bin/env python3
"""Measure concept art and print a draft palette and style numbers (standard library only).

usage: theme_from_art.py IMAGE.png [IMAGE2.png ...] [--colors 12] [--json out.json]

Reads 8-bit non-interlaced PNG (RGB, RGBA, grey) with zlib. Samples at most ~90k pixels,
median-cut quantises to N colours, and reports for the whole set:
  palette (hex, share, hsl), ink share (pixels darker than L<0.16), warm share (hue 0-60 / 330-360),
  saturation mean, lightness mean, and an edge density (share of sampled neighbours that differ by > 0.25 L).
Numbers are measurements of the art, not taste: a theme file quotes them and a critic can re-run this.
"""
import sys, zlib, struct, json, colorsys, argparse


def read_png(path):
    d = open(path, 'rb').read()
    if d[:8] != b'\x89PNG\r\n\x1a\n':
        raise SystemExit(f'{path}: not a PNG')
    pos, idat, ihdr, plte = 8, b'', None, None
    while pos < len(d):
        n, t = struct.unpack('>I4s', d[pos:pos + 8])
        c = d[pos + 8:pos + 8 + n]
        if t == b'IHDR': ihdr = struct.unpack('>IIBBBBB', c)
        elif t == b'PLTE': plte = c
        elif t == b'IDAT': idat += c
        pos += 12 + n
    w, h, depth, ctype, _, _, interlace = ihdr
    if depth != 8 or interlace:
        raise SystemExit(f'{path}: only 8-bit non-interlaced PNG supported (got depth {depth}, interlace {interlace})')
    ch = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[ctype]
    raw = zlib.decompress(idat)
    stride = w * ch
    out, prev = [], bytearray(stride)
    p = 0
    for _ in range(h):
        f = raw[p]; line = bytearray(raw[p + 1:p + 1 + stride]); p += 1 + stride
        if f == 1:
            for i in range(ch, stride): line[i] = (line[i] + line[i - ch]) & 255
        elif f == 2:
            for i in range(stride): line[i] = (line[i] + prev[i]) & 255
        elif f == 3:
            for i in range(stride):
                a = line[i - ch] if i >= ch else 0
                line[i] = (line[i] + ((a + prev[i]) >> 1)) & 255
        elif f == 4:
            for i in range(stride):
                a = line[i - ch] if i >= ch else 0; b = prev[i]; c = prev[i - ch] if i >= ch else 0
                pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
                pr = a if pa <= pb and pa <= pc else (b if pb <= pc else c)
                line[i] = (line[i] + pr) & 255
        out.append(line); prev = line
    def px(row, x):
        if ctype == 2: return tuple(row[x * 3:x * 3 + 3])
        if ctype == 6: return tuple(row[x * 4:x * 4 + 3])
        if ctype == 0: return (row[x],) * 3
        if ctype == 4: return (row[x * 2],) * 3
        i = row[x]; return tuple(plte[i * 3:i * 3 + 3])
    return w, h, out, px


def sample(path, budget=90000):
    w, h, rows, px = read_png(path)
    step = max(1, int(((w * h) / budget) ** 0.5))
    pts, grid = [], []
    for y in range(0, h, step):
        r = rows[y]; g = []
        for x in range(0, w, step):
            c = px(r, x); pts.append(c); g.append(c)
        grid.append(g)
    return pts, grid


def lum(c): return (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255


def median_cut(pts, n):
    boxes = [pts]
    while len(boxes) < n:
        rngof = lambda b: max(max(p[i] for p in b) - min(p[i] for p in b) for i in range(3)) * (len(b) ** 0.5)
        boxes.sort(key=lambda b: -rngof(b))
        b = boxes.pop(0)
        if len(b) < 2: boxes.append(b); break
        rng = [max(p[i] for p in b) - min(p[i] for p in b) for i in range(3)]
        ax = rng.index(max(rng)); b.sort(key=lambda p: p[ax]); m = len(b) // 2
        boxes += [b[:m], b[m:]]
    res = []
    for b in boxes:
        c = tuple(sum(p[i] for p in b) // len(b) for i in range(3))
        res.append((c, len(b)))
    return res


def reshare(pts, pal):
    cnt = [0] * len(pal)
    for p in pts:
        cnt[min(range(len(pal)), key=lambda i: sum((p[k] - pal[i][0][k]) ** 2 for k in range(3)))] += 1
    return [(pal[i][0], cnt[i]) for i in range(len(pal))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('images', nargs='+'); ap.add_argument('--colors', type=int, default=12)
    ap.add_argument('--json'); a = ap.parse_args()
    pts, edges, comps = [], 0, 0
    for p in a.images:
        s, g = sample(p); pts += s
        for y in range(len(g) - 1):
            for x in range(len(g[0]) - 1):
                for q in (g[y][x + 1], g[y + 1][x]):
                    comps += 1
                    if abs(lum(g[y][x]) - lum(q)) > 0.25: edges += 1
    n = len(pts)
    pal = sorted(reshare(pts[::7], median_cut(pts, a.colors)), key=lambda t: lum(t[0]))
    n7 = len(pts[::7])
    hexs = lambda c: '#%02x%02x%02x' % c
    ink = sum(1 for c in pts if lum(c) < 0.16) / n
    hsl = [colorsys.rgb_to_hls(*(v / 255 for v in c)) for c in pts]
    warm = sum(1 for h, l, s in hsl if (h < 60 / 360 or h > 330 / 360) and s > 0.15 and l > 0.1) / n
    out = {'images': a.images, 'samples': n,
           'palette': [{'hex': hexs(c), 'share': round(k / n7, 3), 'L': round(lum(c), 3),
                        'S': round(colorsys.rgb_to_hls(*(v / 255 for v in c))[2], 3)} for c, k in pal],
           'ink_share': round(ink, 3), 'warm_share': round(warm, 3),
           'mean_L': round(sum(lum(c) for c in pts) / n, 3),
           'mean_S': round(sum(s for h, l, s in hsl) / n, 3),
           'edge_density': round(edges / comps, 3)}
    out['roles'] = {'ink': out['palette'][0]['hex'], 'paper': out['palette'][-1]['hex'],
                    'accent': max((e for e in out['palette'] if 0.25 < e['L'] < 0.75), key=lambda e: e['S'] * (0.3 + e['share']))['hex']}
    print(json.dumps(out, indent=2))
    if a.json: open(a.json, 'w').write(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    main()
