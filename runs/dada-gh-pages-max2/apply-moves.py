import pathlib, re, sys
ROOT=pathlib.Path('web')
def sub(path, old, new, n=1):
    p=ROOT/path; t=p.read_text(); c=t.count(old)
    assert c==n, f'{path}: count {c} != {n} for {old[:70]!r}'
    p.write_text(t.replace(old,new)); print(f'OK {path}: {old[:50]!r} x{c}')
def regex(path, pat, new, n=1, flags=0):
    p=ROOT/path; t=p.read_text(); t2,c=re.subn(pat,new,t,flags=flags)
    assert c==n, f'{path}: regex count {c} != {n} for {pat[:70]!r}'
    p.write_text(t2); print(f'OK {path}: regex {pat[:50]!r} x{c}')

pages=['index.html','what/index.html','range/index.html','install/index.html']
# M28 dead Bodoni
for pg in pages:
    pp=ROOT/pg; tt=pp.read_text(); cc=tt.count('&family=Bodoni+Moda:ital,wght@1,600;1,700'); assert cc in (0,1), (pg,cc); pp.write_text(tt.replace('&family=Bodoni+Moda:ital,wght@1,600;1,700','')); print(f'OK {pg}: Bodoni x{cc}')
    pp=ROOT/pg; tt=pp.read_text(); cc=tt.count('?v=27'); assert cc in (2,3), (pg,cc); pp.write_text(tt.replace('?v=27','?v=28')); print(f'OK {pg}: ?v=27 x{cc}')
sub('style.css', "--serif:'Bodoni Moda',Didot,'Playfair Display',Georgia,serif;", '')
c=pathlib.Path('web/style.css').read_text().count('font-family:var(--serif)')
assert c==3, c
sub('style.css','font-family:var(--serif)','font-family:var(--display)',n=3)
sub('install.css', '.install-invitation h2 em{font-family:var(--serif);font-weight:600;color:#ff997e}', '')
# M32 label floor 13px + eyebrow numerals
sub('style.css','small{font-size:12px!important}','small{font-size:13px!important}')
regex('style.css', r'\.hero-summary\{([^}]*?)font:12px/1\.5', r'.hero-summary{\g<1>font:13px/1.5')
sub('install.css','.install-small{font-size:11px','.install-small{font-size:13px')
sub('index.html','>01 / AMBITION NEEDS DIRECTION','>AMBITION NEEDS DIRECTION')
sub('what/index.html','>02 / WHAT YOUR AGENT GETS','>WHAT YOUR AGENT GETS')
sub('range/index.html','>03 / WHERE IT APPLIES','>WHERE IT APPLIES')
sub('install/index.html','>04 / TAKE THE WORK FURTHER','>TAKE THE WORK FURTHER')
# M30 hero summary links
regex('index.html', r'<p class="hero-summary">Five outputs . 52 critic seats . Anchor graph\s*</p>',
 '<p class="hero-summary"><a href="what/#outputs">Five outputs</a> <span aria-hidden="true">\u00b7</span> <a href="what/#seats" aria-label="52 critic seat definitions; pick_panel.py seats a subset for each run">52 critic seats</a> <span aria-hidden="true">\u00b7</span> <a href="what/#graph">Anchor graph</a></p>')
# M31 what ids + jump row
sub('what/index.html','<ol class="artifact-set">','<p class="jump-links"><a href="#outputs">Five outputs</a><a href="#graph">Anchor graph</a><a href="#seats">Critic seats</a><a href="https://github.com/AnEntrypoint/dada/blob/main/DESIGN-LOG.md">This run\u2019s record \u2197</a></p>\n<ol class="artifact-set" id="outputs">')
sub('what/index.html','<div class="graph-art">','<div class="graph-art" id="graph">')
sub('what/index.html','<div class="seat-art">','<div class="seat-art" id="seats">')
# M31 verbatim compliance rows
sub('what/index.html','<span>Approach stated, with the reason</span>','<span>Mode stated with the reason</span>')
sub('what/index.html','<span>No move quota used as a stopping rule</span>','<span>Run type stated (Full, Polish, Extend, Landing, or another defined type)</span>')
sub('what/index.html','<span>Every critic question answered, with the evidence</span>','<span>A Decision Record written before each move</span>')
sub('what/index.html','<span>Every printed number re-checked before it ships</span>','<span>Every figure the artifact displays re-measured at the final state</span>')
# M31 counting rules
sub('what/index.html','(TANIZAKI, ESCOBAR, TAGGED LENSES IN THE GRAPH)','(TANIZAKI AND ESCOBAR, THE TWO NON-WESTERN AUTHORS THE GRAPH TAGS AS LENSES)')
regex('what/index.html', r'1 BY BLACK DESIGNERS: \u201cANTHOLOGY OF BLACKNESS: THE STATE OF BLACK DESIGN\u201d',
 '1 BY BLACK DESIGNERS: \u201cANTHOLOGY OF BLACKNESS: THE STATE OF BLACK DESIGN\u201d (COUNTED BY THE AUTHORS THE GRAPH LISTS FOR THAT WORK)')
sub('what/index.html','16 OF 52 SHOWN','16 AUTHORITY NAMES SHOWN OF 52 SEAT DEFINITIONS (8 CRITIC GROUPS IN 4 PAIRS)')
# M31 install CTA + noscript + brief clause
sub('install/index.html','<a class="text-action" href="https://github.com/AnEntrypoint/dada">Explore the open source skill <span aria-hidden="true">\u2197</span></a>',
 '<a class="text-action" href="#install-command">Go to the install command <span aria-hidden="true">\u2193</span></a>')
sub('install/index.html','<pre><code id="install-command">npx skills add AnEntrypoint/dada -s dada</code>\n</pre>',
 '<pre><code id="install-command">npx skills add AnEntrypoint/dada -s dada</code>\n</pre><noscript><p class="install-small">Without JavaScript: select the command above and copy it with your browser\u2019s copy command.</p></noscript>')
sub('install/index.html','until the whole composition converges. Make every decision earn its place.',
 'until the whole composition converges, or say plainly that it has not. Make every decision earn its place.')
# M29 range specimens + CTA
specimens='''<div class="range-specimens">
<figure class="specimen specimen--identity"><p class="mark-chips"><span class="mark-chip mark-chip--ink">DADA<i>*</i></span><span class="mark-chip mark-chip--paper">DADA<i>*</i></span><span class="mark-chip mark-chip--red">DADA<i>*</i></span></p><figcaption><b>Identity</b> \u2014 one mark, recognised in every room it enters; the traversal starts there.</figcaption></figure>
<figure class="specimen specimen--poster"><img src="../assets/make-break-remake-v2-720.webp" width="720" height="480" loading="lazy" decoding="async" alt="MAKE, BREAK and REMAKE as layered paper letterforms interrupted by a red plane."><figcaption><b>Posters</b> \u2014 one image, read at three metres; type is the picture.</figcaption></figure>
<figure class="specimen specimen--editorial"><p class="ed-head">The order the work is taken in</p><p class="ed-col">A running list of what to try next, kept editable \u2014 revisited and rewritten every round, never a fixed checklist. The measure is a column; the column is the argument.</p><figcaption><b>Editorial</b> \u2014 the grid serves the reading order, and the reading order is the traversal.</figcaption></figure>
<figure class="specimen specimen--interface"><p class="ui-bar"><span class="ui-word">DADA<i>*</i></span><span class="ui-link">What you get</span><span class="ui-pill">Install \u2193</span></p><figcaption><b>Interfaces</b> \u2014 the navigation is the interface; one obvious action, kept in the same place.</figcaption></figure>
<figure class="specimen specimen--motion"><p class="motion-word" aria-hidden="true"><span>Make.</span><span>Break.</span><span>Remake.</span></p><figcaption><b>Motion</b> \u2014 the fall, measured while it moves; reduced motion settles it still.</figcaption></figure>
</div>'''
sub('range/index.html','<p class="range-uses"><span>Identity</span><span>Posters</span><span>Editorial</span><span>Interfaces</span><span>Motion</span></p>', specimens)
regex('range/index.html', r'<a href="https://github\.com/AnEntrypoint/dada/blob/main/skills/dada/SKILL\.md" class="text-action">Read the skill[^<]*</a>',
 '<a href="../install/" class="text-action">Install DADA for this kind of work <span aria-hidden="true">\u2193</span></a>')
# CSS: delete dead range-uses rules
p=pathlib.Path('web/style.css'); t=p.read_text()
t2,c=re.subn(r'\.range-uses[^{]*\{[^}]*\}', '', t)
print('range-uses rules removed:', c); assert c>=5
p.write_text(t2)
# CSS appends: M29 specimens, M30 cta/summary, M31 jump/inline, M33 grain inserted before dark block
grain = "--grain:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)' opacity='0.06'/%3E%3C/svg%3E\")"
t=p.read_text()
assert '--grain' not in t
t=t.replace(':root{', ':root{'+grain+';', 1)
grain_rules = "body{background-image:var(--grain);background-size:160px 160px}.hero{background-image:radial-gradient(120% 95% at 50% 38%,transparent 58%,rgba(25,25,21,.08) 100%),var(--grain),linear-gradient(180deg,#f7f4ee 0%,#eee9dc 100%);background-size:auto,160px 160px,auto}.deliverable-section{background-image:var(--grain),linear-gradient(180deg,#eee9dc 0%,#e9e3d4 100%);background-size:160px 160px,auto}footer{background-image:var(--grain),linear-gradient(180deg,#e9e3d4 0%,#e7e1d1 100%);background-size:160px 160px,auto}\n"
idx=t.index('@media (prefers-color-scheme: dark)')
t=t[:idx]+grain_rules+t[idx:]
append = '''
/* max2 M29-M33. */
.hero .hero-cta{background:var(--ink);color:var(--paper);border-bottom:0;border-radius:50px;padding:14px 22px;align-items:center}
.hero .hero-cta:hover{background:var(--red-deep)}
@media (prefers-color-scheme: dark){.hero .hero-cta:hover{background:#ff6a4d;color:#101623}}
.hero-summary a{display:inline-flex;align-items:center;min-height:24px;padding:0 2px;text-decoration:underline;text-underline-offset:3px}
.jump-links{display:flex;flex-wrap:wrap;gap:4px 22px;margin:0 0 34px;font:13px/1.6 var(--mono)}
.jump-links a{display:inline-flex;align-items:center;min-height:44px;text-decoration:underline;text-underline-offset:3px}
#outputs,#graph,#seats{scroll-margin-top:112px}
.graph-row a,.auth a{display:inline-block;padding:3px 0}
.range-specimens{margin-top:44px;border-top:1px solid var(--rule)}
.specimen{margin:0;padding:20px 0 16px;border-bottom:1px solid var(--rule)}
.specimen figcaption{font:13px/1.6 var(--mono);letter-spacing:.035em;color:var(--muted);margin-top:12px;max-width:52ch}
.specimen figcaption b{color:var(--ink);font-weight:600}
.mark-chips{display:flex;gap:12px;flex-wrap:wrap;margin:0}
.mark-chip{font:600 30px/.9 var(--display);letter-spacing:-2px;padding:14px 18px 13px;border:1px solid var(--rule)}
.mark-chip i{font:13px var(--sans);font-style:normal;vertical-align:top;padding-left:2px}
.mark-chip--ink{background:var(--ink);color:var(--paper)}
.mark-chip--paper{background:var(--paper);color:var(--ink)}
.mark-chip--red{background:var(--red);color:var(--paper);border-color:var(--red)}
.specimen--poster img{display:block;width:100%;height:auto}
.ed-head{font:400 26px/1.15 var(--display);letter-spacing:-.03em;margin:0 0 10px}
.ed-col{font-size:15px;line-height:1.65;max-width:46ch;margin:0;border-left:2px solid var(--red);padding-left:16px;color:var(--ink)}
.ui-bar{display:flex;align-items:center;gap:18px;border:1px solid var(--rule);padding:12px 18px;background:var(--paper);margin:0}
.ui-word{font:600 24px/.9 var(--display);letter-spacing:-1.5px;white-space:nowrap}
.ui-word i{font:13px var(--sans);font-style:normal;vertical-align:top;padding-left:2px}
.ui-link{font-size:13px;text-decoration:underline;text-underline-offset:3px;white-space:nowrap}
.ui-pill{margin-left:auto;background:var(--ink);color:var(--paper);border-radius:50px;padding:10px 16px;font-size:13px;min-height:44px;display:inline-flex;align-items:center;white-space:nowrap}
.motion-word{position:relative;min-height:52px;font:400 clamp(34px,4vw,44px)/1.1 var(--display);letter-spacing:-.04em;margin:0}
.motion-word span{position:absolute;left:0;top:0;opacity:0;animation:motionCycle 3.9s linear infinite}
.motion-word span:nth-child(2){animation-delay:1.3s}
.motion-word span:nth-child(3){animation-delay:2.6s}
@keyframes motionCycle{0%{opacity:0}8%{opacity:1}33%{opacity:1}41%{opacity:0}100%{opacity:0}}
@media (prefers-reduced-motion: reduce){.motion-word span{position:static;opacity:1;animation:none;margin-right:18px}}
@media(min-width:1001px){.specimen:nth-child(2){margin-left:5%}.specimen:nth-child(3){margin-left:10%}.specimen:nth-child(4){margin-left:15%}.specimen:nth-child(5){margin-left:20%}}
'''
t=t.rstrip()+"\n"+append
p.write_text(t)
print('CSS appended, grain inserted at', idx)
print('ALL OK')
