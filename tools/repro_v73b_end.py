"""v73b 버그1 — 경기 스킵으로 즉시 종료 → 결과서 → 홈 → 새 경기에서 '경기 종료 / 0 : 0' 잔상 확인.
usage: python3 tools/repro_v73b_end.py [--ver 73] [--tag before]
"""
import asyncio, functools, http.server, json, os, socketserver, sys, threading
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v73b'
BASE = ['']
VER = sys.argv[sys.argv.index('--ver') + 1] if '--ver' in sys.argv else '73'
TAG = sys.argv[sys.argv.index('--tag') + 1] if '--tag' in sys.argv else 'before'
SHOTS = f'{ROOT}/shots/end_{TAG}'


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    handler = functools.partial(Q, directory=ROOT)
    httpd = socketserver.ThreadingTCPServer(('127.0.0.1', 0), handler)
    httpd.daemon_threads = True
    BASE[0] = 'http://127.0.0.1:%d/' % httpd.server_address[1]
    httpd.serve_forever()


SCAN = """() => {
  const vis = el => { let o = 1; for (let p = el; p; p = p.parentElement) { const c = getComputedStyle(p);
      if (c.display === 'none' || c.visibility === 'hidden') return 0; o = Math.min(o, +c.opacity); } return o; };
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    if (el.querySelector('*')) continue;
    const t = (el.textContent || '').trim();
    if (!t) continue;
    const r = el.getBoundingClientRect();
    out.push({ id: el.id || null, cls: (el.className || '').toString().slice(0, 26), text: t.slice(0, 50),
               rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)],
               vis: +vis(el).toFixed(2), z: getComputedStyle(el).zIndex });
  }
  const ov = document.getElementById('overlay');
  const hf = document.getElementById('hlFast');
  return { necro: out.filter(h => h.vis > 0.02 && /경기 종료|0 *: *0/.test(h.text)),
           overlay: { hidden: ov.classList.contains('hidden'), op: getComputedStyle(ov).opacity,
                      title: document.getElementById('ovTitle').textContent, score: document.getElementById('ovScore').textContent },
           hlFast: { hidden: hf.classList.contains('hidden'),
                     hfInn: document.getElementById('hfInn').textContent, hfLast: document.getElementById('hfLast').textContent,
                     away: document.getElementById('hfAway').textContent, home: document.getElementById('hfHome').textContent },
           inning: document.getElementById('inningTxt').textContent,
           say: (document.getElementById('capT') || {}).textContent || '' };
}"""


async def make_club(page):
    await page.evaluate("() => { try { document.getElementById('introSkip').click(); } catch(e){} }")
    await page.wait_for_timeout(400)
    await page.evaluate("() => openCreate()")
    await page.wait_for_timeout(500)
    await page.click('[data-school="4"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="next"]'); await page.wait_for_timeout(250)
    await page.click('[data-act="d16"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="dp"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="make"]'); await page.wait_for_timeout(1800)
    t = await page.evaluate("() => __G.v38 ? __G.v38.tut : null")
    if t and t.get('visible'):
        await page.evaluate("() => __G.v38.tutClose(true)"); await page.wait_for_timeout(300)


async def start_match(page):
    await page.evaluate("() => { try { showHub('dash'); } catch(e){} }")
    await page.wait_for_timeout(500)
    await page.evaluate("() => { const b=document.querySelector('[data-act=\"homeplay\"]'); if(b) b.click(); }")
    await page.wait_for_timeout(800)
    opened = await page.evaluate("() => document.getElementById('modal').classList.contains('show')")
    await page.evaluate("() => { const b=document.querySelector('[data-mgo]'); if(b) b.click(); }")
    await page.wait_for_timeout(1500)
    return opened, await page.evaluate("() => (__G.st||{}).started")


async def run(w, h):
    os.makedirs(SHOTS, exist_ok=True)
    res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True)
        page = await ctx.new_page()
        errs = []
        page.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        page.on('pageerror', lambda e: errs.append('PAGEERROR ' + str(e)))
        await page.goto(BASE[0] + f'?v={VER}', wait_until='load'); await page.wait_for_timeout(1300)
        await make_club(page)
        await page.wait_for_timeout(700)

        res['g1'] = {}
        res['g1']['moundOpened'], res['g1']['started'] = await start_match(page)
        await page.wait_for_timeout(2500)
        # 스킵으로 9회까지 진행해 끝낸다
        for i in range(6):
            await page.evaluate("() => { try { adminSkipGame(); } catch(e){} }")
            await page.wait_for_timeout(1200)
            over = await page.evaluate("() => (__G.st||{}).over")
            if over:
                break
        await page.wait_for_timeout(2500)
        res['g1']['over'] = await page.evaluate("() => (__G.st||{}).over")
        res['g1_scan'] = await page.evaluate(SCAN)
        await page.screenshot(path=f'{SHOTS}/{w}x{h}_g1_over.png')

        # 결과서 → 야구부 홈
        res['home_click'] = await page.evaluate("""() => {
            const ov = document.getElementById('overlay');
            if (ov.classList.contains('hidden')) return 'hidden';
            const b = document.getElementById('btnTeams2'); if (b) { b.click(); return 'ok'; } return 'no btn';
        }""")
        await page.wait_for_timeout(1600)
        res['home'] = await page.evaluate(SCAN)
        await page.screenshot(path=f'{SHOTS}/{w}x{h}_home.png')

        # 새 경기
        res['g2'] = {}
        await start_match(page)
        await page.wait_for_timeout(1200)
        res['g2_scan'] = await page.evaluate(SCAN)
        await page.screenshot(path=f'{SHOTS}/{w}x{h}_g2_start.png')
        for i in range(25):
            inn = await page.evaluate("() => document.getElementById('inningTxt').textContent")
            if '1회말' in inn or '2회' in inn:
                break
            await page.wait_for_timeout(800)
        res['g2_first'] = await page.evaluate(SCAN)
        await page.screenshot(path=f'{SHOTS}/{w}x{h}_g2_first.png')
        res['consoleErrors'] = errs[:10]
        await b.close()
    return res


async def main():
    t = threading.Thread(target=serve, daemon=True); t.start()
    await asyncio.sleep(0.4)
    out = {}
    for (w, h) in [(390, 844)]:
        out[f'{w}x{h}'] = await run(w, h)
    print(json.dumps(out, ensure_ascii=False))


asyncio.run(main())
