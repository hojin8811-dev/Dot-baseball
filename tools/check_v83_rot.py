# -*- coding: utf-8 -*-
"""v83 로테이션 검수 — 1경기 뛴 주전을 다이아몬드에서 벤치로 내리고 2경기를 치러
그 선수가 실제로 체력을 회복하는지(연속 출장자는 더 깎이는지) 실클릭으로 확인한다."""
import asyncio, json, os
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v83'
W = int(os.environ.get('VW', '390'))
H = int(os.environ.get('VH', '844'))
URL = 'http://127.0.0.1:8783/?v=83'
SHOTS = ROOT + '/shots'
RES, LOG = [], []
_n = [0]
TAG = '%dx%d' % (W, H)


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + json.dumps(detail, ensure_ascii=False)[:400] if detail else ''), flush=True)


async def shot(page, name):
    _n[0] += 1
    p = '%s/v83-rot-%03d-%s-%s.png' % (SHOTS, _n[0], name, TAG)
    await page.screenshot(path=p, animations='allow')
    return p


async def tapv(page, sel, wait=380, nth=None):
    loc = page.locator(sel)
    n = await loc.count()
    idxs = [nth] if nth is not None else range(n)
    for i in idxs:
        if i is None or i >= n:
            continue
        try:
            el = loc.nth(i)
            if not await el.is_visible():
                continue
            await el.scroll_into_view_if_needed(timeout=6000)
            await el.click(timeout=9000)
            await page.wait_for_timeout(wait)
            return True
        except Exception:
            continue
    return False


async def clear_modal(page):
    for _ in range(6):
        if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
            return True
        await page.evaluate("() => { try { closeModal(); } catch(e){} }")
        await page.wait_for_timeout(180)
    return True


async def close_tut(page):
    for _ in range(8):
        if await page.evaluate("() => { const el=document.getElementById('mgrTut'); return !el || el.classList.contains('hidden'); }"):
            return True
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(180)
    return False


async def play_match(page, limit=int(os.environ.get('MLIMIT', '150'))):
    await tapv(page, '#hubTabs button[data-tab="dash"]', 400)
    await clear_modal(page)
    for _ in range(5):
        if not await page.locator('[data-actic], #cutGo').count():
            break
        try:
            await page.locator('[data-actic]').first.click(timeout=1500)
        except Exception:
            break
        await page.wait_for_timeout(300)
    await tapv(page, '[data-act="homeplay"]', 900)
    if not await page.locator('[data-mgo]').count():
        await clear_modal(page)
        await tapv(page, '[data-act="homeplay"]', 900)
    await tapv(page, '[data-mgo]', 2000)
    try:
        if await page.locator('[data-rate="4"]').count():
            await page.locator('[data-rate="4"]').first.click(timeout=2500)
    except Exception:
        pass
    for _ in range(int(limit / 2)):
        if await page.evaluate("() => !!st.over"):
            break
        try:
            if not await page.evaluate("() => document.getElementById('wcut').classList.contains('hidden')"):
                done = False
                if await page.locator('#wcOpts button').count():
                    try:
                        await page.locator('#wcOpts button').first.click(timeout=1500)
                        done = True
                    except Exception:
                        pass
                if not done and await page.locator('#wcGo').count():
                    try:
                        if await page.locator('#wcGo').first.is_visible():
                            await page.locator('#wcGo').first.click(timeout=1500)
                            done = True
                    except Exception:
                        pass
                if not done:
                    try:
                        await page.locator('#wcStage').click(timeout=1500, force=True)
                    except Exception:
                        pass
                await page.wait_for_timeout(500)
                continue
            if await page.locator('#caPass').count() and await page.locator('#caPass').is_visible():
                await page.locator('#caPass').click(timeout=1200)
                continue
            lb = await page.evaluate("() => (document.getElementById('boothTapLb')||{}).textContent || ''")
            if '탭하기' in lb and await page.locator('#boothTap').is_visible():
                await page.locator('#boothTap').click(timeout=1200)
                continue
            if await page.evaluate("() => !!st.paused"):
                await page.locator('#btnPause2').click(timeout=1200)
        except Exception:
            pass
        await page.wait_for_timeout(2000)
    over = await page.evaluate("() => !!st.over")
    # 결과서 닫고 홈으로
    if over:
        for sel in ('#btnOvHome', '#btnTeams2'):
            if await tapv(page, sel, 800):
                break
        await clear_modal(page)
    return over


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                   is_mobile=True, has_touch=True, locale='ko-KR')
        await ctx.route('**/sw.js*', lambda r: r.fulfill(status=200, content_type='application/javascript', body='/* qa */'))
        page = await ctx.new_page()
        page.on('console', lambda m: LOG.append({'t': 'console', 'text': m.text[:300]}) if m.type == 'error' else None)
        page.on('pageerror', lambda e: LOG.append({'t': 'pageerror', 'text': str(e)[:300]}))
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1300)
        await tapv(page, '#tsNew', 800)
        for _ in range(4):
            await tapv(page, '#introNext', 420)
        for sel, w in [('[data-school="4"]', 250), ('[data-act="next"]', 280), ('[data-act="d16"]', 240),
                       ('[data-act="dp"]', 240), ('[data-act="make"]', 2300)]:
            await tapv(page, sel, w)
        await close_tut(page)
        await clear_modal(page)

        m1 = await play_match(page)
        after1 = await page.evaluate("""() => ({ bats: (CLUB.cond49||{}).bats||[], rested: (CLUB.cond49||{}).rested||[],
          lineup: CLUB.lineup.map(e => ({ pos: e.pos, pid: e.pid, name: (findP1(e.pid)||{}).name, cond: Math.round((findP1(e.pid)||{}).cond) })) })""")
        ok('1경기 완주(실경기 · ×4 배속) — 출장 야수 체력 감소', m1 and len(after1['bats']) >= 8, {'bats': [(b['name'], b['cut'], b['cond']) for b in after1['bats']]})

        # 가장 지친 주전 1명을 벤치로 내린다(다이아몬드 → 그 자리 → 벤치 선수)
        tired = sorted([x for x in after1['lineup'] if x['pid']], key=lambda x: x['cond'])[0]
        await tapv(page, '#hubTabs button[data-tab="locker"]', 500)
        await tapv(page, '[data-lsub="3"]', 400)
        await tapv(page, '[data-dia="%s"]' % tired['pos'], 500)
        swapped = await tapv(page, '#hubBody .dsRow', 600, nth=0)
        bench = await page.evaluate("""(pid) => { const p = findP1(pid); return p ? { name: p.name, cond: Math.round(p.cond), inL: CLUB.lineup.some(e => e.pid === pid) } : null; }""", tired['pid'])
        ok('지친 주전(%s · %s · 체력 %s)을 벤치로 내림' % (tired['name'], tired['pos'], tired['cond']),
           swapped and bench and not bench['inL'], bench)

        m2 = await play_match(page, limit=int(os.environ.get('MLIMIT2', '150')))
        after2 = await page.evaluate("""(pid) => { const p = findP1(pid); const c = CLUB.cond49 || {};
          return { name: p.name, cond: Math.round(p.cond), inL: CLUB.lineup.some(e => e.pid === pid),
            rested: (c.rested||[]).filter(x => x.pid === pid), bats: (c.bats||[]).filter(x => x.pid === pid) }; }""", tired['pid'])
        gain2 = (after2['rested'][0]['gain'] if after2 and after2['rested'] else 0)
        ok('2경기 벤치 → 그 선수 체력 +15 이상 회복(경기에는 나가지 않음)',
           m2 and after2 and gain2 >= 15 and not after2['bats'],
           {'name': after2['name'], 'before': tired['cond'], 'after': after2['cond'], 'gain': gain2, 'rested': after2['rested']})

        rest = await page.evaluate("""() => { const c = CLUB.cond49 || {}; const r = (c.rested||[]).map(x => x.gain); const b = (c.bats||[]).map(x => x.cut);
          return { restMin: Math.min.apply(null, r), restMax: Math.max.apply(null, r), cutMin: Math.min.apply(null, b), cutMax: Math.max.apply(null, b), restedN: r.length, batsN: b.length }; }""")
        ok('휴식 회복 폭 > 출장 소모 폭(로테이션 이득) · 연속 출장자는 가산',
           rest['restMin'] >= 15 and rest['restMin'] > rest['cutMax'], rest)
        stk = await page.evaluate("() => ({ bats: (CLUB.cond49.bats||[]).map(x => x.name + ':' + (x.streak|0)).slice(0,4), "
                                  "rested: (CLUB.cond49.rested||[]).map(x => x.name + ':' + ((findP1(x.pid)||{}).cStreak|0)).slice(0,4), "
                                  "from: COND49.streakFrom })")
        ok('연속 출장 카운터 — 2경기 연속 출장자는 2, 벤치로 빠진 선수는 0(피로 누적 초기화)',
           all(s.endswith(':2') for s in stk['bats']) and all(s.endswith(':0') for s in stk['rested']), stk)
        await shot(page, 'rotation')
        errs = [x for x in LOG if x['t'] in ('console', 'pageerror')]
        ok('콘솔 오류 0', len(errs) == 0, errs[:3])
        n = sum(1 for r in RES if r['ok'])
        print('=== %d/%d PASS (%s) ===' % (n, len(RES), TAG), flush=True)
        json.dump({'vw': W, 'vh': H, 'pass': n, 'total': len(RES), 'res': RES, 'log': LOG[-30:]},
                  open('%s/evidence/check_v83_rot_%s.json' % (ROOT, TAG), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        await br.close()


asyncio.run(main())
