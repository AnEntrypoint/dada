import os, re
h = open('web/index.html').read()
def seg(start, end, name):
    i = h.index(start); j = h.index(end, i) + len(end)
    s = h[i:j]
    assert h.count(start) == 1 and h.count(end) >= 1, name
    return s
HEAD_END = '</head>'
head_body = h[:h.index(HEAD_END) + len(HEAD_END)] + '\n<body>\n<a class="skip-link" href="#main">Skip to the work</a>\n'
masthead = seg('<header class="masthead">', '</header>\n', 'masthead')
main_open = '<main id="main" tabindex="-1">\n'
assert h.count(main_open) == 1
hero = seg('<section class="hero"', '\n</section>\n', 'hero')
# hero segment ends at first </section> (hero is lines34-55, ends before what)
what = seg('<section id="what"', '\n</section>\n', 'what')
# seg() above for what grabbed to first </section> after its start == its own close (sections do not nest sections here)
rng = seg('<section class="deliverable-section"', '\n</section>\n', 'range')
inst = seg('<section id="install"', '\n</section>\n', 'install')
footer = seg('<footer>', '</footer>\n', 'footer')
script_tag = seg('<script type="module"', '</script>\n', 'script')
for name, s in [('hero',hero),('what',what),('range',rng),('install',inst)]:
    assert '<section' not in s[1:] and '</section>' in s, name
def mast(page_prefix):
    m = masthead
    m = m.replace('<a class="wordmark" href="#">', '<a class="wordmark" href="' + (page_prefix or '#') + '">')
    m = m.replace('<a href="#what">', '<a href="' + page_prefix + 'what/">')
    m = m.replace('<a class="pill" href="#install">', '<a class="pill" href="' + page_prefix + 'install/">')
    return m
def foot(page_prefix):
    return footer.replace('<a class="wordmark" href="#">', '<a class="wordmark" href="' + (page_prefix or '#') + '">')
def head(page, title, desc, canon):
    hd = head_body
    hd = re.sub(r'<title>.*?</title>', '<title>' + title + '</title>', hd, flags=re.S)
    hd = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="' + canon + '">', hd)
    hd = re.sub(r'(<meta property="og:url" content=")[^"]*(">)', r'\g<1>' + canon + r'\g<2>', hd)
    hd = re.sub(r'(<meta property="og:title" content=")[^"]*(">)', r'\g<1>' + title + r'\g<2>', hd)
    if desc:
        hd = re.sub(r'(<meta name="description" content=")[^"]*(">)', r'\g<1>' + desc + r'\g<2>', hd)
    if page != 'home':
        hd = hd.replace('href="./style.css', 'href="../style.css').replace('href="./install.css', 'href="../install.css').replace('href="./favicon.svg', 'href="../favicon.svg')
    return hd
def page(page, section, title, desc, canon, with_script):
    p = '../' if page != 'home' else ''
    s = head(page, title, desc, canon) + '\n' + mast(p) + main_open + section + '</main>\n' + foot(p)
    if with_script:
        st = script_tag.replace('./script.js', p + 'script.js') if p else script_tag
        s += st
    return s + '</body>\n</html>\n'
BASE = 'https://anentrypoint.github.io/dada/'
hero_home = hero.replace('<a class="text-action hero-cta" href="#what">', '<a class="text-action hero-cta" href="what/">')
assert hero_home != hero
open('web/index.html','w').write(page('home', hero_home, 'DADA: Make. Question. Go further.', '', BASE, True))
for d, sec, title, desc, with_script in [
  ('what', what, 'DADA — What your agent gets', 'Five outputs and the critic seats that argue with each one — the graph-art and seat-art walls of the DADA skill, with every name linked to its source line.', False),
  ('range', rng, 'DADA — Where it applies', 'Identity, posters, editorial, interfaces and motion: how a DADA run traverses its anchor graph differently for each kind of work.', False),
  ('install', inst, 'DADA — Bring your own ambition', 'Add the DADA skill with npx, bring an ambitious brief, and know it worked when your agent lists dada as a skill.', True),
]:
    os.makedirs('web/' + d, exist_ok=True)
    open(f'web/{d}/index.html','w').write(page(d, sec, title, desc, BASE + d + '/', with_script))
    print('wrote web/' + d + '/index.html')
print('home rewritten; sections bytes hero/what/range/install:', len(hero), len(what), len(rng), len(inst))
