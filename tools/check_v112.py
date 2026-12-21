# -*- coding: utf-8 -*-
"""꼬마베이스볼 v112 검수 (390x844) — 로딩·여백 정리
1) 콜드 로드: load 이벤트 시점 요청 수/바이트 (v111 실측 524요청·8.25MB@load+3s)
   - 얼굴 칩(players/)·치비·BGM이 첫 화면 구간에 없어야 한다
2) 허브 하단 바로가기 줄이 탭바에 가려지지 않는다 (top/bottom 스크롤 모두)
3) 창단→바로 경기로 진입이 여전히 된다 (지연 로딩이 경기 진입을 막지 않음)
4) 명성 시즌 상한 110 · 감독 단계 문턱 확인 (보고용, 조정 없음)
실행: python3 -m http.server 8792 (저장소 루트) 후 python3 tools/check_v112.py
"""
import asyncio, os, sys, json
from playwright.async_api import async_playwright

URL = os.environ.get('URL') or 'http://127.0.0.1:8792/?v=112'
SHOT = os.environ.get('SHOT') or os.path.expanduser('~/workspace/projects/dot-baseball-v112-hub.png')
RES = []

def ok(name, cond, detail=''):
    RES.append(bool(cond))
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + str(detail)[:300], flush=True)

async def main():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(executable_path=os.path.expanduser('~/.cache/ms-playwright/chromium-1260/chrome-linux64/chrome'))
        ctx = await browser.new_context(viewport={'width': 390, 'height': 844})
        page = await ctx.new_page()
        errs, reqs = [], []
        page.on('pageerror', lambda e: errs.append(str(e)))
        async def onresp(r):
            try:
                n = len(await r.body())
            except Exception:
                n = 0
            reqs.append((r.url, n))
        page.on('response', lambda r: asyncio.create_task(onresp(r)))
        await page.goto(URL, wait_until='load')
        await asyncio.sleep(0.3)
        at_load = list(reqs)
        await page.wait_for_timeout(1500)
        early = list(reqs)
        def summ(rs):
            return {'reqs': len(rs), 'bytes': sum(n for _, n in rs),
                    'players': sum(1 for u, _ in rs if '/players/' in u),
                    'chibi': sum(1 for u, _ in rs if '/chibi/' in u),
                    'bgm': sum(1 for u, _ in rs if '/audio/bgm/' in u)}
        print('LOAD', json.dumps(summ(at_load)))
        print('EARLY+1.5s', json.dumps(summ(early)))
        s = summ(early)
        ok('첫 화면 구간 요청 60건 미만 (v111 524)', s['reqs'] < 60, s)
        ok('첫 화면 구간 4.2MB 미만 (v111 8.25MB)', s['bytes'] < 4_200_000, s['bytes'])
        ok('얼굴 칩·치비·BGM 첫 화면 구간 0건', s['players'] == 0 and s['chibi'] == 0 and s['bgm'] == 0, s)
        title = await page.evaluate("() => document.title")
        ok('타이틀 v112', 'v112' in title, title)

        # 창단 → 허브 기하
        for sel in ['[data-act="tsnew"]', '#introSkip', '.schRow', '[data-act="next"]', '[data-act="dall"]', '[data-act="make"]']:
            el = await page.query_selector(sel)
            assert el, 'missing ' + sel
            await el.click(); await page.wait_for_timeout(900)
        await page.evaluate("() => { const m = document.getElementById('mgrTut'); if (m && !m.classList.contains('hidden')) document.getElementById('mtNext').click(); }")
        await page.wait_for_timeout(700)
        for label, scroll in [('top', 0), ('bottom', 99999)]:
            await page.evaluate(f"() => {{ const hb = document.getElementById('hubBody'); hb.scrollTop = {scroll}; }}")
            await page.wait_for_timeout(400)
            g = await page.evaluate("""() => { const hb = document.getElementById('hubBody'),
                l = document.querySelector('.homeLinks'), t = document.querySelector('.hubTabs');
                const lr = l.getBoundingClientRect();
                return { linksBot: Math.round(lr.bottom), tabsTop: Math.round(t.getBoundingClientRect().top),
                         hbBot: Math.round(hb.getBoundingClientRect().bottom) }; }""")
            ok(f'허브 바로가기 줄 탭바에 안 가림 ({label})', g['linksBot'] <= g['tabsTop'] - 4, g)
            if label == 'top':
                await page.screenshot(path=SHOT)

        # 경기 진입 (지연 로딩이 막지 않는지)
        await page.evaluate("() => showHub('dash')")
        await page.wait_for_timeout(600)
        await page.evaluate("() => { const m = document.getElementById('mgrTut'); if (m && !m.classList.contains('hidden')) document.getElementById('mtNext').click(); }")
        await page.wait_for_timeout(500)
        await page.evaluate("() => { const el = document.querySelector('[data-act=\"homeplay\"]'); if (el) el.click(); }")
        await page.wait_for_timeout(1500)
        mound = await page.evaluate("() => !!document.querySelector('[data-mgo]')")
        ok('허브에서 경기 진입(마운드 시트)', mound, mound)

        fame = await page.evaluate("() => ({ cap: FAME105.perSeason, tiers: MGTIER.map(t => t.f), fame: CLUB.fame })")
        print('FAME', json.dumps(fame))
        ok('명성 시즌 상한 110 유지', fame['cap'] == 110, fame)

        ok('pageerror 0', len(errs) == 0, errs[:3])
        await browser.close()
    print('RESULT %d/%d' % (sum(RES), len(RES)))
    sys.exit(0 if all(RES) else 1)

asyncio.run(main())
