# -*- coding: utf-8 -*-
"""꼬마베이스볼 v111 검수 (390x844) — 온보딩 압축
1) 신규 시작 최단 경로 클릭 수: 타이틀→오프닝 건너뛰기→학교→다음→25명 한 번에→창단하고 바로 경기로→이대로 경기 시작 = 7클릭 (v110 기준 16클릭)
2) 튜토리얼 분산: 창단 완료(허브) 시 카드 1장만, [확인] 후 닫힘+단계 저장, 다음 허브 복귀 때 다음 장
3) 튜토리얼 카드 [바로 경기로] 출구
4) 기존 세이브 이어하기 영향 없음
실행: python3 -m http.server 8791 (저장소 루트) 후 python3 tools/check_v111.py
"""
import asyncio, os, sys
from playwright.async_api import async_playwright

URL = os.environ.get('URL') or 'http://127.0.0.1:8791/?v=111'
SHOT = os.environ.get('SHOT') or os.path.expanduser('~/workspace/projects/dot-baseball-v111-onboarding.png')
RES = []

def ok(name, cond, detail=''):
    RES.append(bool(cond))
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + str(detail)[:300], flush=True)

async def main():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(executable_path=os.path.expanduser('~/.cache/ms-playwright/chromium-1260/chrome-linux64/chrome'))
        ctx = await browser.new_context(viewport={'width': 390, 'height': 844})
        page = await ctx.new_page()
        errs = []
        page.on('pageerror', lambda e: errs.append(str(e)))
        await page.goto(URL)
        await page.wait_for_timeout(2500)

        clicks = 0
        async def tap(sel, wait=700):
            nonlocal clicks
            el = await page.query_selector(sel)
            assert el, 'missing ' + sel
            await el.click(); clicks += 1
            await page.wait_for_timeout(wait)

        # 1) 최단 경로
        await tap('[data-act="tsnew"]')
        await tap('#introSkip')
        await tap('.schRow')
        await tap('[data-act="next"]')
        await page.screenshot(path=SHOT)
        await tap('[data-act="dall"]')
        cnt = await page.evaluate("() => wzCount()")
        ok('25명 한 번에 뽑기', cnt == 25, cnt)
        await tap('[data-act="makeplay"]', 1500)
        mound = await page.evaluate("() => !!document.querySelector('[data-mgo]')")
        ok('창단하고 바로 경기로 → 마운드 시트', mound, mound)
        await tap('[data-mgo]', 1500)
        game = await page.evaluate("() => ({ started: st.started, over: st.over })")
        ok('첫 경기 시작', game['started'], game)
        ok('최단 경로 클릭 수 7 (v110 16)', clicks == 7, clicks)

        # 4) 기존 세이브 이어하기: 새로고침 후 타이틀 이어하기 존재
        await page.reload(); await page.wait_for_timeout(2500)
        cont = await page.evaluate("() => { const c = document.getElementById('tsContinue'); return c && !c.hidden; }")
        ok('기존 세이브 이어하기 표시', cont, cont)

        # 2) 튜토리얼 분산: 새 컨텍스트에서 창단 완료(허브) 경로
        ctx2 = await browser.new_context(viewport={'width': 390, 'height': 844})
        p2 = await ctx2.new_page()
        p2.on('pageerror', lambda e: errs.append(str(e)))
        await p2.goto(URL); await p2.wait_for_timeout(2500)
        for sel in ['[data-act="tsnew"]', '#introSkip', '.schRow', '[data-act="next"]', '[data-act="dall"]', '[data-act="make"]']:
            el = await p2.query_selector(sel); await el.click(); await p2.wait_for_timeout(900)
        tut = await p2.evaluate("() => ({ open: !document.getElementById('mgrTut').classList.contains('hidden'), step: document.getElementById('mtStep').textContent, next: document.getElementById('mtNext').textContent, play: !document.getElementById('mtPlay').hidden })")
        ok('튜토리얼 카드 1장 분산 표시', tut['open'] and tut['step'].startswith('1') and tut['next'] == '확인' and tut['play'], tut)
        await p2.click('#mtNext'); await p2.wait_for_timeout(600)
        after = await p2.evaluate("() => ({ open: !document.getElementById('mgrTut').classList.contains('hidden'), step: (CLUB.tut || {}).mgrStep })")
        ok('확인 후 닫힘+단계 저장', not after['open'] and after['step'] == 1, after)
        await p2.evaluate("() => showHub('dash')"); await p2.wait_for_timeout(1200)
        tut2 = await p2.evaluate("() => ({ open: !document.getElementById('mgrTut').classList.contains('hidden'), step: document.getElementById('mtStep').textContent })")
        ok('다음 허브 복귀 때 2번째 카드', tut2['open'] and tut2['step'].startswith('2'), tut2)

        # 3) 카드에서 바로 경기로
        await p2.click('#mtPlay'); await p2.wait_for_timeout(1200)
        mound2 = await p2.evaluate("() => !!document.querySelector('[data-mgo]')")
        ok('튜토리얼 바로 경기로 출구', mound2, mound2)

        ok('pageerror 0', len(errs) == 0, errs[:3])
        await browser.close()
    print('RESULT %d/%d' % (sum(RES), len(RES)))
    sys.exit(0 if all(RES) else 1)

asyncio.run(main())
