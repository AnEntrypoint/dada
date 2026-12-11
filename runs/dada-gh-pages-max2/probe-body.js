const out=[];
for(const el of doc.querySelectorAll('body *')){const t=(el.textContent||'').trim(); const px=parseFloat(getComputedStyle(el).fontSize); if(/^(P|LI|DD)$/.test(el.tagName)&&t.length>60&&px<15) out.push(el.tagName+'.'+(el.className||'')+' px='+px+' len='+t.length);}
return JSON.stringify({w:W, body:out});
