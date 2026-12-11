import pathlib, re
ROOT=pathlib.Path('web')
def sub(path, old, new, n=1):
    p=ROOT/path; t=p.read_text(); c=t.count(old)
    assert c==n, f'{path}: count {c} != {n} for {old[:70]!r}'
    p.write_text(t.replace(old,new)); print(f'OK {path}: {old[:55]!r} x{c}')
# Cairo F3 citations in what legend
sub('what/index.html','(TANIZAKI; ESCOBAR FROM THE PLURIVERSE)','(<a href="https://en.wikipedia.org/wiki/In_Praise_of_Shadows">TANIZAKI</a>; <a href="https://en.wikipedia.org/wiki/Arturo_Escobar">ESCOBAR</a> FROM THE PLURIVERSE)')
sub('what/index.html','1 BY BLACK DESIGNERS: \u201cANTHOLOGY OF BLACKNESS: THE STATE OF BLACK DESIGN\u201d','1 BY BLACK DESIGNERS: <a href="https://github.com/AnEntrypoint/dada/blob/main/skills/dada/references/anchor-graph.md#L115">\u201cANTHOLOGY OF BLACKNESS: THE STATE OF BLACK DESIGN\u201d</a>')
# Shklovsky F1/F2 specimen variation
sub('range/index.html','<figcaption><b>Identity</b> \u2014 one mark, recognised in every room it enters; the traversal starts there.</figcaption>','<figcaption>One mark, recognised in every room it enters; the traversal starts there.</figcaption>')
regex_old='<figure class="specimen specimen--poster"><img src="../assets/make-break-remake-v2-720.webp" width="720" height="480" loading="lazy" decoding="async" alt="MAKE, BREAK and REMAKE as layered paper letterforms interrupted by a red plane."><figcaption><b>Posters:</b> one image, read at three metres; type is the picture.</figcaption></figure>'
sub('range/index.html',regex_old,'<figure class="specimen specimen--poster"><p class="poster-frame"><img src="../assets/make-break-remake-v2-720.webp" width="720" height="480" loading="lazy" decoding="async" alt="MAKE, BREAK and REMAKE as layered paper letterforms interrupted by a red plane."><span class="poster-cap">Posters: one image, read at three metres; type is the picture.</span></p></figure>')
sub('range/index.html','<figure class="specimen specimen--editorial"><p class="ed-head">','<figure class="specimen specimen--editorial"><p class="ed-kicker">Editorial</p><p class="ed-head">')
sub('range/index.html','The measure is a column; the column is the argument.</p><figcaption><b>Editorial.</b> The grid serves the reading order, and the reading order is the traversal.</figcaption>','The measure is a column; the column is the argument. The grid serves the reading order, and the reading order is the traversal.</p>')
sub('range/index.html','<p class="ui-bar" aria-hidden="true"><span class="ui-word">DADA<i>*</i></span><span class="ui-link">What you get</span><span class="ui-pill">Install \u2193</span></p><figcaption><b>Interfaces</b> \u2014 the navigation is the interface; one obvious action, kept in the same place.</figcaption>','<p class="trav-bars" aria-hidden="true"><span>Brief</span><span>Make</span><span>Check</span></p><figcaption><b>Interfaces</b> \u2014 the same three moves at every size, with one obvious action kept in the same place.</figcaption>')
# CSS: delete ui-* rules, recrop poster, add new specimen forms + grain over picture
p=pathlib.Path('web/style.css'); t=p.read_text()
t2,c=re.subn(r'\.(ui-bar|ui-word|ui-link|ui-pill)[^{]*\{[^}]*\}', '', t); print('ui rules removed:', c); assert c>=4
t=t2
assert 'object-position:center 30%' in t
t=t.replace('object-position:center 30%','object-position:center 12%')
add='''
/* max2 M35. */
.poster-frame{position:relative;margin:0}
.poster-cap{position:absolute;left:0;bottom:0;background:var(--ink);color:var(--paper);font:13px/1.6 var(--mono);letter-spacing:.035em;padding:8px 14px;max-width:100%}
.ed-kicker{font:13px/1.6 var(--mono);letter-spacing:.035em;color:var(--muted);margin:0 0 6px}
.trav-bars{display:grid;gap:8px;margin:0}
.trav-bars span{border:1px solid var(--rule);padding:10px 14px;font:13px/1.6 var(--mono);letter-spacing:.035em;min-height:44px;display:flex;align-items:center}
.trav-bars span:nth-child(1){width:55%}
.trav-bars span:nth-child(2){width:75%}
.trav-bars span:nth-child(3){width:95%}
.hero-art picture{position:relative}
.hero-art picture::after{content:"";position:absolute;inset:0;background-image:var(--grain2);background-size:160px 160px;pointer-events:none}
'''
assert 'M35' not in t
t=t.rstrip()+"\n"+add
p.write_text(t)
print('ALL M35 OK')
