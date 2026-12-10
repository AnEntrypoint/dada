"""Remove earlier exact-duplicate CSS rules (same media context, selector and body).
Safe: an identical later copy still applies, so deleting the earlier one cannot
change any computed value. Rules inside @keyframes/@at blocks are never touched.
Dry-run by default; --apply writes web/style.css.
"""
import re, sys
path = 'web/style.css'
css = open(path).read()
rules = []  # (media_tuple, selector, body, start, end)
stack = []  # ('media', q) | ('at', q) | ('rule', sel, media, body_start, sel_start)
prelude_start = 0; pos = 0; n = len(css)
def skip_trivia(i):
    while i < n:
        if css[i] in ' \t\r\n': i += 1
        elif css.startswith('/*', i):
            e = css.find('*/', i); i = (e + 2 if e != -1 else n)
        else: break
    return i
while pos < n:
    if css.startswith('/*', pos):
        e = css.find('*/', pos); pos = (e + 2 if e != -1 else n); continue
    ch = css[pos]
    if ch == '{':
        prelude = re.sub(r'/\*.*?\*/', '', css[prelude_start:pos], flags=re.S).strip()
        cur_media = tuple(s[1] for s in stack if s[0] == 'media')
        if prelude.startswith('@media'):
            stack.append(('media', prelude))
        elif prelude.startswith('@'):
            stack.append(('at', prelude))
        else:
            stack.append(('rule', prelude, cur_media, pos + 1, skip_trivia(prelude_start)))
        prelude_start = pos + 1; pos += 1; continue
    if ch == '}':
        if stack:
            top = stack.pop()
            if top[0] == 'rule' and not any(s[0] == 'at' for s in stack):
                rules.append((top[2], top[1], css[top[3]:pos].strip(), top[4], pos + 1))
        prelude_start = pos + 1; pos += 1; continue
    pos += 1
print('rules parsed (excl. @-block interiors):', len(rules))
seen = {}; dups = []
for idx, (media, sel, body, s, e) in enumerate(rules):
    key = (media, sel, body)
    if key in seen: dups.append((seen[key], idx, media, sel))
    seen[key] = idx
print('exact duplicate rules:', len(dups))
for a, b, media, sel in dups: print(f'  dup #{a} == #{b} media={media} sel={sel[:70]}')
if '--apply' in sys.argv and dups:
    spans = sorted((rules[a][3], rules[a][4]) for a, b, _, _ in dups)
    out = []; last = 0
    for s, e in spans: out.append(css[last:s]); last = e
    out.append(css[last:])
    new = ''.join(out)
    open(path, 'w').write(new)
    print(f'applied: removed {len(spans)} earlier-duplicate rules; {len(css)} -> {len(new)} bytes')
