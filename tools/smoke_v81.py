# -*- coding: utf-8 -*-
"""v81 스모크 — 부팅 → 타이틀 화면 표시/번쩍임/레이아웃 확인(390×844)."""
import asyncio, json, os
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v81'
URL = 'http://127.0.0.1:8781/?v=81'
W, H = 390, 844
LOG = []


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                   is_mobile=True, has_touch=True, locale='ko-KR')
        page = await ctx.new_page()
        page.on('console', lambda m: LOG.append({'t': m.type, 'x': m.text[:300]}) if m.type in ('error', 'warning') else None)
        page.on('pageerror', lambda e: LOG.append({'t': 'pageerror', 'x': str(e)[:400]}))
        page.on('response', lambda r: LOG.append({'t': 'http', 'x': r.url[-50:], 's': r.status}) if r.status >= 400 else None)
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.wait_for_timeout(300)
        # 부팅 직후(0.3초) 상태 — 창단 화면이 아니라 타이틀이어야 한다
        early = await page.evaluate("() => ({ ts: (()=>{const e=document.getElementById('titleScreen');return !!e && !e.classList.contains('hidden') && e.getBoundingClientRect().height>200;})(), create: (()=>{const e=document.getElementById('create');return !e.classList.contains('hidden');})(), hub: (()=>{const e=document.getElementById('hub');return !e.classList.contains('hidden');})(), intro: (()=>{const e=document.getElementById('intro');return !e.classList.contains('hidden');})() })")
        print('EARLY', json.dumps(early, ensure_ascii=False))
        await page.wait_for_timeout(1200)
        st = await page.evaluate("() => ({ v81: !!window.__V81, title: __V81.title, screens: __V81.screens, intro: __V81.intro })")
        print('STATE', json.dumps(st, ensure_ascii=False)[:1200])
        box = await page.evaluate("""() => {
          const app = document.getElementById('app').getBoundingClientRect();
          const r = el => { if (!el) return null; const b = el.getBoundingClientRect();
            return {x: Math.round(b.x-app.x), y: Math.round(b.y-app.y), w: Math.round(b.width), h: Math.round(b.height)}; };
          const wrap = document.querySelector('#titleScreen .tsWrap');
          return { app: {w: Math.round(app.width), h: Math.round(app.height)},
            badge: r(document.querySelector('.tsBadge')), cont: r(document.getElementById('tsContinue')),
            nw: r(document.getElementById('tsNew')), foot: r(document.querySelector('.tsFoot')),
            scroll: wrap ? [wrap.scrollHeight, wrap.clientHeight] : null,
            docOverflow: document.documentElement.scrollWidth - document.documentElement.clientWidth };
        }""")
        print('BOX', json.dumps(box, ensure_ascii=False))
        await page.screenshot(path=ROOT + '/shots/v81-smoke-title-390.png')
        print('LOG', json.dumps(LOG, ensure_ascii=False)[:2000])
        await br.close()

asyncio.run(main())
