const D=doc, Wd=win;
const els=[...D.querySelectorAll('h1,footer,.masthead,.hero-art,.graph-art,.range-specimens,.artifact-set,.install-section,.specimen')];
return {docH:D.documentElement.scrollHeight, innerW:Wd.innerWidth, title:D.title, items:els.map(e=>{const b=e.getBoundingClientRect(); return [(e.tagName+'.'+String(e.className).slice(0,40)+' #'+(e.id||'')), Math.round(b.top+Wd.scrollY), Math.round(b.bottom+Wd.scrollY), Math.round(b.height), Math.round(b.width)]}), imgs:[...D.images].map(i=>[i.currentSrc.split('/').pop(), i.naturalWidth, Math.round(i.getBoundingClientRect().width)])};
