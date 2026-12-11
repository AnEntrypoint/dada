#!/usr/bin/env python3
import argparse, re, sys

EDGE = re.compile(r'(\w+)\s*(-->|-\.->)\s*(?:\|([^|]{0,120})\|\s*)?(\w+)')
NODE = re.compile(r'(\w+)\["([^"]+)"\](?:::([\w]+))?')

def parse(path):
    text = open(path, encoding='utf-8').read()
    nodes, edges = {}, []
    for m in NODE.finditer(text):
        nodes[m.group(1)] = (m.group(2), m.group(3) or '')
    for line in text.splitlines():
        if '["' in line:
            continue
        for m in EDGE.finditer(line):
            edges.append({'from': m.group(1), 'to': m.group(4),
                          'label': (m.group(3) or '').strip(),
                          'dotted': m.group(2).startswith('-.'), 'line': line.strip()})
    return nodes, edges

def main():
    ap = argparse.ArgumentParser(description='Compute the Frontier from the anchor graph: unvisited neighbours of the visited anchors, both directions, dotted included. Exit 1 on an unknown visited id; with --check also exit 1 while any candidate remains.')
    ap.add_argument('--graph', default='skills/dada/references/anchor-graph.md')
    ap.add_argument('--visited', required=True, help='comma-separated node ids already visited')
    ap.add_argument('--format', choices=['plain', 'table'], default='plain')
    ap.add_argument('--check', action='store_true', help='exit 1 while the frontier is non-empty')
    a = ap.parse_args()
    nodes, edges = parse(a.graph)
    visited = [v.strip() for v in a.visited.split(',') if v.strip()]
    unknown = [v for v in visited if v not in nodes]
    if unknown:
        print('unknown node id(s): ' + ', '.join(unknown), file=sys.stderr)
        return 1
    vset = set(visited)
    frontier = {}
    for e in edges:
        if e['from'] in vset and e['to'] not in vset:
            frontier.setdefault(e['to'], []).append(('outgoing' + (' dotted' if e['dotted'] else ''), e))
        if e['to'] in vset and e['from'] not in vset:
            frontier.setdefault(e['from'], []).append(('incoming' + (' dotted' if e['dotted'] else ''), e))
    rows = []
    for nid in sorted(frontier):
        label, cls = nodes.get(nid, ('?', '?'))
        vias = frontier[nid]
        parts = []
        for d, e in vias[:3]:
            other = e['from'] if d.startswith('out') else e['to']
            parts.append(d + ' |' + e['label'] + '| ' + nodes.get(other, ('?',))[0])
        rows.append((nid, label, cls, len(vias), '; '.join(parts)))
    if a.format == 'table':
        print('| Candidate | Reached via (edge label, direction) | From anchor |')
        print('|---|---|---|')
        for nid, label, cls, n, via in rows:
            print('| ' + label + ' (`' + nid + '`) | ' + via + ' | ' + via.split(';')[0].rsplit('|', 1)[-1].strip() + ' |')
    else:
        for nid, label, cls, n, via in rows:
            print(nid + chr(9) + label + chr(9) + cls + chr(9) + 'via ' + via + ' (' + str(n) + ' edge(s))')
    print('# ' + str(len(rows)) + ' frontier candidates from ' + str(len(visited)) + ' visited anchors (' + str(len(nodes)) + ' nodes, ' + str(len(edges)) + ' edges in graph)', file=sys.stderr)
    return 1 if a.check and rows else 0

if __name__ == '__main__':
    sys.exit(main())
