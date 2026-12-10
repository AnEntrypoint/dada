#!/usr/bin/env python3
"""Check web/index.html links against the repo they point into.

1. Every #L<line> link into skills/dada/references/anchor-graph.md: the line must
   exist, and where the link text names an authority, that line must contain the
   surname (mark-link anchors). Node-id anchors ("line N") must land on a graph
   node line (contains '["' or ':::').
2. Every blob link to this repo (github.com/<owner>/<repo>/blob/main/<path>):
   the path must exist in the working tree.
3. Every in-page href="#id": the id must exist in the page.

Exit 1 with FAIL lines if anything is broken. Stdlib only.
Run: python3 tools/check_links.py [--web web/index.html] [--root .]
"""
import argparse, os, re, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--web', default='web/index.html')
    ap.add_argument('--root', default='.')
    ap.add_argument('--graph', default='skills/dada/references/anchor-graph.md')
    a = ap.parse_args()
    html = open(a.web, encoding='utf-8').read()
    glines = open(a.graph, encoding='utf-8').read().splitlines()
    bad = []
    def fail(msg): bad.append(msg)
    # 1. graph line links
    for m in re.finditer(r'href="https://github\.com/[^"]*anchor-graph\.md#L(\d+)"[^>]*>(.*?)</a>', html, re.S):
        n = int(m.group(1)); text = re.sub(r'<[^>]+>', ' ', m.group(2)); text = re.sub(r'\s+', ' ', text).strip()
        if n < 1 or n > len(glines):
            fail(f'anchor-graph.md#L{n}: line out of range ({len(glines)} lines)'); continue
        line = glines[n-1]
        if text.startswith('line '):
            if '["' not in line and ':::' not in line:
                fail(f'L{n} node-id target is not a node line: {line[:80]}')
        else:
            surname = text.split()[-1]
            if surname.lower() not in line.lower() and text.lower() not in line.lower():
                fail(f'L{n} "{text}": target line lacks surname {surname}: {line[:120]}')
    # 2. blob links resolve to files in tree
    for m in re.finditer(r'href="https://github\.com/[^/]+/[^/]+/blob/main/([^"#]+)(?:#[^"]*)?"', html):
        path = m.group(1)
        if not os.path.exists(os.path.join(a.root, path)):
            fail(f'blob link target missing in tree: {path}')
    # 3. in-page anchors
    ids = set(re.findall(r'id="([^"]+)"', html))
    for m in re.finditer(r'href="#([^"]+)"', html):
        if m.group(1) and m.group(1) not in ids:
            fail(f'in-page anchor #{m.group(1)} has no matching id')
    if bad:
        print(f'FAIL {len(bad)} link(s):')
        for b in bad: print(' -', b)
        return 1
    print(f'OK links: graph #L targets, blob paths, in-page anchors all resolve ({a.web})')
    return 0

if __name__ == '__main__':
    sys.exit(main())
