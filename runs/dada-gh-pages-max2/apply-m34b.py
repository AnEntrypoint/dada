import pathlib, re
ROOT=pathlib.Path('web')
def sub(path, old, new, n=1):
    p=ROOT/path; t=p.read_text(); c=t.count(old)
    assert c==n, f'{path}: count {c} != {n} for {old[:70]!r}'
    p.write_text(t.replace(old,new)); print(f'OK {path}: {old[:55]!r} x{c}')
def regex(path, pat, new, n=1, flags=0):
    p=ROOT/path; t=p.read_text(); t2,c=re.subn(pat,new,t,flags=flags)
    assert c==n, f'{path}: regex {c} != {n} for {pat[:60]!r}'
    p.write_text(t2); print(f'OK {path}: regex {pat[:45]!r} x{c}')
sub('install.css','.install-invitation{position:relative;min-width:0;align-self:stretch;display:flex;flex-direction:column;justify-content:space-between}',
 '.install-invitation{position:relative;min-width:0;align-self:stretch;display:flex;flex-direction:column;justify-content:flex-start}')
regex('install/index.html', r'</div>(\s*</article>\s*<p id="copy-status")',
 '</div><noscript><p class="install-small">Without JavaScript: select the brief above and copy it with your browser\u2019s copy command.</p></noscript>\\g<1>')
p=pathlib.Path('web/style.css'); t=p.read_text()
t2,c=re.subn(r'\.motion-word[^{]*\{[^}]*\}', '', t); print('motion-word rules removed:', c); assert c>=4
t=t2
m=re.search(r'@media \(prefers-reduced-motion: reduce\)\{\.motion-word[^}]*\}', t)
if m: t=t[:m.start()]+t[m.end():]; print('motion reduced-motion rule removed')
assert '--grain2' not in t
t=t.replace(':root{--grain:', ':root{--grain2:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'160\' height=\'160\'%3E%3Cfilter id=\'n\'%3E%3CfeTurbulence type=\'fractalNoise\' baseFrequency=\'0.9\' numOctaves=\'2\' stitchTiles=\'stitch\'/%3E%3CfeColorMatrix type=\'saturate\' values=\'0\'/%3E%3C/filter%3E%3Crect width=\'160\' height=\'160\' filter=\'url(%23n)\' opacity=\'0.10\'/%3E%3C/svg%3E");--grain:',1)
old_hero='transparent 58%,rgba(25,25,21,.08) 100%),var(--grain),linear-gradient(180deg,#f7f4ee'
assert old_hero in t; t=t.replace(old_hero,'transparent 58%,rgba(25,25,21,.08) 100%),var(--grain2),linear-gradient(180deg,#f7f4ee')
old_del='.deliverable-section{background-image:var(--grain),linear-gradient(180deg,#eee9dc 0%,#e9e3d4 100%);background-size:160px 160px,auto}'
assert old_del in t
t=t.replace(old_del,'.deliverable-section{background-image:radial-gradient(120% 90% at 50% 30%,transparent 62%,rgba(25,25,21,.06) 100%),var(--grain),linear-gradient(180deg,#eee9dc 0%,#e9e3d4 100%);background-size:auto,160px 160px,auto}')
add='''
/* max2 M34. */
.specimens-label{grid-column:1/-1;font:13px/1.6 var(--mono);letter-spacing:.035em;color:var(--muted);margin:36px 0 0}
.motion-field{position:relative;height:180px;border:1px solid var(--rule);margin:0;overflow:hidden}
.motion-plane{position:absolute;left:12%;top:12px;width:120px;height:14px;background:var(--red);animation:planeFall 2.8s ease-in-out infinite alternate}
@keyframes planeFall{from{transform:translateY(0)}to{transform:translateY(148px)}}
@media (prefers-reduced-motion: reduce){.motion-plane{animation:none}}
.ui-link{text-decoration:none}
.specimen--poster{padding-top:28px}
.specimen--motion{padding-bottom:28px}
.masthead nav [aria-current="page"]{cursor:default}
@media(max-width:650px){.hero-summary a{min-height:44px}.hero-summary{row-gap:8px}.specimen:nth-child(2){margin-left:4%}.specimen:nth-child(3){margin-left:8%}.specimen:nth-child(4){margin-left:12%}.specimen:nth-child(5){margin-left:16%}}
@media(max-width:650px){.hero-detail{font-size:13px;margin-top:0}.hero h1{margin-bottom:8px}.eyebrow{margin-bottom:0}.hero-description{margin-top:0;margin-bottom:0;line-height:1.55}.masthead{padding-top:7px;padding-bottom:7px}.hero-content{gap:8px}}
'''
t=t.rstrip()+"\n"+add
old_chip='.build-chip{display:none}'
assert old_chip in t
t=t.replace(old_chip,'.build-chip{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}')
p.write_text(t)
print('ALL M34b OK')
