const q=s=>doc.querySelector(s);
const box=el=>{if(!el)return null;const r=el.getBoundingClientRect();return {x:Math.round(r.x),y:Math.round(r.y),w:Math.round(r.width),h:Math.round(r.height),bottom:Math.round(r.bottom),right:Math.round(r.right)}};
return {W,H,scrollW:doc.documentElement.scrollWidth,clientW:doc.documentElement.clientWidth,img:box(q('.hero-art img')),caption:box(q('.hero-art figcaption')),summary:box(q('.hero-summary')||q('.hero-bottom')),hero:box(q('.hero')),h1:box(q('.hero h1')),desc:box(q('.hero-description'))};
