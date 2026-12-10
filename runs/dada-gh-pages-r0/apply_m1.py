import re
p = 'web/index.html'
h = open(p).read()
def rep(old, new, cnt=1):
    global h
    assert old in h, old[:80]
    h = h.replace(old, new, cnt)

rep('content="DADA directs AI agents through ambitious graphic design, independent critique and revision. Five outputs, fifty-two critics, no fixed number of rounds."',
    'content="DADA directs AI agents through ambitious graphic design, checked by critic seats that argue from their own books. Five outputs, 52 seat definitions, no move quota."')
rep('<meta name="theme-color" content="#f2efe6">',
    '<meta name="theme-color" content="#f2efe6">'
    '<link rel="canonical" href="https://anentrypoint.github.io/dada/">'
    '<meta property="og:type" content="website">'
    '<meta property="og:title" content="DADA: Make. Question. Go further.">'
    '<meta property="og:description" content="A graphic design skill for AI agents: five outputs, 52 critic seats, no move quota.">'
    '<meta property="og:url" content="https://anentrypoint.github.io/dada/">'
    '<meta property="og:image" content="https://anentrypoint.github.io/dada/assets/make-break-remake-v2.png">'
    '<meta name="twitter:card" content="summary_large_image">'
    '<meta name="twitter:image" content="https://anentrypoint.github.io/dada/assets/make-break-remake-v2.png">')
rep('<a class="build-chip" href="https://github.com/AnEntrypoint/dada/actions">OPEN SOURCE EDITION</a>',
    '<span class="build-chip">OPEN SOURCE EDITION</span>')
rep('DADA turns your brief into ambitious design, checked by independent critics.',
    'DADA turns your brief into ambitious design, checked by critic seats that argue from their own books. No move quota: a run stops when its five stop conditions hold.')
rep('See what your agent gets <span aria-hidden="true">↓</span></a></div>',
    'See what your agent gets <span aria-hidden="true">↓</span></a>'
    '<nav class="hero-summary" aria-label="Site summary">'
    '<a href="#what">Five outputs</a><a href="#what">52 critic seats</a>'
    '<a href="#what">Anchor graph</a><a href="#install">Install the skill</a></nav></div>')
rep('<div class="hero-bottom"><span>NO FIXED ROUNDS.</span><span>STOPS WHEN IT HOLDS.</span></div>', '')
for old, new in [('Route through the work', 'Traversal Plan'),
                ('<h3>Decision records</h3>', '<h3>Decision Records</h3>'),
                ('Critic reports', 'Panel Reports'),
                ('Source list', 'Anchor Ledger'),
                ('Finish checklist', 'Compliance Check')]:
    rep(old, new)
old_leg = re.search(r'<p class="graph-legend">.*?</p>', h, re.S)
assert old_leg
h = h[:old_leg.start()] + ('<p class="graph-legend">7 SOURCES SHOWN · 2 FROM OUTSIDE THE WESTERN CANON (TANIZAKI, ESCOBAR)<br>'
    '12 CANON WORKS TAGGED IN THE GRAPH · 1 BY BLACK DESIGNERS: “ANTHOLOGY OF BLACKNESS: THE STATE OF BLACK DESIGN” · MIT PRESS 2023<br>'
    '52 CRITIC SEATS · 50 AUTHORITIES · 2 ARGUE FOR THOSE THE CANON LEAVES OUT (MILLER, WALTERS) · 3–7 SIT PER RUN</p>') + h[old_leg.end():]
rep('Where the 12 canon works, 52 critics and the one are counted ↗',
    'Where the 12 canon works, 52 seats and the one are counted ↗')
rep('All 52 critics, and the book each argues from ↗',
    'All 52 seats, and the book each argues from ↗')
base = 'https://github.com/AnEntrypoint/dada/blob/main/skills/dada/references/anchor-graph.md'
for name, ln in [('Kandinsky', 29), ('Dondis', 30), ('Samara', 56), ('Müller-Brockmann', 38),
                 ('Loewy', 208), ('Tanizaki', 298), ('Escobar', 297)]:
    rep('<b>%s</b>' % name, '<b><a class="mark-link" href="%s#L%d">%s</a></b>' % (base, ln, name))
open(p, 'w').write(h)

c = open('web/style.css').read()
lines = [l for l in c.splitlines() if not l.strip().startswith('Measured: 74 text nodes')
         and l.strip() != 'b864bf727ca396338ddcdb4108e44c4ed396cecb']
c = '\n'.join(lines) + '\n'
c += ('.hero-summary{display:flex;flex-wrap:wrap;gap:2px 16px;margin-top:16px;border-top:1px solid var(--rule);padding-top:8px;font:12px/1.5 var(--mono)}'
      '.hero-summary a{display:inline-flex;align-items:center;min-height:44px;text-decoration:underline;text-underline-offset:3px}'
      '.mark-link{text-decoration:underline;text-underline-offset:3px}'
      '.mark-link:hover{color:var(--red-deep)}'
      '.showcase-section{padding-top:64px}'
      '@media(min-width:1001px){.hero-art{margin-bottom:0}.hero-art img{width:66%;margin-left:24%}'
      '.hero-art figcaption{margin-right:0}.hero h1{font-size:calc(var(--step)*1.02)}'
      '.hero-description{margin-top:16px;margin-bottom:16px}}'
      '@media(max-width:1000px){.hero-art{margin-bottom:0}.hero-art picture{margin:0}'
      '.hero-art img{width:100%;margin-left:0}.hero-art figcaption{margin-right:0;padding-right:0}}'
      '@media(max-width:650px){.masthead{padding-top:14px;padding-bottom:14px}.hero-top{margin-top:12px}'
      '.hero-content{padding-top:20px;gap:16px}.eyebrow{margin-bottom:16px}'
      '.hero h1{font-size:calc(var(--step)*.95)}.hero-description{margin-top:14px;margin-bottom:14px}}\n')
open('web/style.css', 'w').write(c)
print('moves applied')
