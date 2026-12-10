#!/usr/bin/env python3
"""Gate a theme.json: required roles, contrast (text 4.5:1, graphic 3:1; pairs overridable with text_pairs / graphic_pairs), ink darkness, signature devices, sources. Standard library only.
usage: check_theme.py theme.json [--min-devices 3]   exit 0 clean, 1 on any failure."""
import json, sys

ROLES = ['ink', 'paper', 'shade', 'light', 'accent', 'zoneA', 'zoneB', 'plate', 'text']


def rgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def lin(c): return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def L(h):
    r, g, b = (lin(v) for v in rgb(h)); return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    x, y = sorted((L(a), L(b)), reverse=True); return (x + 0.05) / (y + 0.05)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    md = 3
    if '--min-devices' in sys.argv: md = int(sys.argv[sys.argv.index('--min-devices') + 1]); args = [a for a in args if a != str(md)]
    if not args: raise SystemExit(__doc__)
    t = json.load(open(args[0])); p = t.get('palette', {}); fails = []
    for r in ROLES:
        if r not in p: fails.append(f'missing palette role {r}')
    if not fails:
        # text pairs need 4.5:1; graphic pairs (shapes, icons, large marks that carry no text) need 3:1 (WCAG 1.4.11)
        for kind, floor, pairs in (('text', 4.5, t.get('text_pairs', [['text', 'plate'], ['paper', 'ink']])), ('graphic', 3.0, t.get('graphic_pairs', [['accent', 'ink'], ['light', 'ink']]))):
            for fg, bg in pairs:
                c = ratio(p[fg], p[bg])
                print(f'contrast {kind} {fg}/{bg}: {c:.2f} (floor {floor})')
                if c < floor: fails.append(f'contrast {kind} {fg}/{bg} {c:.2f} < {floor}')
        for r in ('paper', 'light', 'accent', 'zoneA', 'zoneB', 'shade'):
            if L(p['ink']) >= L(p[r]): fails.append(f'ink not darker than {r}')
    dev = t.get('signature_devices', [])
    print(f'signature devices: {len(dev)} (need {md})')
    if len(dev) < md: fails.append(f'signature devices {len(dev)} < {md}')
    if not t.get('sources'): fails.append('no sources listed')
    for f in fails: print('FAIL', f)
    print('ok' if not fails else f'{len(fails)} failure(s)')
    sys.exit(1 if fails else 0)


main()
