#!/usr/bin/env python3
import argparse, importlib.util, json, re, sys
from pathlib import Path

STATUS = re.compile(r'\b(OPEN|DEFERRED|TAKEN)\b')
MOVE_REF = re.compile(r'\b(M\d+)\b')
BACKTICK = re.compile(r'`([^`]+)`')
TRIGGER = re.compile(r'\b(until|when|after|once|resume|revisit|trigger|owner|returns|lands|ships|follow-up|next run)\b', re.I)

def load_frontier_parser():
    here = Path(__file__).resolve().parent
    spec = importlib.util.spec_from_file_location('dada_frontier', here / 'frontier.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def split_row(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]

def match_label(text, labels_by_length):
    cleaned = BACKTICK.sub(r'\1', text).strip()
    if cleaned in labels_by_length['exact']:
        return labels_by_length['exact'][cleaned]
    for label, nid in labels_by_length['longest_first']:
        if label and label in cleaned:
            return nid
    return None

def label_index(nodes):
    exact = {}
    for nid, (label, _cls) in nodes.items():
        exact.setdefault(label, nid)
    return {'exact': exact, 'longest_first': sorted(exact.items(), key=lambda kv: -len(kv[0]))}

def frontier_rows(lines):
    rows = []
    for line in lines:
        if not line.lstrip().startswith('|'):
            continue
        cells = split_row(line)
        if len(cells) < 2 or cells[0].startswith('Candidate') or cells[0].startswith('Item') or set(cells[0]) <= {'-', ' '}:
            continue
        status_at = None
        for idx in range(len(cells) - 1, -1, -1):
            m = STATUS.search(cells[idx])
            if m:
                status_at = (idx, m)
                break
        if status_at is None:
            continue
        idx, m = status_at
        tail = ' '.join([cells[idx][m.end():]] + cells[idx + 1:]).strip(' ()')
        move = None
        if m.group(1) == 'TAKEN':
            found = MOVE_REF.search(' '.join(cells))
            move = found.group(1) if found else None
        rows.append({'cells': cells, 'candidate': cells[0], 'status': m.group(1), 'tail': tail, 'move': move})
    return rows

def row_node_id(row, nodes, labels_by_length):
    for token in BACKTICK.findall(row['candidate']):
        if token.strip() in nodes:
            return token.strip()
    return match_label(row['candidate'], labels_by_length)

def backtick_unknowns(row, nodes):
    return [t.strip() for t in BACKTICK.findall(row['candidate']) if t.strip() not in nodes and re.fullmatch(r'[A-Za-z][\w-]*', t.strip())]

def frontier_section_lines(lines):
    starts = [i for i, line in enumerate(lines) if re.match(r'^##\s', line) and 'frontier' in line.lower()]
    if not starts:
        return lines
    start = starts[-1] + 1
    end = len(lines)
    for i in range(start, len(lines)):
        if re.match(r'^##\s', lines[i]):
            end = i
            break
    return lines[start:end]

def visited_from_ledger(lines, nodes, labels_by_length):
    visited = set()
    inside = False
    for line in lines:
        if re.match(r'^##\s', line):
            inside = 'anchor ledger' in line.lower()
            continue
        if inside and line.lstrip().startswith('|'):
            cells = split_row(line)
            if not cells or cells[0].startswith('---') or 'anchor' in cells[0].lower():
                continue
            hit = None
            for token in BACKTICK.findall(cells[0]):
                if token.strip() in nodes:
                    hit = token.strip()
                    break
            matched = hit or match_label(cells[0], labels_by_length)
            if matched and len(cells) > 1 and cells[-1]:
                visited.add(matched)
    return visited

def visited_from_anchors_lines(lines, nodes, labels_by_length):
    visited = set()
    for line in lines:
        if not re.match(r'^\s*Anchors\s*:', line):
            continue
        for segment in line.split(':', 1)[1].split('|'):
            cleaned = re.sub(r'\b(Stance|Rule|Breaker|Counterpoint|System|Canon|Reason|Welcome|Critic|Lens|Method|Adaptation|Catalog)\b', '', segment.strip(), count=1).strip()
            cleaned = re.sub(r'\s*\(.*$', '', cleaned).strip()
            hit = None
            for token in BACKTICK.findall(cleaned):
                if token.strip() in nodes:
                    hit = token.strip()
                    break
            matched = hit or match_label(cleaned, labels_by_length)
            if matched:
                visited.add(matched)
    return visited

def neighbours(visited, edges):
    found = {}
    for e in edges:
        if e['from'] in visited and e['to'] not in visited:
            found.setdefault(e['to'], []).append(e)
        if e['to'] in visited and e['from'] not in visited:
            found.setdefault(e['from'], []).append(e)
    return found

def main():
    ap = argparse.ArgumentParser(description='Recompute the DADA Frontier from the anchor graph and refuse closure while any candidate is OPEN or undispositioned.')
    ap.add_argument('--log', default='DESIGN-LOG.md')
    ap.add_argument('--graph', default=None)
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--resume', action='store_true', help='print the next candidates to spend')
    a = ap.parse_args()
    here = Path(__file__).resolve().parent
    graph = Path(a.graph) if a.graph else (here.parent / 'references' / 'anchor-graph.md')
    if not graph.is_file():
        graph = Path('skills/dada/references/anchor-graph.md')
    log_path = Path(a.log)
    failures, warnings = [], []
    reported_open = set()
    if not log_path.is_file():
        failures.append('log not found: ' + str(log_path))
        text = ''
    else:
        text = log_path.read_text(encoding='utf-8')
    lines = text.splitlines()
    nodes, edges = load_frontier_parser().parse(str(graph))
    labels_by_length = label_index(nodes)
    rows = frontier_rows(frontier_section_lines(lines))
    for row in rows:
        row['id'] = row_node_id(row, nodes, labels_by_length)
        unknown = backtick_unknowns(row, nodes)
        if unknown and row['id'] is None:
            failures.append('frontier candidate names unknown node id(s) ' + ', '.join(unknown) + ': ' + row['candidate'][:80])
    if not rows:
        failures.append('no Frontier table rows found in the log')
    visited = visited_from_ledger(lines, nodes, labels_by_length) | visited_from_anchors_lines(lines, nodes, labels_by_length)
    if not visited:
        failures.append('no visited anchors derivable from the Anchor Ledger or Decision Record Anchors lines')
    move_headings = set(re.findall(r'^##\s+Move\s+(M\d+)\b', text, re.M))
    by_id = {}
    for row in rows:
        if row['id']:
            by_id.setdefault(row['id'], []).append(row)
    for nid, group in by_id.items():
        if len({r['status'] for r in group}) > 1:
            failures.append('candidate ' + nid + ' appears with conflicting statuses: ' + ', '.join(r['status'] for r in group))
    for row in rows:
        name = row['id'] or row['candidate'][:60]
        if row['status'] == 'OPEN':
            failures.append('OPEN candidate unspent: ' + name)
            if row['id']:
                reported_open.add(row['id'])
        elif row['status'] == 'DEFERRED':
            if len(row['tail']) < 20:
                failures.append('DEFERRED candidate reason too thin to resume from (' + str(len(row['tail'])) + ' chars): ' + name)
            elif not TRIGGER.search(row['tail']):
                warnings.append('DEFERRED candidate names no resume trigger (until/when/after/resume/owner): ' + name)
        elif row['status'] == 'TAKEN':
            if not row['move']:
                failures.append('TAKEN candidate names no move: ' + name)
            elif row['move'] not in move_headings:
                failures.append('TAKEN candidate move ' + row['move'] + ' has no Decision Record heading: ' + name)
    reached = neighbours(visited, edges)
    for nid in sorted(reached):
        group = by_id.get(nid, [])
        dotted = any(e['dotted'] for e in reached[nid])
        if not group:
            failures.append(('dotted edge undispositioned (S5): ' if dotted else 'graph-reachable candidate missing from the log Frontier: ') + nid + ' (' + nodes.get(nid, ('?',))[0] + ')')
        elif all(r['status'] == 'OPEN' for r in group) and nid not in reported_open:
            failures.append(('OPEN dotted candidate (S5): ' if dotted else 'OPEN candidate: ') + nid)
    for nid in sorted(set(by_id) & visited):
        warnings.append('frontier row for already-visited anchor (stale row?): ' + nid)
    complete = not failures
    counts = {s: sum(1 for r in rows if r['status'] == s) for s in ('OPEN', 'DEFERRED', 'TAKEN')}
    if a.json:
        print(json.dumps({'complete': complete, 'visited': sorted(visited), 'visited_count': len(visited), 'graph_nodes': len(nodes), 'counts': counts, 'failures': failures, 'warnings': warnings, 'frontier': [{'candidate': r['candidate'], 'id': r['id'], 'status': r['status'], 'tail': r['tail'], 'move': r['move']} for r in rows]}, indent=1))
    elif a.resume:
        print('next candidates, in log order:')
        for r in rows:
            if r['status'] == 'OPEN':
                print('- ' + (r['id'] or r['candidate']) + ' | ' + ' | '.join(r['cells'][1:3]))
        for nid in sorted(reached):
            if nid not in by_id:
                print('- ' + nid + ' | ' + nodes.get(nid, ('?',))[0] + ' | graph-reachable, no log row yet')
        print('visited ' + str(len(visited)) + ' of ' + str(len(nodes)) + ' anchors; open ' + str(counts['OPEN']) + ', deferred ' + str(counts['DEFERRED']) + ', taken ' + str(counts['TAKEN']) + '; failures ' + str(len(failures)))
    else:
        print(('WALK CLOSED' if complete else 'WALK NOT CLOSED') + ': ' + str(len(visited)) + ' visited anchors of ' + str(len(nodes)) + '; frontier open ' + str(counts['OPEN']) + ', deferred ' + str(counts['DEFERRED']) + ', taken ' + str(counts['TAKEN']))
        for f in failures:
            print('FAIL ' + f)
        for w in warnings:
            print('WARN ' + w)
        if complete:
            print('note: this certifies graph closure (S1, S5) only; S2, S3 and S4 still need their panel and measurement evidence in the log')
    return 0 if complete else 1

if __name__ == '__main__':
    sys.exit(main())
