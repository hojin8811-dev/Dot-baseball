# -*- coding: utf-8 -*-
"""v85 부팅 스모크 — 콘솔 오류·HTTP≥400·가로 넘침만 본다(기능 검수는 check_v85.py)."""
import asyncio, json, os
from playwright.async_api import async_playwright

W = int(os.environ.get('VW', '390')); H = int(os.environ.get('VH', '844'))
URL = os.environ.get('URL') or 'http://127.0.0.1:8785/?v=85'
ERR = []; BAD = []; LOG = []


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=swiftshader', '--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
        pg.on('console', lambda m: (ERR.append(m.text) if m.type == 'error' else LOG.append(m.text)))
        pg.on('pageerror', lambda e: ERR.append('pageerror: ' + str(e)))
        pg.on('response', lambda r: BAD.append('%d %s' % (r.status, r.url)) if r.status >= 400 else None)
        await pg.goto(URL, wait_until='domcontentloaded')
        await pg.wait_for_timeout(2600)
        info = await pg.evaluate("""() => {
          const app = document.getElementById('app').getBoundingClientRect();
          const t = document.getElementById('titleScreen');
          return { ver: (window.__KBB && window.__KBB.ver) || null,
                   title: (document.querySelector('#titleScreen .tsKick i') || {}).textContent || '',
                   appW: Math.round(app.width), vw: innerWidth,
                   overflowX: document.documentElement.scrollWidth - innerWidth,
                   titleShown: t ? !t.classList.contains('hidden') : false,
                   brand: (document.querySelector('.brand i') || {}).textContent || '' };
        }""")
        print(json.dumps(info, ensure_ascii=False))
        print('CONSOLE_ERR', len(ERR), ERR[:4])
        print('HTTP_BAD', len(BAD), BAD[:4])
        await pg.screenshot(path='/workspace/work-kbb-v85/shots/v85-boot-%dx%d.png' % (W, H))
        await b.close()

asyncio.run(main())
