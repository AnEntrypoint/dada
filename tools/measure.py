import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(ROOT, 'web')
def _find_chrome():
    cand = [os.environ.get('CHROME'), '/usr/bin/chromium', '/usr/bin/chromium-browser',
            '/usr/bin/google-chrome', '/opt/pw-browsers/chromium']
    for c in cand:
        if c and os.path.exists(c):
            return c
    return shutil.which('chromium') or shutil.which('google-chrome') or '/usr/bin/chromium'


CHROME = _find_chrome()

SCROLLBAR = False

PROBE = """<!doctype html><meta charset="utf-8"><style>html,body{margin:0}iframe{border:0}</style>
<iframe id="f" src=""></iframe>
<pre id="out">pending</pre>
<script>
window.onerror=function(m){var o=document.getElementById('out');if(o.textContent==='pending')o.textContent='ERR probe: '+m;};
const q=new URLSearchParams(location.search);
const W=+q.get('w')||1440,H=+q.get('h')||3000;
const src=q.get('src')||'';
const f=document.getElementById('f');f.src=src;f.scrolling=q.get('sb')?'auto':'no';
f.style.width=W+'px';f.style.height=H+'px';
const code=q.get('js')||'return 1;';
function run(){
 try{
  const win=f.contentWindow,doc=f.contentDocument;
  if(!doc||!doc.documentElement){throw new Error('iframe document not reachable');}
  const v=new Function('doc','win','W','H',code)(doc,win,W,H);
  document.getElementById('out').textContent=(typeof v==='string'?v:JSON.stringify(v,null,1));
 }catch(e){document.getElementById('out').textContent='ERR '+e.message}
}
f.addEventListener('load',()=>{setTimeout(run,+q.get('d')||2500)});
</script>
"""


P_OVERFLOW = r"""
const de=doc.documentElement;
const over=[...doc.querySelectorAll('*')].filter(el=>{
  const r=el.getBoundingClientRect();
  return r.width>0 && (r.right>W+1||r.left<-1);
}).slice(0,6).map(el=>el.tagName.toLowerCase()+(el.className&&typeof el.className==='string'?'.'+el.className.split(/\s+/)[0]:'')+'@'+Math.round(el.getBoundingClientRect().right));
return {w:W, scroll:de.scrollWidth, client:de.clientWidth, ovf:de.scrollWidth-de.clientWidth, past:over};
"""

P_CROSS = r"""
var STEPS = 41, STRIDE = 2, FLOOR = 4.5;
var HERO_TOP = [247, 244, 238], HERO_BOTTOM = [238, 233, 220];
function lin(c){c/=255;return c<=0.03928?c/12.92:Math.pow((c+0.055)/1.055,2.4);}
function lum(c){return 0.2126*lin(c[0])+0.7152*lin(c[1])+0.0722*lin(c[2]);}
function ratio(a,b){var l1=lum(a),l2=lum(b);return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05);}
function rgb(s){var m=(s||'').match(/(\d+(?:\.\d+)?)/g);return m?[+m[0],+m[1],+m[2]]:[0,0,0];}
function bgAt(y,hr){var t=(y-hr.top)/(hr.height||1);t=t<0?0:t>1?1:t;
  return [0,1,2].map(function(i){return HERO_TOP[i]+(HERO_BOTTOM[i]-HERO_TOP[i])*t;});}

var hero=doc.querySelector('.hero'), img=doc.querySelector('.hero-art img');
var all=doc.getAnimations?doc.getAnimations():[];
all.forEach(function(a){a.pause();});
var sink=(img.getAnimations?img.getAnimations():[])[0];
var dur=sink?sink.effect.getTiming().duration:0;
var STATIC=!dur, RUN=STATIC?1:STEPS;

var ir=img.getBoundingClientRect();
var bw=Math.max(1,Math.round(ir.width)), bh=Math.max(1,Math.round(ir.height));
var cv=doc.createElement('canvas'); cv.width=bw; cv.height=bh;
var cx=cv.getContext('2d');
try{ cx.drawImage(img,0,0,bw,bh); }catch(e){ return {w:W, error:'draw: '+e.message}; }
var px=null;
try{ px=cx.getImageData(0,0,bw,bh).data; }catch(e){ return {w:W, error:'tainted: '+e.message}; }

var WORDS=[['.hero-description','description'],
           ['.hero-detail','detail'],
           ['.build-chip','chip'],
           ['.hero .text-action','cta'],
           ['.hero h1','headline'],
           ['.hero-art figcaption span','caption']];
var els=WORDS.map(function(p){return {n:p[1], el:doc.querySelector(p[0])};})
             .filter(function(o){return o.el;});
els.forEach(function(o){o.color=rgb(win.getComputedStyle(o.el).color);});

var res=els.map(function(o){return {n:o.n, firstVisible:null, crossed:0,
                                    worst:99, worstU:null,
                                    visWorst:99, visWorstU:null, visBad:0};});
var violations=[];
for(var s=0;s<RUN;s++){
  var u=STATIC?0:s/(STEPS-1), t=u*dur;
  all.forEach(function(a){try{a.currentTime=t;}catch(e){}});
  var hr=hero.getBoundingClientRect(), r=img.getBoundingClientRect();
  els.forEach(function(o,k){
    var op=parseFloat(win.getComputedStyle(o.el).opacity);
    var vis=op>0.5;
    if(vis && res[k].firstVisible===null) res[k].firstVisible=+u.toFixed(3);
    var b=o.el.getBoundingClientRect();
    if(b.width<=0||b.height<=0) return;
    var x0=Math.max(b.left,r.left), x1=Math.min(b.right,r.right);
    var y0=Math.max(b.top,r.top),  y1=Math.min(b.bottom,r.bottom);
    if(x1<=x0||y1<=y0) return;
    for(var y=y0;y<y1;y+=STRIDE){
      var bg=bgAt(y,hr);
      for(var x=x0;x<x1;x+=STRIDE){
        var cxi=Math.round(x-r.left), cyi=Math.round(y-r.top);
        if(cxi<0||cyi<0||cxi>=bw||cyi>=bh) continue;
        var o4=(cyi*bw+cxi)*4, a=px[o4+3]/255;
        if(a<0.06) continue;
        res[k].crossed+=STRIDE*STRIDE;
        var over=[0,1,2].map(function(i){return px[o4+i]*a+bg[i]*(1-a);});
        var rr=ratio(o.color,over);
        if(rr<res[k].worst){res[k].worst=rr;res[k].worstU=+u.toFixed(3);}
        if(!vis) continue;
        if(rr<res[k].visWorst){res[k].visWorst=rr;res[k].visWorstU=+u.toFixed(3);}
        if(rr<FLOOR) res[k].visBad+=STRIDE*STRIDE;
      }
    }
    if(res[k].visBad>0 && res[k].visWorstU===+u.toFixed(3))
      violations.push({n:o.n, u:+u.toFixed(3), ratio:+res[k].visWorst.toFixed(2)});
  });
}
els.forEach(function(o,k){
  res[k].worst=+res[k].worst.toFixed(2);
  res[k].visWorst=+res[k].visWorst.toFixed(2);
});
return {w:W, dur:dur, static:STATIC, steps:RUN, stride:STRIDE, floor:FLOOR,
        words:res, violations:violations,
        total:violations.reduce(function(a,v){return a+1;},0)};
"""

P_TARGETS = r"""
function box(el){const r=el.getBoundingClientRect();return {w:Math.round(r.width),h:Math.round(r.height)};}
const sel='a,button,summary,input,select,textarea,[tabindex]:not([tabindex="-1"])';
const bad=[...doc.querySelectorAll(sel)].map(el=>{
  const b=box(el);
  const inline = el.tagName==='A' && el.parentElement && el.parentElement.tagName!=='NAV'
                 && el.parentElement.textContent.trim().length>el.textContent.trim().length+8;
  return {el:el.tagName.toLowerCase()+(el.className&&typeof el.className==='string'?'.'+el.className.split(/\s+/)[0]:''),
          w:b.w,h:b.h,fs:parseFloat(getComputedStyle(el).fontSize)||0,inline:!!inline,
          txt:(el.textContent||'').trim().slice(0,28)};
}).filter(o=>o.w>0 && !o.inline && (o.w<24||o.h<24));
const tiny=[...doc.querySelectorAll('*')].filter(el=>{
  if(!el.childNodes.length) return false;
  const t=[...el.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim()).map(n=>n.textContent.trim()).join('');
  if(!t) return false;
  const r=el.getBoundingClientRect();
  return r.width>0 && parseFloat(getComputedStyle(el).fontSize)<11;
}).slice(0,8).map(el=>el.tagName.toLowerCase()+':'+el.textContent.trim().slice(0,24));
return {w:W, under24:bad, tinyText:tiny};
"""

P_BANDS = r"""
const out=[...doc.querySelectorAll('section,footer,nav')].map(s=>{
  const r=s.getBoundingClientRect();
  if(r.height<20) return null;
  const kids=[...s.querySelectorAll('*')].filter(el=>{
    const k=el.getBoundingClientRect();
    return k.width>0&&k.height>0&&(el.textContent||'').trim().length>0;
  });
  if(!kids.length) return null;
  const L=Math.min(...kids.map(k=>k.getBoundingClientRect().left));
  const R=Math.max(...kids.map(k=>k.getBoundingClientRect().right));
  return {band:(s.id||s.className||s.tagName).toString().split(/\s+/)[0].slice(0,18),
          left:Math.round(L), right:Math.round(R)};
}).filter(Boolean);
return {w:W, bands:out};
"""

P_CONTRAST = r"""
function lin(c){c/=255;return c<=0.03928?c/12.92:Math.pow((c+0.055)/1.055,2.4);}
function lum(rgb){return 0.2126*lin(rgb[0])+0.7152*lin(rgb[1])+0.0722*lin(rgb[2]);}
function parse(s){const m=(s||'').match(/[\d.]+/g);return m?m.slice(0,3).map(Number).map(v=>v*(m.length>3&&+m[3]<1?1:1)):null;}
function bgOf(el){
  let n=el;
  while(n&&n!==doc.documentElement){
    const c=getComputedStyle(n).backgroundColor;
    const p=parse(c);
    if(p&&!/rgba\(0, 0, 0, 0\)/.test(c)){
      const a=(c.match(/[\d.]+/g)||[])[3];
      if(a===undefined||+a>0.5) return p;
    }
    n=n.parentElement;
  }
  return [255,255,255];
}
const rows=[];
[...doc.querySelectorAll('p,h1,h2,h3,h4,li,a,span,button,em,strong,b,code,figcaption,small')].forEach(el=>{
  const t=[...el.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim()).map(n=>n.textContent.trim()).join(' ');
  if(!t) return;
  const r=el.getBoundingClientRect();
  if(r.width<2||r.height<2) return;
  const cs=getComputedStyle(el);
  if(cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0) return;
  if(el.closest('[aria-hidden=true]')) return;
  const fg=parse(cs.color), bg=bgOf(el);
  if(!fg) return;
  const L1=lum(fg),L2=lum(bg);
  const ratio=(Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
  const px=parseFloat(cs.fontSize), bold=(parseInt(cs.fontWeight)||400)>=700;
  const large=px>=24||(bold&&px>=18.66);
  const need=large?3:4.5;
  if(ratio<need) rows.push({el:el.tagName.toLowerCase(),txt:t.slice(0,30),px:Math.round(px*10)/10,
    ratio:Math.round(ratio*100)/100,need:need,fg:cs.color,bg:'rgb('+bg.join(',')+')'});
});
rows.sort((a,b)=>a.ratio-b.ratio);
return {w:W, fails:rows.slice(0,12), n:rows.length};
"""

P_STRUCTURE = r"""
const ids=[...doc.querySelectorAll('[id]')].map(e=>e.id);
const dup=ids.filter((v,i)=>ids.indexOf(v)!==i);
return {w:W, lang:doc.documentElement.lang||null, title:doc.title,
  h:[...doc.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h=>h.tagName),
  dupIds:dup, imgsNoAlt:[...doc.querySelectorAll('img')].filter(i=>!i.hasAttribute('alt')).length,
  svgRoleImg:[...doc.querySelectorAll('svg[role=img]')].length,
  svgHidden:[...doc.querySelectorAll('svg[aria-hidden=true]')].length,
  live:[...doc.querySelectorAll('[aria-live]')].map(e=>e.getAttribute('aria-live')),
  focusRules:[...doc.styleSheets].length};
"""

P_STATE = r"""
const btns=[...doc.querySelectorAll('[data-copy]')];
const status=doc.getElementById('copy-status');
if(!btns.length) return {w:W, err:'no [data-copy] buttons'};
const out=[];
function snap(tag){
  return {at:tag, hidden:btns.filter(b=>b.hidden).length,
    labels:btns.map(b=>b.textContent.trim()).join(' | '),
    status:(status?status.textContent.trim():'').slice(0,120)};
}
out.push(snap('load'));
btns.forEach(b=>{b.click();out.push(snap('click'+b.dataset.copy));});
const grammar=out.map(o=>o.status).filter(Boolean)
  .map(s=>({s:s,bad:/\b1 (steps|items|characters)\b/.test(s)})).filter(o=>o.bad);
return {w:W, steps:out, grammarBugs:grammar, focusable:btns.filter(b=>!b.hidden).length};
"""


P_MOBILE = r"""
const de=doc.documentElement;
const vis=el=>{const r=el.getBoundingClientRect();const cs=getComputedStyle(el);
  return r.width>0&&r.height>0&&cs.visibility!=='hidden'&&cs.display!=='none'&&+cs.opacity!==0;};
const tag=el=>el.tagName.toLowerCase()+(el.className&&typeof el.className==='string'?'.'+el.className.split(/\s+/)[0]:'');
const clipped=[...doc.querySelectorAll('body *')].filter(el=>{
  if(!vis(el)) return false; const r=el.getBoundingClientRect();
  if(!(r.right>W+1||r.left<-1)) return false;
  for(let a=el.parentElement;a&&a!==doc.body;a=a.parentElement){const o=getComputedStyle(a).overflowX;
    if(o==='auto'||o==='scroll'||o==='hidden'){const b=a.getBoundingClientRect();if(b.right<=W+1&&b.left>=-1)return false;}}
  return true;}).slice(0,6).map(el=>tag(el)+':'+Math.round(el.getBoundingClientRect().right));
const meta=(doc.querySelector('meta[name=viewport]')||{}).content||'';
const viewportIssues=[];
if(!/width\s*=\s*device-width/.test(meta)) viewportIssues.push('no width=device-width');
if(/user-scalable\s*=\s*(no|0)/.test(meta)) viewportIssues.push('user-scalable=no');
if(/maximum-scale\s*=\s*1(\.0)?\b/.test(meta)) viewportIssues.push('maximum-scale=1');
const sel='a[href],button,summary,input:not([type=hidden]),select,textarea,[role=button],[tabindex]:not([tabindex="-1"])';
const targets=[...doc.querySelectorAll(sel)].filter(vis).map(el=>{
  const r=el.getBoundingClientRect();
  const inline=el.tagName==='A'&&el.parentElement&&!/^(NAV|LI|UL|HEADER|FOOTER)$/.test(el.parentElement.tagName)
    &&el.parentElement.textContent.trim().length>el.textContent.trim().length+8;
  const afterStyle=getComputedStyle(el,'::after');
  const afterW=afterStyle.content!=='none'&&afterStyle.position==='absolute'?parseFloat(afterStyle.width)||0:0, afterH=afterStyle.content!=='none'&&afterStyle.position==='absolute'?parseFloat(afterStyle.height)||0:0;
  return {el:tag(el),w:Math.round(Math.max(r.width,afterW)),h:Math.round(Math.max(r.height,afterH)),inline,t:(el.textContent||'').trim().slice(0,20)};
}).filter(o=>!o.inline);
const under44=targets.filter(o=>Math.min(o.w,o.h)<44), under24=targets.filter(o=>Math.min(o.w,o.h)<24);
const tiny=[],body=[];
for(const el of doc.querySelectorAll('body *')){
  const t=[...el.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim()).map(n=>n.textContent.trim()).join('');
  if(!t||!vis(el)||el.closest('[aria-hidden=true]')) continue;
  const px=parseFloat(getComputedStyle(el).fontSize);
  if(px<12) tiny.push(tag(el)+':'+px+':'+t.slice(0,16));
  else if(/^(P|LI|DD)$/.test(el.tagName)&&t.length>60&&px<15) body.push(tag(el)+':'+px);
}
const inputZoom=[...doc.querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=hidden]),select,textarea')]
  .filter(vis).filter(el=>parseFloat(getComputedStyle(el).fontSize)<16).map(tag);
let hoverUngated=0,vh100=0,hasSafeArea=false,hasDvh=false;
const walk=(rules,gated)=>{for(const r of rules){
  if(r.cssRules&&r.media){walk(r.cssRules,gated||/hover\s*:\s*hover/.test(r.media.mediaText));continue;}
  if(r.cssRules){walk(r.cssRules,gated);continue;}
  const sel=r.selectorText||'',css=r.cssText||'';
  if(!gated&&/:hover/.test(sel)) hoverUngated++;
  if(/(^|[^a-z])100vh/.test(css)) vh100++;
  if(/safe-area-inset/.test(css)) hasSafeArea=true;
  if(/100d?svh|100dvh|100lvh/.test(css)) hasDvh=true;}};
for(const ss of doc.styleSheets){try{walk(ss.cssRules,false);}catch(e){}}
let barPx=0;const bars=[];
for(const el of doc.querySelectorAll('body *')){const cs=getComputedStyle(el);
  if((cs.position==='fixed'||cs.position==='sticky')&&vis(el)){const r=el.getBoundingClientRect();
    if(r.width>W*0.6){barPx+=r.height;bars.push(tag(el)+':'+Math.round(r.height));}}}
const barPct=Math.round(100*barPx/H);
const h1=doc.querySelector('h1');const h1InFold=!!h1&&h1.getBoundingClientRect().top<H;
return {w:W,ovf:de.scrollWidth-de.clientWidth,clipped:clipped,
  viewport:{n:viewportIssues.length,issues:viewportIssues,safeAreaNeedsCover:hasSafeArea&&!/viewport-fit\s*=\s*cover/.test(meta)},
  under44:{n:under44.length,rows:under44.slice(0,6).map(o=>o.el+' '+o.w+'x'+o.h)},
  under24:{n:under24.length,rows:under24.slice(0,4).map(o=>o.el+' '+o.w+'x'+o.h)},
  tiny:{n:tiny.length,rows:tiny.slice(0,5)}, body:{n:body.length,rows:body.slice(0,3)},
  inputZoom:{n:inputZoom.length,rows:inputZoom.slice(0,3)},
  hoverUngated:hoverUngated, vh100:vh100, dvhUsed:hasDvh,
  bars:{pct:barPct,rows:bars}, h1InFold:h1InFold};
"""

P_PERF = r"""
const nav=win.performance.getEntriesByType('navigation')[0]||{};
const paint=win.performance.getEntriesByType('paint');
const fcpE=paint.find(e=>e.name==='first-contentful-paint');
const lcpE=win.performance.getEntriesByType('largest-contentful-paint');
const lcp=lcpE.length?lcpE[lcpE.length-1].startTime:null;
const cls=win.performance.getEntriesByType('layout-shift')
  .filter(e=>!e.hadRecentInput).reduce((a,e)=>a+e.value,0);
const res=win.performance.getEntriesByType('resource');
const bytes=res.reduce((a,e)=>a+(e.transferSize||0),0);
const r=v=>v==null?null:Math.round(v);
const m={ttfb:r(nav.responseStart),dcl:r(nav.domContentLoadedEventEnd),load:r(nav.loadEventEnd),
         fcp:r(fcpE&&fcpE.startTime),lcp:r(lcp),cls:+cls.toFixed(3)};
const budget={ttfb:800,fcp:1800,lcp:2500,cls:0.1};
const over=Object.keys(budget).filter(k=>m[k]!=null&&m[k]>budget[k]);
const unmeasured=['fcp','lcp'].filter(k=>m[k]==null);
const imgNoDims=[...doc.querySelectorAll('img')].filter(i=>!i.getAttribute('width')||!i.getAttribute('height')).length;
return {w:W, metrics:m, requests:res.length, kbTransferred:Math.round(bytes/1024),
        imgNoDims:imgNoDims, overBudget:over, unmeasured:unmeasured, total:over.length};
"""

PRESETS = {
    'perf': P_PERF,
    'mobile': P_MOBILE,
    'overflow': P_OVERFLOW,
    'targets': P_TARGETS,
    'bands': P_BANDS,
    'contrast': P_CONTRAST,
    'structure': P_STRUCTURE,
    'state': P_STATE,
    'cross': P_CROSS,
}
ALL = ['overflow', 'perf', 'targets', 'bands', 'contrast', 'structure', 'state', 'cross', 'mobile']
MOBILE_WIDTHS = '360,390,430'
MOBILE_FOLD = 800
MOBILE_ARGS = ['--blink-settings=primaryPointerType=2,availablePointerTypes=2,primaryHoverType=1,availableHoverTypes=1']

CLICK_TAB_PRELUDE = (
    "(function(){var _n=%s;"
    "var _t=doc.getElementById('step-'+_n)||doc.querySelector('[data-step=\"'+_n+'\"]')"
    "||doc.querySelector(_n);"
    "if(_t)_t.click();})();\n")


def stage(v=None, nojs=False, web=None, page='index.html'):
    v = v or str(int(time.time() * 1000))
    d = tempfile.mkdtemp(prefix='dada-measure-')
    site = os.path.join(d, 'site')
    shutil.copytree(web or WEB, site, symlinks=True)
    idx = os.path.join(site, page)
    s = open(idx, encoding='utf-8').read()
    if nojs:
        s = re.sub(r'<script\b[^>]*>.*?</script>', '', s, flags=re.S | re.I)
        s = re.sub(r'<script\b[^>]*/\s*>', '', s, flags=re.I)
    s2 = re.sub(r'([?&]v=)\d+', lambda m: m.group(1) + v, s)
    if s2 == s and '?v=' not in s:
        s2 = s.replace('.css"', '.css?v=%s"' % v).replace('.js"', '.js?v=%s"' % v)
    open(idx, 'w', encoding='utf-8').write(s2)
    probe = os.path.join(d, 'probe.html')
    open(probe, 'w', encoding='utf-8').write(PROBE)
    return d, site, probe


def serve(root):
    import socket
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        port = s.getsockname()[1]
    proc = subprocess.Popen(
        [sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1',
         '--directory', root],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(100):
        try:
            socket.create_connection(('127.0.0.1', port), timeout=0.1).close()
            return proc, 'http://127.0.0.1:%d' % port
        except OSError:
            time.sleep(0.05)
    proc.kill()
    raise RuntimeError('local server did not start')


def shot_cdp(src, out, w, h, reduce_motion, forced_colors=False):
    import base64, json, shutil, socket, tempfile, time, urllib.request
    from websockets.sync.client import connect
    sock = socket.socket()
    sock.bind(('127.0.0.1', 0))
    port = sock.getsockname()[1]
    sock.close()
    profile = tempfile.mkdtemp(prefix='measure-shot-')
    proc = subprocess.Popen([CHROME, '--headless=new', '--no-sandbox', '--disable-gpu',
                             '--allow-file-access-from-files', '--hide-scrollbars',
                             '--remote-debugging-port=%d' % port, '--user-data-dir=' + profile,
                             '--window-size=%d,%d' % (w, h), 'about:blank'],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        page = None
        for _ in range(200):
            try:
                page = [t for t in json.load(urllib.request.urlopen('http://127.0.0.1:%d/json' % port))
                        if t.get('type') == 'page'][0]
                break
            except Exception:
                time.sleep(0.1)
        if page is None:
            raise RuntimeError('chrome exposed no page target')
        ws = connect(page['webSocketDebuggerUrl'], max_size=None)
        ids = iter(range(1, 10 ** 9))

        def call(method, params=None):
            i = next(ids)
            ws.send(json.dumps({'id': i, 'method': method, 'params': params or {}}))
            while True:
                msg = json.loads(ws.recv())
                if msg.get('id') == i:
                    if 'error' in msg:
                        raise RuntimeError(msg['error'])
                    return msg.get('result', {})

        call('Page.enable')
        call('Runtime.enable')
        call('Emulation.setDeviceMetricsOverride', {'width': w, 'height': h, 'deviceScaleFactor': 1, 'mobile': False})
        if reduce_motion:
            call('Emulation.setEmulatedMedia', {'features': [{'name': 'prefers-reduced-motion', 'value': 'reduce'}]})
        if forced_colors:
            call('Emulation.setEmulatedMedia', {'features': [{'name': 'forced-colors', 'value': 'active'}]})
        call('Page.navigate', {'url': 'file://' + os.path.abspath(src)})
        for _ in range(300):
            if call('Runtime.evaluate', {'expression': 'document.readyState', 'returnByValue': True})['result']['value'] == 'complete':
                break
            time.sleep(0.1)
        call('Runtime.evaluate', {'expression': '(async () => {'
            ' await new Promise(r => setTimeout(r, 800));'
            ' await Promise.all([...document.images].map(i => i.decode().catch(() => 0)));'
            ' await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));'
            ' return true; })()', 'awaitPromise': True, 'returnByValue': True})
        data = call('Page.captureScreenshot', {'format': 'png'})['data']
        ws.close()
        with open(out, 'wb') as fh:
            fh.write(base64.b64decode(data))
    finally:
        proc.kill()
        shutil.rmtree(profile, ignore_errors=True)


def render(probe, src, code, w, h, delay, nojs, shot=None, extra=(), base=None):
    if base:
        from urllib.parse import quote
        url = '%s/probe.html?src=%s&w=%d&h=%d&d=%d&js=%s%s' % (
            base, quote(base + '/site/index.html', safe=''), w, h, delay,
            quote(code, safe=''), '&nojs=1' if nojs else '') + ('&sb=1' if SCROLLBAR else '')
    else:
        url = 'file://%s?src=file://%s&w=%d&h=%d&d=%d&js=%s%s' % (
            probe, src, w, h, delay,
            __import__('urllib.parse', fromlist=['quote']).quote(code),
            '&nojs=1' if nojs else '') + ('&sb=1' if SCROLLBAR else '')
    cmd = [CHROME, '--headless=new', '--no-sandbox', '--disable-gpu',
           '--allow-file-access-from-files',
           '--virtual-time-budget=15000']
    if shot:
        cmd += ['--screenshot=' + shot, '--window-size=%dx%d' % (w, h), '--hide-scrollbars']
    cmd += list(extra) + ['--dump-dom', url]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    return p.stdout, p.stderr



def extract(dump, err=''):
    m = re.search(r'<pre id="out">(.*?)</pre>', dump, re.S)
    if not m:
        tail = ' '.join((err or '').split())[-300:]
        return ('ERR no result element — page or probe failed to load '
                '(chrome=%s; stderr: %s)' % (CHROME, tail or '(empty)'))
    return html.unescape(m.group(1)).strip()


def warn_snippet(code):
    if re.search(r'\bdocument\s*\.', code):
        sys.stderr.write(
            'warning: snippet uses `document` — the staged page is `doc`. '
            '`document` is the empty probe wrapper, so this returns 0 elements, '
            'not an error.\n')
    if re.search(r'\bquerySelector\(\s*[\'"][^\'"]*,', code):
        sys.stderr.write(
            'warning: querySelector() with a comma list returns only the first '
            'match — use querySelectorAll().\n')
    if re.search(r'\}\s*\(\s*\)|^\s*\(function', code, re.M):
        sys.stderr.write(
            'warning: an IIFE in a snippet throws — the probe wraps the code as '
            'a function body, so write statements and a return.\n')


def main():
    ap = argparse.ArgumentParser(description='Measure a staged copy of a site in headless Chromium, leaving the site itself untouched.')
    ap.add_argument('--preset', help='one of: %s, all' % ', '.join(PRESETS))
    ap.add_argument('--file', help='file containing the JS snippet')
    ap.add_argument('--expr', help='inline JS snippet')
    ap.add_argument('--widths', default='1700,1440,1200,1000,900,768,650,500,390,320')
    ap.add_argument('--scrollbar', action='store_true', help='frame keeps a classic 15px scrollbar (a desktop window); default off, phone widths are exact')
    ap.add_argument('--h', type=int, default=3000, help='iframe height (page height)')
    ap.add_argument('--fold', type=int, default=0,
                    help='use this as the iframe height instead of --h (viewport-sized capture)')
    ap.add_argument('--nojs', action='store_true', help='load the page without scripting')
    ap.add_argument('--delay', type=int, default=2500)
    ap.add_argument('--web', help='measure this site directory instead of web/ (any site: the preset is the standard, not the page)')
    ap.add_argument('--page', default='index.html', help='the page inside --web to measure')
    ap.add_argument('--shot', metavar='OUT.png', help='screenshot at the first width instead of measuring')
    ap.add_argument('--forced-colors', action='store_true', help='with --shot: emulate forced-colors: active (the forced-colours capture)')
    ap.add_argument('--raw', action='store_true', help='print raw strings, not JSON')
    ap.add_argument('--tab', metavar='STEP',
                    help='click this case-study tab before measuring (brief, ideas, make, '
                         'critique, refine, or a selector) — panels are hidden otherwise')
    a = ap.parse_args()
    global SCROLLBAR
    SCROLLBAR = a.scrollbar

    if a.file:
        code = open(a.file, encoding='utf-8').read()
        names = ['snippet']
    elif a.expr:
        code = a.expr
        names = ['snippet']
    else:
        names = ALL if (a.preset or 'all') == 'all' else [a.preset]
        if a.preset not in (None, 'all') and a.preset not in PRESETS:
            ap.error('unknown preset %r' % a.preset)
        code = None

    if code:
        warn_snippet(code)

    if a.preset == 'mobile' and not (a.file or a.expr):
        if a.widths == ap.get_default('widths'):
            a.widths = MOBILE_WIDTHS
        if not a.fold:
            a.fold = MOBILE_FOLD
    widths = [int(x) for x in a.widths.split(',') if x.strip()]
    height = a.fold or a.h

    d, site, probe = stage(nojs=a.nojs, web=a.web, page=a.page)
    server, origin = None, None
    if code is None and 'perf' in names:
        server, origin = serve(d)
    try:
        if a.shot:
            w = widths[0]
            out = a.shot if os.path.isabs(a.shot) else os.path.join(os.getcwd(), a.shot)
            flags = os.environ.get('CHROME_ARGS', '').split()
            try:
                shot_cdp(os.path.join(site, a.page), out, w, height, '--force-prefers-reduced-motion' in flags, a.forced_colors)
            except Exception as e:
                print('ERR screenshot failed (%s)' % e)
                return 1
            if not os.path.exists(out):
                print('ERR screenshot not written')
                return 1
            print('%s (%dx%d)' % (out, w, height))
            return 0

        bad = False
        for w in widths:
            print('=== %d ===' % w)
            for name in names:
                c = code if code is not None else PRESETS[name]
                if a.tab:
                    c = CLICK_TAB_PRELUDE % json.dumps(a.tab) + c
                dump, err = render(probe, os.path.join(site, a.page), c,
                                   w, height, a.delay, a.nojs,
                                   extra=os.environ.get('CHROME_ARGS', '').split() + (MOBILE_ARGS if (a.preset == 'mobile' and code is None) else []),
                                   base=origin if (code is None and name == 'perf') else None)
                res = extract(dump, err)
                if res.startswith('ERR'):
                    bad = True
                    print('%s: %s' % (name, res))
                    continue
                if a.raw or len(names) == 1 and code is not None:
                    print(res)
                    continue
                try:
                    print('%s: %s' % (name, json.dumps(json.loads(res), separators=(',', ':'))))
                except ValueError:
                    print('%s: %s' % (name, res))
        return 1 if bad else 0
    finally:
        if server is not None:
            server.kill()
            server.wait()
        shutil.rmtree(d, ignore_errors=True)


if __name__ == '__main__':
    sys.exit(main())
