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
# A: 13px computed sweep
sub('style.css','nav{display:flex;gap:30px;align-items:center;font-size:12px}','nav{display:flex;gap:30px;align-items:center;font-size:13px}')
sub('style.css','footer p{font-size:12px!important}','footer p{font-size:13px!important}')
regex('style.css', r'footer>a:last-child\{font-size:12px', 'footer>a:last-child{font-size:13px')
sub('style.css','font:12px/1.55 var(--mono);color:#d5ccbb;margin-top:12px','font:13px/1.55 var(--mono);color:#d5ccbb;margin-top:12px')
sub('style.css','.auth em{display:block;font-style:italic;font-size:12px','.auth em{display:block;font-style:italic;font-size:13px')
sub('style.css','.showcase-link{font-size:12px','.showcase-link{font-size:13px')
sub('install.css','.install-steps code{font-family:var(--mono);font-size:12px}','.install-steps code{font-family:var(--mono);font-size:13px}')
sub('style.css','.install-success-h{font:12px var(--mono)','.install-success-h{font:13px var(--mono)')
# L: visible gloss
sub('index.html','>52 critic seats</a>','>52 seat definitions</a>')
# C: footer verbatim edition (all pages)
for pg in ['index.html','what/index.html','range/index.html','install/index.html']:
    sub(pg,'AnEntrypoint / Open source','AnEntrypoint / Open source edition')
# K: what intro label before tiles
sub('what/index.html','Then you get the work and a record of how it was made.','Then you get the work and a record of how it was made. The five rows below describe those outputs as the skill writes them; they do not exhibit a run \u2014 the record of a real one is linked above.')
# G: full compliance rows
sub('what/index.html','<span>Run type stated (Full, Polish, Extend, Landing, or another defined type)</span>','<span>Run type stated (Full, Polish, Extend, Landing, or another defined type), and no move broke its freeze</span>')
sub('what/index.html','<span>A Decision Record written before each move</span>','<span>A Decision Record written before each move, with all fields filled, including dependencies</span>')
sub('what/index.html','<span>Every figure the artifact displays re-measured at the final state</span>','<span>Every figure the artifact displays re-measured at the final state, with the procedure that reproduces it</span>')
# H: eligibility rule in graph legend
sub('what/index.html','12 CANON WORKS TAGGED IN THE GRAPH','ELIGIBILITY: BY BLACK DESIGNERS = THE AUTHORS THE GRAPH LISTS FOR THE WORK; FROM OUTSIDE THE WESTERN CANON = AN AUTHOR WRITING FROM ANOTHER TRADITION (TANIZAKI; ESCOBAR FROM THE PLURIVERSE)<br>12 CANON WORKS TAGGED IN THE GRAPH')
# J + N + M: range label, motion specimen, caption syntax, ui-bar
sub('range/index.html','<div class="range-specimens">','<p class="specimens-label">Specimens, not run records \u2014 each figure performs its kind in this page\u2019s own material.</p>\n<div class="range-specimens">')
regex('range/index.html', r'<figure class="specimen specimen--motion">.*?</figure>',
 '<figure class="specimen specimen--motion"><p class="motion-field" aria-hidden="true"><span class="motion-plane"></span></p><figcaption><b>Motion</b>: a red plane falls 148px over 2.8s and rises again, in a field 180px tall \u2014 reduced motion holds it still.</figcaption></figure>')
sub('range/index.html','<b>Posters</b> \u2014 one image','<b>Posters:</b> one image')
sub('range/index.html','<b>Editorial</b> \u2014 the grid','<b>Editorial.</b> The grid')
sub('range/index.html','<p class="ui-bar">','<p class="ui-bar" aria-hidden="true">')
# V + T + F: install
sub('install/index.html','>TAKE THE WORK FURTHER','>INSTALL DADA')
sub('install.css','justify-content:space-between','justify-content:flex-start')
regex('install/index.html', r'</div>(\s*</article>\s*<p id="copy-status")',
 '</div><noscript><p class="install-small">Without JavaScript: select the brief above and copy it with your browser\u2019s copy command.</p></noscript>\\g<1>')
# CSS: remove motion-word rules, add M34 appends
p=pathlib.Path('web/style.css'); t=p.read_text()
t2,c=re.subn(r'\.motion-word[^{]*\{[^}]*\}', '', t); print('motion-word rules removed:', c); assert c>=4
t=t2
c2=re.search(r'@media \(prefers-reduced-motion: reduce\)\{\.motion-word[^}]*\}', t)
if c2: t=t[:c2.start()]+t[c2.end():]; print('motion reduced-motion rule removed')
# hero grain stronger tier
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
# chip sr-only instead of display:none at <=650
old_chip='.build-chip{display:none}'
assert old_chip in t
t=t.replace(old_chip,'.build-chip{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}')
p.write_text(t)
print('ALL M34 OK')
