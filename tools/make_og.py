#!/usr/bin/env python3
"""Generate web/assets/og.jpg (1200x630 social card) from the master sculpture PNG.

Composites the transparent artwork on the paper ground #f2efe6 at 590px height,
centred. Replaces the 2.5MB PNG previously used as og:image (81KB result).
Usage: python3 tools/make_og.py [--src web/assets/make-break-remake-v2.png] [--out web/assets/og.jpg]
"""
import argparse
from PIL import Image

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default='web/assets/make-break-remake-v2.png')
    ap.add_argument('--out', default='web/assets/og.jpg')
    a = ap.parse_args()
    im = Image.open(a.src).convert('RGBA')
    canvas = Image.new('RGB', (1200, 630), (242, 239, 230))
    h = 590; w = round(h * im.width / im.height)
    sc = im.resize((w, h), Image.LANCZOS)
    canvas.paste(sc, ((1200 - w) // 2, (630 - h) // 2), sc)
    canvas.save(a.out, quality=82, optimize=True)
    print('wrote', a.out)

if __name__ == '__main__':
    main()
