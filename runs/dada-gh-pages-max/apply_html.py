
import re
p='web/index.html'
h=open(p).read()
def rep(old,new,n=1):
    global h
    assert h.count(old)>=n, f'NOT FOUND ({h.count(old)}): {old[:80]}'
    h=h.replace(old,new,n)
# M20 h1 voices
rep('<h1 id="hero-title">Make.<br>Question.<br><em>Go further.</em></h1>',
    '<h1 id="hero-title">Make.<br><em class="qi">Question.</em><br><em>Go further.</em></h1>')
# M18 lede / CTA / detail
old_hero='<p class="hero-description">For designers who work with AI agents: DADA takes a brief, makes the work, and has it checked by critics arguing from their own books. It keeps revising until its <a href="https://github.com/AnEntrypoint/dada/blob/main/skills/dada/SKILL.md#step-4-stop-test-and-close">five stop conditions</a> — the checks a run must pass to finish — hold, or it reports the run incomplete.  No move quota.</p><a class="text-action" href="#what">See what your agent gets <span aria-hidden="true">↓</span></a>'
new_hero='<p class="hero-description">For designers who work with AI agents: DADA takes a brief, makes the work, and has it checked by critics arguing from their own books.</p><a class="text-action hero-cta" href="#what">See what your agent gets <span aria-hidden="true">↓</span></a><p class="hero-detail">It keeps revising until its <a href="https://github.com/AnEntrypoint/dada/blob/main/skills/dada/SKILL.md#step-4-stop-test-and-close">five stop conditions</a> hold, or it reports the run incomplete. No move quota. Lite mode only when explicitly requested.</p>'
rep(old_hero,new_hero)
# M17 phone sources first in picture
sizes='sizes="(max-width:420px) 64vw, (max-width:650px) 65vw, (max-width:1000px) 89vw, 53vw"'
phone=('<source media="(max-width:650px)" type="image/avif" srcset="./assets/make-break-remake-v3-phone-720.avif 720w, ./assets/make-break-remake-v3-phone-1080.avif 1080w" '+sizes+'>'
      '<source media="(max-width:650px)" type="image/webp" srcset="./assets/make-break-remake-v3-phone-720.webp 720w, ./assets/make-break-remake-v3-phone-1080.webp 1080w" '+sizes+'>')
rep('<picture><source type="image/avif"', '<picture>'+phone+'<source type="image/avif"')
# M18 figcaption one link per width-class
old_cap='<figcaption><span class="cap-words"><a href="https://github.com/AnEntrypoint/dada/blob/main/panel/R1/crit_formal_arnheim.md">MAKE / BREAK / REMAKE — SEE THE OBJECTION ↗</a></span><span class="cap-desktop"><a href="https://github.com/AnEntrypoint/dada/blob/main/panel/R1/crit_formal_arnheim.md">ILLUSTRATION, NOT A RUN RECORD</a></span><span class="cap-mobile"><a href="https://github.com/AnEntrypoint/dada/blob/main/panel/R1/crit_formal_arnheim.md">Illustration, not a run record — see the objection ↗</a></span></figcaption>'
new_cap='<figcaption><span class="cap-desktop"><a href="https://github.com/AnEntrypoint/dada/blob/main/panel/R1/crit_formal_arnheim.md">MAKE / BREAK / REMAKE — ILLUSTRATION, NOT A RUN RECORD · SEE THE OBJECTION ↗</a></span><span class="cap-mobile"><a href="https://github.com/AnEntrypoint/dada/blob/main/panel/R1/crit_formal_arnheim.md">Illustration, not a run record — see the Panel R1 objection ↗</a></span></figcaption>'
rep(old_cap,new_cap)
# M19 excerpt basis
rep('caption now sits 57px above the fold at 375×812 (settled measure).',
    'caption now sits <span data-caption-margin>57px</span> above the fold at 375×812 (reduced-motion settled measure, tools/measure.py: caption bottom 755, 812−755).')
# M20 graph-art cluster classes (segment before seat-art)
i=h.index('<div class="seat-art"')
head,tail=h[:i],h[i:]
clusters=['cl-rules','cl-rules','cl-break','cl-rules','cl-welcome','cl-break','cl-lens','cl-rules','cl-lens','cl-break']
found=list(re.finditer(r'<div><small>',head))
assert len(found)==10, f'graph boxes {len(found)}'
out=[];last=0
for m,cl in zip(found,clusters):
    out.append(head[last:m.start()]); out.append(f'<div class="{cl}"><small>'); last=m.end()
out.append(head[last:])
h=''.join(out)+tail
# legend key sentence
rep('7 DISTINCT SOURCES IN 10 BLOCKS SHOWN',
    '7 DISTINCT SOURCES IN 10 BLOCKS SHOWN · BAR COLOUR = THE ANCHOR’S CLUSTER IN THE SOURCE GRAPH (GREY RULES, PINK BREAKERS, ORANGE WELCOME, MAGENTA LENSES)')
open(p,'w').write(h)
print('html edits ok; caption links in figcaption:', h[h.index('<figcaption'):h.index('</figcaption>')].count('<a '))
print('phone sources:', h.count('v3-phone'))
