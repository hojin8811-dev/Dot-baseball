# -*- coding: utf-8 -*-
"""v82 부팅 스모크 — 문법/콘솔 오류 · 훅 존재 · 타이틀."""

import asyncio, json, os
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'http://127.0.0.1:8782/?v=82'


async def main():
    LOG = []
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2,
                                   is_mobile=True, has_touch=True, locale='ko-KR')
        page = await ctx.new_page()
        page.on('console', lambda m: LOG.append({'t': 'console', 'x': m.text[:300]}) if m.type == 'error' else None)
        page.on('pageerror', lambda e: LOG.append({'t': 'pageerror', 'x': str(e)[:400]}))
        page.on('requestfailed', lambda r: LOG.append({'t': 'reqfail', 'x': r.url[-70:]}))
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.wait_for_timeout(1800)
        st = await page.evaluate("""() => ({ v82: typeof __V82, tune: window.__V82 && __V82.tune,
          title: window.__V81 && __V81.title.open, brand: (document.querySelector('.brand i')||{}).textContent,
          doc: document.title, fb: !!document.getElementById('cuFb'),
          banner: window.__V82 && __V82.banner })""")
        print(json.dumps(st, ensure_ascii=False, indent=1))
        print('LOG', json.dumps(LOG[:6], ensure_ascii=False))
        await br.close()


asyncio.run(main())
