const { chromium } = require('playwright');
(async () => {
  const tag = process.argv[2] || 'a';
  const views = [['side', 1.57, 0.06], ['front34', 2.5, 0.1], ['back34', 0.6, 0.12]];
  const br = await chromium.launch({ args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
  const p = await br.newPage({ viewport: { width: 900, height: 620 } });
  p.on('pageerror', e => console.log('[pageerror]', e.message.slice(0,300)));
  await p.goto(`http://127.0.0.1:3000/?shot=1&hour=15.2&freeze=1&as=studio&name=Studio&at=0,0&heading=-1.31&yaw=1.57&pitch=0.06&dist=8.5`);
  await p.waitForFunction(() => window.__ph?.ready, null, { timeout: 90000 });
  await p.evaluate(() => { document.getElementById('intro')?.classList.add('gone'); document.getElementById('hud').style.opacity = 0; document.getElementById('toast').style.display='none'; });
  const out = [];
  for (const [n, yaw, pitch] of views) {
    await p.evaluate(([y, pi]) => window.__ph.setCam({ yaw: y, pitch: pi, dist: 8.5 }), [yaw, pitch]);
    await p.waitForTimeout(1500);
    await p.screenshot({ path: `st-${tag}-${n}.png` }); out.push(`st-${tag}-${n}.png`);
  }
  await br.close();
})();
