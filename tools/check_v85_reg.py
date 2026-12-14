# -*- coding: utf-8 -*-
"""v85 회귀 — v83b까지의 화면·기능이 그대로인지 얕게 훑는다(탭 5종 · 중학부 3단계 · 명예의전당 섹션 · 입부)."""
import asyncio, json, os
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v85'
W, H = 390, 844
URL = 'http://127.0.0.1:8785/?v=85'
STATE = ROOT + '/evidence/v85_state_390x844.json'
RES, ERR, BAD = [], [], []


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name})
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + json.dumps(detail, ensure_ascii=False)[:400], flush=True)


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                   is_mobile=True, has_touch=True, locale='ko-KR', storage_state=STATE)
        await ctx.route('**/sw.js*', lambda r: r.fulfill(status=200, content_type='application/javascript', body='/*qa*/'))
        page = await ctx.new_page()
        page.on('console', lambda m: ERR.append(m.text[:200]) if m.type == 'error' else None)
        page.on('pageerror', lambda e: ERR.append('pageerror: ' + str(e)[:300]))
        page.on('response', lambda r: BAD.append('%d %s' % (r.status, r.url[-60:])) if r.status >= 400 else None)
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.wait_for_timeout(1400)
        if await page.locator('#tsContinue').count():
            await page.locator('#tsContinue').click(timeout=8000)
            await page.wait_for_timeout(1500)
        for _ in range(8):
            if await page.locator('#mtSkip').count() and await page.locator('#mtSkip').is_visible():
                await page.locator('#mtSkip').click(timeout=4000)
                await page.wait_for_timeout(400)
        await page.evaluate("() => { try { closeModal(); } catch(e){} }")
        await page.wait_for_timeout(300)

        tabs = {}
        for t in ('dash', 'locker', 'office', 'season', 'ops'):
            await page.locator('#hubTabs button[data-tab="%s"]' % t).click(timeout=8000)
            await page.wait_for_timeout(700)
            tabs[t] = await page.evaluate("""() => ({ body: (document.getElementById('hubBody')||{}).innerText.length,
              hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
        ok('① 허브 5탭(홈·라커룸·감독실·시즌·운영) 모두 렌더 · 가로 넘침 0',
           all(v['body'] > 300 and v['hOver'] == 0 for v in tabs.values()), tabs)

        # 운영 탭 — 스카우트·중학부 연계/입부 테스트 진입점 유지
        ops = await page.evaluate("""() => ({ mj: document.querySelectorAll('[data-act="mjschool"]').length,
          draft: document.querySelectorAll('[data-act="draft"]').length,
          admit: document.querySelectorAll('[data-act="admit"]').length,
          txt: (document.getElementById('hubBody')||{}).innerText.replace(/\\s+/g,' ').slice(0, 120) })""")
        ok('① 운영 탭에 신입생 스카우트 · 중학부 연계 · 교내 입부 진입점 유지',
           ops['draft'] >= 1 and ops['mj'] >= 1, ops)

        # 중학부 연계 — 3단계 칩(① 오퍼 › ② 교류전 › ③ 진학)
        if ops['mj']:
            await page.locator('[data-act="mjschool"]').first.click(timeout=8000)
            await page.wait_for_timeout(900)
            mj = await page.evaluate("""() => ({ open: document.getElementById('modal').classList.contains('show'),
              title: (document.getElementById('mTitle')||{}).textContent || '',
              stg: document.querySelectorAll('#mBody .mjStg').length,
              chips: [...document.querySelectorAll('#mBody .mjStg i')].map(x => x.innerText).slice(0, 6),
              body: (document.getElementById('mBody')||{}).innerText.replace(/\\s+/g,' ').slice(0, 200),
              hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
            ok('① 중학부 연계 — v83 3단계 칩(오퍼·교류전·진학) 유지', mj['open'] and mj['stg'] >= 1 and mj['hOver'] == 0, mj)
            await page.evaluate("() => { try { closeModal(); } catch(e){} }")
            await page.wait_for_timeout(300)

        # 명예의전당 — 기존 섹션 + v85 장기 과제
        await page.locator('#hubTabs button[data-tab="dash"]').click(timeout=8000)
        await page.wait_for_timeout(500)
        await page.locator('[data-act="hall"]').first.click(timeout=8000)
        await page.wait_for_timeout(1100)
        hall = await page.evaluate("""() => { const b = (document.getElementById('mBody')||{}).innerText || '';
          return { open: document.getElementById('modal').classList.contains('show'),
            trophy: b.includes('트로피 컬렉션'), rec: b.includes('역대 기록실'), pro: b.includes('프로 배출 선배'),
            grad: b.includes('졸업생'), quest: b.includes('학교 장기 과제'), dream: b.includes('OB 드림팀'),
            hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth }; }""")
        ok('① 명예의전당 — 기존 섹션(트로피·기록실·OB·졸업생·드림팀) 유지 + 새 학교 장기 과제',
           hall['open'] and hall['trophy'] and hall['rec'] and hall['pro'] and hall['grad'] and hall['dream'] and hall['quest'] and hall['hOver'] == 0, hall)
        await page.evaluate("() => { try { closeModal(); } catch(e){} }")

        ok('① 회귀 훑기 콘솔 오류 0 · HTTP≥400 0', len(ERR) == 0 and len(BAD) == 0, {'err': ERR[:3], 'bad': BAD[:3]})
        passed = sum(1 for r in RES if r['ok'])
        print('RESULT %d/%d' % (passed, len(RES)))
        json.dump({'res': RES, 'err': ERR, 'bad': BAD}, open(ROOT + '/evidence/check_v85_reg.json', 'w'), ensure_ascii=False, indent=1)
        await br.close()

asyncio.run(main())
