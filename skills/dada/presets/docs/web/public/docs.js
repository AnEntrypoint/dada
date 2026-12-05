(() => {
 'use strict';
 let entries=null;
 const doc=document.documentElement;
 /* theme: follows the system until the reader chooses; the choice is kept in this browser only */
 const toggle=document.querySelector('#theme-toggle');
 const stored=(()=>{try{return localStorage.getItem('autheo-docs-theme');}catch(e){return null;}})();
 if(stored==='light'||stored==='dark')doc.dataset.theme=stored;
 const current=()=>doc.dataset.theme||(matchMedia('(prefers-color-scheme: light)').matches?'light':'dark');
 const label=()=>{if(toggle)toggle.textContent=current()==='dark'?'Light mode':'Dark mode';};
 if(toggle){toggle.hidden=false;label();toggle.addEventListener('click',()=>{const next=current()==='dark'?'light':'dark';doc.dataset.theme=next;try{localStorage.setItem('autheo-docs-theme',next);}catch(e){}label();});}
 /* code blocks: language label and copy button */
 for(const pre of document.querySelectorAll('article pre')){
  const code=pre.querySelector('code');if(!code)continue;
  const lang=(code.className.match(/language-([\w-]+)/)||[])[1]||'code';
  const wrap=document.createElement('div');wrap.className='codewrap';pre.parentNode.insertBefore(wrap,pre);
  const bar=document.createElement('div');bar.className='codebar';bar.dataset.lang=lang;
  const button=document.createElement('button');button.type='button';button.className='copy';button.setAttribute('aria-label','Copy '+lang+' code');
  button.addEventListener('click',()=>{const done=ok=>{button.dataset.state=ok?'copied':'failed';setTimeout(()=>{delete button.dataset.state;},1600);};
   if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(code.textContent).then(()=>done(true),()=>done(false));else done(false);});
  bar.append(button);wrap.append(bar,pre);
 }
 /* heading anchors */
 for(const h of document.querySelectorAll('article h2[id],article h3[id]')){const a=document.createElement('a');a.className='anchor';a.href='#'+h.id;a.setAttribute('aria-label','Link to '+h.textContent);h.append(a);}
 /* on-this-page scrollspy */
 const links=[...document.querySelectorAll('.outline a')];
 if(links.length&&'IntersectionObserver' in window){
  const byId=new Map(links.map(a=>[decodeURIComponent(a.hash.slice(1)),a]));
  const seen=new Set();
  const observer=new IntersectionObserver(items=>{for(const i of items){if(i.isIntersecting)seen.add(i.target.id);else seen.delete(i.target.id);}
   const first=[...byId.keys()].find(id=>seen.has(id));if(first)for(const a of links){if(a===byId.get(first))a.setAttribute('aria-current','true');else a.removeAttribute('aria-current');}},{rootMargin:'-70px 0px -65% 0px'});
  for(const id of byId.keys()){const el=document.getElementById(id);if(el)observer.observe(el);}
 }
 /* search: the index is fetched the first time the reader focuses the search box */
 const panel=document.querySelector('.search');const input=document.querySelector('#docs-search');const results=document.querySelector('#search-results');const status=document.querySelector('#search-status');
 panel.hidden=false;
 let searchable=null;
 const load=()=>searchable?Promise.resolve():fetch('/search-index.json').then(r=>r.json()).then(list=>{entries=list;searchable=list.map(entry=>({...entry,normalized:(entry.title+' '+entry.text).toLocaleLowerCase()}));});
 input.addEventListener('focus',load);
 input.addEventListener('input',()=>load().then(run));
 const run=()=>{
  results.replaceChildren();const query=input.value.trim().toLocaleLowerCase().slice(0,200);if(!query){status.textContent='';return;}
  const words=query.split(/\s+/);const matches=searchable.filter(e=>words.every(w=>e.normalized.includes(w))).sort((a,b)=>Number(b.title.toLocaleLowerCase().includes(query))-Number(a.title.toLocaleLowerCase().includes(query)));
  status.textContent=matches.length+' document'+(matches.length===1?'':'s')+' found';
  for(const entry of matches){const li=document.createElement('li');const a=document.createElement('a');a.href='/'+entry.path;a.textContent=entry.title;const snippet=document.createElement('p');const start=Math.max(0,entry.text.toLocaleLowerCase().indexOf(words[0])-45);snippet.textContent=(start?'…':'')+entry.text.slice(start,start+170)+'…';li.append(a,snippet);results.append(li);}
 };
 input.addEventListener('keydown',event=>{if(event.key==='Escape'){input.value='';input.dispatchEvent(new Event('input'));}if(event.key==='ArrowDown'){const first=results.querySelector('a');if(first){event.preventDefault();first.focus();}}});
 const focusSearch=()=>{const details=document.querySelector('.navigation');input.scrollIntoView({block:'center'});input.focus();return details;};
 const jump=document.querySelector('#search-jump');if(jump){jump.hidden=false;jump.addEventListener('click',focusSearch);}
 document.addEventListener('keydown',event=>{const tag=(event.target&&event.target.tagName)||'';if(/INPUT|TEXTAREA|SELECT/.test(tag)||event.target.isContentEditable)return;
  if(event.key==='/'||((event.ctrlKey||event.metaKey)&&event.key.toLowerCase()==='k')){event.preventDefault();focusSearch();}});
 const navigation=document.querySelector('.navigation');
 if(matchMedia('(max-width: 760px)').matches)navigation.open=false;
})();
