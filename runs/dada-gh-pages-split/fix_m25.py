import re
def load(p): return open(p).read()
def save(p,h): open(p,'w').write(h)
def rep(h,old,new,label):
    assert h.count(old)==1, (label,h.count(old),old[:70])
    return h.replace(old,new)
# --- masthead nav per page ---
pages = {
 'web/index.html':'',
 'web/what/index.html':'../',
 'web/range/index.html':'../',
 'web/install/index.html':'../',
}
for p,prefix in pages.items():
    h=load(p)
    old_nav = f'<nav aria-label="Main navigation"><a href="{prefix}what/">What you get</a><a class="pill" href="{prefix}install/">'
    if h.count(old_nav)!=1:
        assert 'Where it applies' in h, (p,'nav neither old nor new')
        print('nav already fixed:',p); continue
    cur = p.split('/')[1] if '/' in p[1:] else ''
    def navlink(kind,label,cls=None):
        # kind: what/range/install
        href = prefix + kind + '/'
        if kind==cur:
            if cls=='pill': return f'<span class="pill" aria-current="page">{label}</span>'
            return f'<span aria-current="page">{label}</span>'
        if cls=='pill': return f'<a class="pill" href="{href}">{label}</a>'
        return f'<a href="{href}">{label}</a>'
    new_nav = ('<nav aria-label="Main navigation">'
      + navlink('what','What you get')
      + navlink('range','Where it applies')
      + navlink('install','Install the skill <span aria-hidden="true">↓</span>','pill'))
    # replace from <nav ...> through the pill </a>
    i=h.index('<nav aria-label="Main navigation">'); j=h.index('</a>', h.index('Install the skill'))+4
    h=h[:i]+new_nav+h[j:]
    save(p,h); print('nav fixed:',p,'current=',cur or 'home')
# --- range: Editorial in h1 + performed kinds ---
p='web/range/index.html'; h=load(p)
h=rep(h,'Identity. Posters.','Identity. Posters. Editorial.','range h1')
h2n=re.subn(r'<p class="range-uses">.*?</p>', '<p class="range-uses"><span>Identity</span><span>Posters</span><span>Editorial</span><span>Interfaces</span><span>Motion</span></p>', h, flags=re.S); assert h2n[1]==1, h2n[1]; h=h2n[0]
save(p,h); print('range editorial + kinds done')
# --- install: step 03 heading ---
p='web/install/index.html'; h=load(p)
m=re.search(r'<p class="install-small">03 / YOU’LL KNOW IT WORKED WHEN.*?</p>', h, re.S)
assert m, 'step03 not found'
new03='<article><h2 class="install-success-h">03 / You’ll know it worked when</h2><p class="install-small">Your agent lists <code>dada</code> as a skill, then hand it the brief above.</p></article>'
h=h[:m.start()]+new03+h[m.end():]
save(p,h); print('install step03 heading done')
# --- what: excerpt move to page end + cluster text + aria-labels ---
p='web/what/index.html'; h=load(p)
m=re.search(r'<p class="run-excerpt">.*?</p>', h, re.S); assert m, 'excerpt not found'
exc=m.group(0); h=h[:m.start()]+h[m.end():]
i=h.rindex('</section>')
h=h[:i]+exc+'\n'+h[i:]
names={'rules':'RULES','break':'BREAK','welcome':'WELCOME','lens':'LENS'}
def cltext(mm):
    return f'<div class="cl-{mm.group(1)}"><small>{mm.group(2)} · {names[mm.group(1)]}</small>'
h,n=re.subn(r'<div class="cl-(rules|break|welcome|lens)"><small>(.*?)</small>', cltext, h)
assert n==10, n
glines=open('skills/dada/references/anchor-graph.md').read().splitlines()
def aria(mm):
    full,hrefnum,text = mm.group(0), mm.group(1), mm.group(2)
    clean=re.sub(r'<[^>]+>',' ',text); clean=re.sub(r'\s+',' ',clean).strip()
    line=glines[int(hrefnum)-1]
    lm=re.search(r'\["([^"]+)"\]', line); label=lm.group(1) if lm else clean
    assert '"' not in label
    if clean.startswith('line '):
        al=f'Graph line {hrefnum}: {label}'
    else:
        al=f'{clean} — {label} (graph line {hrefnum})'
    return full.replace('>', f' aria-label="{al}">', 1) if full.count('>')==1 else full
h2=re.sub(r'<a [^>]*anchor-graph\.md#L(\d+)"[^>]*>(.*?)</a>', lambda mm: aria(mm) if mm.group(0).count('>')==1 else mm.group(0), h, flags=re.S)
# the lambda above receives groups differently; do explicit pass instead:
def aria2(mm):
    tag, num, text = mm.group(1), mm.group(2), mm.group(3)
    clean=re.sub(r'<[^>]+>',' ',text); clean=re.sub(r'\s+',' ',clean).strip()
    line=glines[int(num)-1]
    lm=re.search(r'\["([^"]+)"\]', line); label=lm.group(1) if lm else clean
    assert '"' not in label
    al = f'Graph line {num}: {label}' if clean.startswith('line ') else f'{clean} — {label} (graph line {num})'
    return tag + f' aria-label="{al}">' + text + '</a>'
h2,n2=re.subn(r'(<a [^>]*anchor-graph\.md#L(\d+)"[^>]*>)(.*?)</a>', aria2, h, flags=re.S)
print('aria-labels added:', n2)
save(p,h2); print('what excerpt/cluster/aria done')
