# -*- coding: utf-8 -*-
"""v81 동선 회귀 — (1) v80 세이브(실제 브라우저 프로필) 호환 (2) 창단 후 홈 동작(훈련·플레이 볼) 실클릭."""
import asyncio, json, os, shutil, time
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v81'
LIVE = os.environ.get('LIVE') == '1'
URL = ('https://hojin8811-dev.github.io/Dot-baseball/?v=81' if LIVE else 'http://127.0.0.1:8781/?v=81')
OLD = '/workspace/work-kbb-v80/live-v80-390'
PROF = ROOT + '/dbg/prof81-old'
SHOTS = ROOT + ('/evidence' if LIVE else '/shots')
RES, LOG = [], []


def ok(name, cond, detail=''):
    RES.append({'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + json.dumps(detail, ensure_ascii=False)[:300] if detail else ''), flush=True)


async def main():
    if os.path.exists(PROF):
        shutil.rmtree(PROF)
    shutil.copytree(OLD, PROF)
    async with async_playwright() as p:
        br = await p.chromium.launch_persistent_context(PROF, viewport={'width': 390, 'height': 844},
                                                        is_mobile=True, has_touch=True, locale='ko-KR',
                                                        args=['--autoplay-policy=no-user-gesture-required'])
        page = br.pages[0] if br.pages else await br.new_page()
        page.on('console', lambda m: LOG.append({'t': m.type, 'x': m.text[:200]}) if m.type == 'error' else None)
        page.on('pageerror', lambda e: LOG.append({'t': 'pageerror', 'x': str(e)[:300]}))
        await page.goto(URL, wait_until='load', timeout=90000)
        await page.wait_for_timeout(1800)
        st = await page.evaluate("() => ({ v: (()=>{try{return JSON.parse(localStorage.getItem('kbb5_club_v1')).v}catch(e){return 'none'}})(), title: __V81.title })")
        ok('v80 세이브 프로필 → v81 부팅: 타이틀 + [이어하기] 표시(c.v 38)',
           st['title']['save'] is not None and not st['title']['cont']['hidden'] and st['v'] == 38,
           st)
        await page.screenshot(path=SHOTS + '/v81-020-old-save-title-390.png')
        await page.click('#tsContinue', timeout=9000)
        await page.wait_for_timeout(1400)
        for _ in range(8):
            if await page.evaluate("() => { const el=document.getElementById('mgrTut'); return !el || el.classList.contains('hidden'); }"):
                break
            await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
            await page.wait_for_timeout(250)
        s1 = await page.evaluate("() => __V81.screens")
        ok('v80 세이브 → [이어하기] → 홈 진입(구단·시즌 데이터 유지)',
           s1['hub'] and not s1['title'], s1)
        await page.screenshot(path=SHOTS + '/v81-021-old-save-hub-390.png')

        # 홈 동작 회귀 — 훈련 → 닫기 → 플레이 볼 → 마운드 시트 → 경기 시작
        await page.click('[data-act="train"]', timeout=9000)
        await page.wait_for_timeout(1200)
        tr = await page.evaluate("() => { const e=document.getElementById('train'); return !!e && !e.classList.contains('hidden'); }")
        await page.evaluate("() => { try { closeTrain(); } catch(e){} }")
        await page.wait_for_timeout(500)
        ok('홈 [훈련하기] → 훈련장 열림', tr, {})
        await page.click('[data-act="homeplay"]', timeout=9000)
        await page.wait_for_timeout(900)
        mound = await page.evaluate("() => ({ modal: document.getElementById('modal').classList.contains('show'), t: document.getElementById('mTitle').textContent })")
        await page.screenshot(path=SHOTS + '/v81-022-mound-390.png')
        go = await page.locator('[data-mgo]').count()
        if go:
            await page.click('[data-mgo]', timeout=9000)
        await page.wait_for_timeout(2600)
        gm = await page.evaluate("() => ({ started: st.started, over: st.over, stage: st.stage, hub: !document.getElementById('hub').classList.contains('hidden') })")
        ok('홈 [플레이 볼] → 마운드 시트 → 경기 시작(경기 화면 진입)',
           mound['modal'] and '마운드' in mound['t'] and gm['started'] and not gm['over'] and not gm['hub'],
           {'mound': mound, 'game': gm})
        await page.screenshot(path=SHOTS + '/v81-023-game-start-390.png')
        ok('콘솔 오류 0', not [l for l in LOG if l['t'] in ('error', 'pageerror')], LOG[:3])
        npass = sum(1 for r in RES if r['ok'])
        print('=== %d/%d PASS ===' % (npass, len(RES)))
        json.dump({'live': LIVE, 'pass': npass, 'total': len(RES), 'res': RES}, open(ROOT + '/evidence/flow_v81%s.json' % ('_live' if LIVE else ''), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        await br.close()

asyncio.run(main())
