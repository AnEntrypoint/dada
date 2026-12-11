const q=s=>doc.querySelector(s);
const box=s=>{const e=q(s); if(!e) return null; const r=e.getBoundingClientRect(); return {top:Math.round(r.top),bottom:Math.round(r.bottom),left:Math.round(r.left),right:Math.round(r.right),h:Math.round(r.height)};};
const em=q('.hero h1 em');
const sum=q('.hero-summary');
return JSON.stringify({w:W, vh:win.innerHeight, emFont: em?getComputedStyle(em).fontFamily.split(',')[0]:null, emSize: em?getComputedStyle(em).fontSize:null, h1:box('.hero h1'), img:box('.hero-art img'), caption:box('.hero-art figcaption'), summary:box('.hero-summary'), summaryLinks: doc.querySelectorAll('.hero-summary a').length, summaryText: sum?sum.textContent.trim():null, masthead:box('.masthead'), docH: doc.documentElement.scrollHeight});
