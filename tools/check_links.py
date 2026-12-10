#!/usr/bin/env python3
"""Check web page links against the repo they point into. Stdlib only.

For every .html page under --web (default: web/, recursive; a file path also works):
1. #L<line> links into skills/dada/references/anchor-graph.md: line must exist;
   authority-named link text must appear (surname) on that line; node-id links
   ("line N") must land on a graph node line.
2. Blob links (github.com/<o>/<r>/blob/main/<path>): path must exist in tree.
3. In-page href="#id": id must exist on that page.
4. og:image / twitter:image assets (…/assets/<file>): file must exist under web/.
5. Local relative src/href (./assets/…, ../style.css): must resolve from the page.
Exit 1 with FAIL lines if anything is broken. Run: python3 tools/check_links.py
"""
import argparse, glob, os, re, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--web', default='web', help='site dir (recursive *.html) or a single file')
    ap.add_argument('--root', default='.')
    ap.add_argument('--graph', default='skills/dada/references/anchor-graph.md')
    a = ap.parse_args()
    pages = [a.web] if os.path.isfile(a.web) else sorted(glob.glob(os.path.join(a.web, '**', '*.html'), recursive=True))
    if not pages:
        print(f'FAIL no pages found under {a.web}'); return 1
    glines = open(a.graph, encoding='utf-8').read().splitlines()
    webroot = os.path.dirname(os.path.abspath(pages[0])) if len(pages) == 1 and os.path.isfile(a.web) else os.path.abspath(a.web)
    bad = []
    def fail(msg): bad.append(msg)
    for page in pages:
        html = open(page, encoding='utf-8').read()
        tag = os.path.relpath(page, a.root)
        for m in re.finditer(r'href="https://github\.com/[^"]*anchor-graph\.md#L(\d+)"[^>]*>(.*?)</a>', html, re.S):
            n = int(m.group(1)); text = re.sub(r'<[^>]+>', ' ', m.group(2)); text = re.sub(r'\s+', ' ', text).strip()
            if n < 1 or n > len(glines):
                fail(f'{tag}: anchor-graph.md#L{n} out of range ({len(glines)} lines)'); continue
            line = glines[n-1]
            if text.startswith('line '):
                if '["' not in line and ':::' not in line:
                    fail(f'{tag}: L{n} node-id target is not a node line: {line[:80]}')
            elif text.split()[-1].lower() not in line.lower() and text.lower() not in line.lower():
                fail(f'{tag}: L{n} "{text}" surname missing on target line: {line[:120]}')
        for m in re.finditer(r'href="https://github\.com/[^/]+/[^/]+/blob/main/([^"#]+)(?:#[^"]*)?"', html):
            if not os.path.exists(os.path.join(a.root, m.group(1))):
                fail(f'{tag}: blob link target missing in tree: {m.group(1)}')
        ids = set(re.findall(r'id="([^"]+)"', html))
        for m in re.finditer(r'href="#([^"]+)"', html):
            if m.group(1) and m.group(1) not in ids:
                fail(f'{tag}: in-page anchor #{m.group(1)} has no matching id')
        for m in re.finditer(r'(?:og:image|twitter:image)[^>]*content="([^"]+)"', html):
            url = m.group(1)
            i = url.find('assets/')
            if i >= 0 and not os.path.exists(os.path.join(webroot, url[i:])):
                fail(f'{tag}: social image asset missing under web/: {url[i:]}')
        for m in re.finditer(r'(?:src|href)="((?:\./|\.\./)[^"]+)"', html):
            target = m.group(1).split('#')[0].split('?')[0]
            if target and not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(page), target))):
                fail(f'{tag}: local link does not resolve: {target}')
    if bad:
        print(f'FAIL {len(bad)} link(s):')
        for b in bad: print(' -', b)
        return 1
    print(f'OK links: {len(pages)} page(s) checked ({a.web})')
    return 0

if __name__ == '__main__':
    sys.exit(main())
