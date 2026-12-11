#!/usr/bin/env python3
"""Exit 0 only when the motion cross preset reports total 0 at every width."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--web', default=str(ROOT / 'web'))
    ap.add_argument('--widths', default='375,390,900')
    a = ap.parse_args()
    widths = [w for w in a.widths.split(',') if w]
    out = subprocess.run(
        [sys.executable, str(ROOT / 'tools' / 'measure.py'), '--preset', 'cross',
         '--widths', a.widths, '--web', a.web],
        capture_output=True, text=True).stdout
    rows = [json.loads(line[len('cross: '):]) for line in out.splitlines() if line.startswith('cross: ')]
    failed = [r for r in rows if 'error' in r or r.get('total', 1) != 0]
    for r in rows:
        print(f"w={r.get('w')} total={r.get('total', 'ERR')} " + ' '.join(
            f"{v['n']}:{v.get('visBad', '-')}" for v in r.get('words', [])))
    if len(rows) != len(widths) or failed:
        print(f"FAIL: {len(failed)} of {len(widths)} widths not total 0")
        return 1
    print(f"PASS: motion cross total 0 at {', '.join(widths)}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
