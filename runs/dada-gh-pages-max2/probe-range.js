const spans=[...doc.querySelectorAll('.range-uses span')].map(e=>{const r=e.getBoundingClientRect();return JSON.stringify({t:e.textContent,top:Math.round(r.top),h:Math.round(r.height),fs:getComputedStyle(e).fontSize,ff:getComputedStyle(e).fontFamily.split(',')[0]});});
const sec=doc.querySelector('.deliverable-section'); const r=sec.getBoundingClientRect();
return JSON.stringify({w:W, docH:doc.documentElement.scrollHeight, secH:Math.round(r.height), spans, bodyWords: doc.body.innerText.split(/\s+/).length});
