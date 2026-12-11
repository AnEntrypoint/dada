import argparse, base64, json, os, shutil, socket, subprocess, tempfile, time, urllib.request
from websockets.sync.client import connect


def find_chrome():
    cand = [os.environ.get('CHROME'), '/usr/bin/chromium', '/usr/bin/chromium-browser', '/usr/bin/google-chrome', '/opt/pw-browsers/chromium']
    for c in cand:
        if c and os.path.exists(c):
            return c
    return shutil.which('chromium') or shutil.which('google-chrome') or '/usr/bin/chromium'


CSS_READY = """[...document.styleSheets].some(s => { try { return [...s.cssRules].some(r => r.cssText.includes('hero-cta')); } catch (e) { return false; } })"""


READ = """(() => {
  const e = document.querySelector(%(target)s);
  const c = getComputedStyle(e);
  const a = e.getAnimations()[0];
  const p = e.parentElement;
  const pc = getComputedStyle(p);
  const pa = p.getAnimations()[0];
  return JSON.stringify({
    focused: document.activeElement === e,
    fv: e.matches(':focus-visible'),
    op: c.opacity, anim: c.animationName, ct: a ? Math.round(a.currentTime) : null, st: a ? a.playState : null,
    parent: p.className, pOp: pc.opacity, pAnim: pc.animationName, pCt: pa ? Math.round(pa.currentTime) : null,
    t: Math.round(performance.now())
  });
})()"""


FILTER = r"""[...document.querySelectorAll('a[href],button,input,select,textarea,summary,[tabindex]:not([tabindex="-1"])')].filter(e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && !e.closest('[hidden],[inert]') && !e.disabled; })"""
FOCUSABLE = "JSON.stringify((" + FILTER + ").map((e, i) => { const r = e.getBoundingClientRect(); return {i: i, tag: e.tagName, text: (e.textContent || e.getAttribute('aria-label') || '').trim().replace(/\\s+/g, ' ').slice(0, 40), x: Math.round(r.left), y: Math.round(r.top + scrollY), w: Math.round(r.width), h: Math.round(r.height)}; }))"
STEP = "JSON.stringify((() => { const L = " + FILTER + "; const e = document.activeElement; const cs = e ? getComputedStyle(e) : null; return {i: L.indexOf(e), fv: !!e && e.matches(':focus-visible'), tag: e ? e.tagName : null, fc: matchMedia('(forced-colors: active)').matches, ol: cs ? cs.outlineStyle + ' ' + cs.outlineWidth + ' ' + cs.outlineColor : null}; })())"


def sequence(ev, press, a, shot=None):
    listing = json.loads(ev(FOCUSABLE))
    stops = []
    for i in range(a.sequence):
        press()
        stops.append(json.loads(ev(STEP)))
        if shot and a.shot_stops:
            shot(os.path.join(a.shot_stops, 'stop-%02d-%d.png' % (i, a.width)))
    return {'width': a.width, 'count': len(listing), 'list': listing, 'stops': stops}


def main():
    ap = argparse.ArgumentParser(description='Send real Tab key presses and read a focus target and its parent.')
    ap.add_argument('src', help='a file path or an http(s) URL')
    ap.add_argument('--width', type=int, default=651)
    ap.add_argument('--height', type=int, default=800)
    ap.add_argument('--target', default='.hero-cta', help='CSS selector of the focus target')
    ap.add_argument('--mode', choices=['focus-early', 'blur-after'], default='focus-early')
    ap.add_argument('--presses', type=int, default=16)
    ap.add_argument('--no-wait-css', action='store_true', help='press Tab before the stylesheet has applied')
    ap.add_argument('--sequence', type=int, default=0, help='press Tab this many times and record every focus stop in DOM order')
    ap.add_argument('--shot-stops', default='', help='directory for a viewport PNG after each real Tab press (with --sequence)')
    ap.add_argument('--forced-colors', action='store_true', help='emulate forced-colors: active before the presses')
    a = ap.parse_args()
    url = a.src if a.src.startswith('http') else 'file://' + os.path.abspath(a.src)
    sock = socket.socket()
    sock.bind(('127.0.0.1', 0))
    port = sock.getsockname()[1]
    sock.close()
    profile = tempfile.mkdtemp(prefix='tab-probe-')
    proc = subprocess.Popen([find_chrome(), '--headless=new', '--no-sandbox', '--disable-gpu', '--allow-file-access-from-files', '--hide-scrollbars', '--remote-debugging-port=%d' % port, '--user-data-dir=' + profile, '--window-size=%d,%d' % (a.width, a.height), 'about:blank'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        page = None
        for _ in range(200):
            try:
                page = [t for t in json.load(urllib.request.urlopen('http://127.0.0.1:%d/json' % port)) if t.get('type') == 'page'][0]
                break
            except Exception:
                time.sleep(0.05)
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

        def ev(expr):
            return call('Runtime.evaluate', {'expression': expr, 'returnByValue': True}).get('result', {}).get('value')

        def shot(path):
            with open(path, 'wb') as f:
                f.write(base64.b64decode(call('Page.captureScreenshot', {'format': 'png'})['data']))

        def press():
            for kind in ('keyDown', 'keyUp'):
                call('Input.dispatchKeyEvent', {'type': kind, 'key': 'Tab', 'code': 'Tab', 'windowsVirtualKeyCode': 9, 'nativeVirtualKeyCode': 9})

        call('Page.enable')
        call('Runtime.enable')
        call('Emulation.setDeviceMetricsOverride', {'width': a.width, 'height': a.height, 'deviceScaleFactor': 1, 'mobile': False})
        if a.forced_colors:
            call('Emulation.setEmulatedMedia', {'features': [{'name': 'forced-colors', 'value': 'active'}]})
        call('Page.navigate', {'url': url})
        for _ in range(400):
            if ev('document.readyState') in ('interactive', 'complete'):
                break
            time.sleep(0.002)
        if not a.no_wait_css:
            for _ in range(1000):
                if ev(CSS_READY):
                    break
                time.sleep(0.005)
        css_ready = ev(CSS_READY)
        if a.sequence:
            print(json.dumps(sequence(ev, press, a, shot)))
            ws.close()
            return
        if a.mode == 'blur-after':
            for _ in range(800):
                if ev('(() => { const as = document.getAnimations(); return as.length > 0 && as.every(x => x.playState === "finished"); })()'):
                    break
                time.sleep(0.01)
        target = json.dumps(a.target)
        for _ in range(a.presses):
            press()
            if ev('document.activeElement.matches(%s)' % target):
                break
        if a.mode == 'blur-after':
            press()
            time.sleep(0.05)
        out = json.loads(ev(READ % {'target': target}))
        print(json.dumps({'width': a.width, 'target': a.target, 'mode': a.mode, 'cssReady': css_ready, 'read': out}))
        ws.close()
    finally:
        proc.kill()
        shutil.rmtree(profile, ignore_errors=True)


if __name__ == '__main__':
    main()
