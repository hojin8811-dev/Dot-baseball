"""같은 구단 세이브로 before(옛 초상화)/after(v73) 로스터를 나란히 캡처한다.

  python3 tools/shot_pair.py --dump            # 현재(v73) 자산으로 구단 생성 → 세이브 저장
  python3 tools/shot_pair.py --old             # --dump 로 만든 세이브를 그대로 열고, 옛 초상화로 캡처
  python3 tools/shot_pair.py --new             # 같은 세이브 · 새 초상화로 캡처
"""
import asyncio, functools, http.server, json, os, socketserver, sys, threading
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v72'
OLD = ROOT + '/gen/old'
SAVE = ROOT + '/gen/save_v73.json'
BASE = ['']
USE_OLD = '--old' in sys.argv
DUMP = '--dump' in sys.argv
TAG = 'old' if USE_OLD else 'new'


class Q(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        rel = path.split('?', 1)[0].lstrip('/')
        if USE_OLD and rel.startswith('assets/players/'):
            cand = os.path.join(OLD, os.path.basename(rel))
            if os.path.exists(cand):
                return cand
        return super().translate_path(path)

    def log_message(self, *a):
        pass


def serve():
    handler = functools.partial(Q, directory=ROOT)
    httpd = socketserver.ThreadingTCPServer(('127.0.0.1', 0), handler)
    httpd.daemon_threads = True
    BASE[0] = 'http://127.0.0.1:%d/' % httpd.server_address[1]
    httpd.serve_forever()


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


async def main():
    th = threading.Thread(target=serve, daemon=True); th.start()
    await asyncio.sleep(0.5)
    shots = f'{ROOT}/shots/pair'
    os.makedirs(shots, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True)
        if not DUMP and os.path.exists(SAVE):
            raw = open(SAVE).read()
            await ctx.add_init_script("try{localStorage.setItem('kbb5_club_v1', %s)}catch(e){}" % json.dumps(raw))
        page = await ctx.new_page()
        errs = []
        page.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        page.on('pageerror', lambda e: errs.append('PAGEERROR ' + str(e)))
        await page.goto(BASE[0] + '?v=73', wait_until='load'); await page.wait_for_timeout(1200)
        if DUMP:
            await make_club(page)
            raw = await page.evaluate("() => localStorage.getItem('kbb5_club_v1')")
            open(SAVE, 'w').write(raw)
            print('saved', len(raw))
        await page.wait_for_timeout(600)
        await page.evaluate("() => { try { const b=document.getElementById('introSkip'); if(b && b.offsetParent!==null) b.click(); } catch(e){} }")
        await page.wait_for_timeout(500)
        await page.evaluate("() => { try { if (document.getElementById('intro') && !document.getElementById('intro').classList.contains('hidden')) document.getElementById('introSkip').click(); } catch(e){} }")
        await page.wait_for_timeout(400)
        arts = await page.evaluate("""() => ({ bat: CLUB.bat.map(p => [p.name, p.art]), pit: CLUB.pit.map(p => [p.name, p.art]) })""")
        await page.evaluate("() => openRoster()"); await page.wait_for_timeout(800)
        await page.screenshot(path=f'{shots}/{TAG}_roster_a.png')
        await page.evaluate("() => { const s=document.querySelector('#hubMain')||document.body; window.scrollTo(0,0); const el=[...document.querySelectorAll('*')].find(e=>e.scrollHeight>e.clientHeight+40 && e.clientHeight>300); if(el) el.scrollTop=560; }")
        await page.wait_for_timeout(500)
        await page.screenshot(path=f'{shots}/{TAG}_roster_b.png')
        await page.evaluate("""async () => { const p = CLUB.bat[0]; openDetail(p.pid, false); await new Promise(s=>setTimeout(s,800)); }""")
        await page.screenshot(path=f'{shots}/{TAG}_detail.png')
        print(TAG, 'arts', json.dumps(arts, ensure_ascii=False)[:300], 'errs', errs[:3])
        await b.close()


asyncio.run(main())
