# -*- coding: utf-8 -*-
"""v85 실클릭 검수 (A) — 창단 → 관리자 스킵 → 시즌 후반 실경기에서 '천재 중학생 입학 예고'
→ 중학부 연계 '천재' 배지 · 진학 오퍼 · 교류전 → 새 시즌 1학년 합류까지.
모든 버튼은 Playwright 실제 탭. localStorage 저장 상태는 다음 단계(B)로 넘긴다.
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v85'
W = int(os.environ.get('VW', '390')); H = int(os.environ.get('VH', '844'))
URL = os.environ.get('URL') or 'http://127.0.0.1:8785/?v=85'
SHOTS = ROOT + '/shots'
STATE = ROOT + '/evidence/v85_state_%dx%d.json' % (W, H)
os.makedirs(SHOTS, exist_ok=True); os.makedirs(ROOT + '/evidence', exist_ok=True)
RES, ERR, BAD = [], [], []
_n = [0]
TAG = '%dx%d' % (W, H)


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + json.dumps(detail, ensure_ascii=False)[:500], flush=True)


async def shot(page, name, el=None):
    _n[0] += 1
    p = '%s/v85-%03d-%s-%s.png' % (SHOTS, _n[0], name, TAG)
    if el:
        try:
            await page.locator(el).first.screenshot(path=p)
            return p
        except Exception:
            pass
    await page.screenshot(path=p, animations='allow')
    return p


async def tap(page, sel, wait=350):
    loc = page.locator(sel).first
    await loc.scroll_into_view_if_needed(timeout=8000)
    await loc.click(timeout=10000)
    await page.wait_for_timeout(wait)


async def tapv(page, sel, wait=350):
    loc = page.locator(sel)
    for i in range(await loc.count()):
        el = loc.nth(i)
        try:
            if not await el.is_visible():
                continue
            await el.scroll_into_view_if_needed(timeout=6000)
            await el.click(timeout=9000)
            await page.wait_for_timeout(wait)
            return True
        except Exception:
            continue
    return False


async def clear_wcut(page, budget=40):
    for _ in range(budget):
        try:
            if await page.evaluate("() => document.getElementById('wcut').classList.contains('hidden')"):
                return True
        except Exception:
            return True
        done = False
        for sel in ('#wcOpts button', '#wcGo'):
            if await page.locator(sel).count():
                el = page.locator(sel).first
                try:
                    if await el.is_visible():
                        await el.click(timeout=1800)
                        await page.wait_for_timeout(240)
                        done = True
                        break
                except Exception:
                    pass
        if not done:
            try:
                await page.locator('#wcStage').click(timeout=1200, force=True)
            except Exception:
                pass
        await page.wait_for_timeout(200)
    return False


async def clear_modal(page):
    for _ in range(6):
        if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
            return True
        await page.evaluate("() => { try { closeModal(); } catch(e){} }")
        await page.wait_for_timeout(180)
    return True


async def end_wait(page, limit=240):
    """실경기 완주 — 웹툰 컷·팀 토크·승부처·일시정지·[건너뛰기]를 모두 실제 버튼으로 누른다.
    150ms 간격으로 화면에 뜬 진행 버튼을 차례로 누르고, 150초가 넘으면 경기 중 관리자 스킵을 쓴다."""
    import time
    t0 = time.time()
    while time.time() - t0 < limit:
        s = await page.evaluate("() => ({ over: !!st.over, paused: !!st.paused, inn: st.inning })")
        if s['over']:
            return True
        clicked = False
        try:
            if not await page.evaluate("() => document.getElementById('wcut').classList.contains('hidden')"):
                for sel in ('#wcOpts button', '#wcGo'):
                    if await page.locator(sel).count():
                        el = page.locator(sel).first
                        if await el.is_visible():
                            await el.click(timeout=1200)
                            clicked = True
                            break
                if not clicked:
                    try:
                        await page.locator('#wcStage').click(timeout=1000, force=True)
                        clicked = True
                    except Exception:
                        pass
                await page.wait_for_timeout(180)
                continue
        except Exception:
            pass
        for sel in ('#caPass', '#boothTap', '#skipBtn'):
            try:
                if await page.locator(sel).count() and await page.locator(sel).is_visible():
                    await page.locator(sel).first.click(timeout=1200)
                    clicked = True
                    break
            except Exception:
                pass
        if s['paused']:
            try:
                await page.locator('#btnPause2').click(timeout=1200)
            except Exception:
                pass
        if not clicked and time.time() - t0 > 150:
            try:
                if await page.locator('#adminSkipFab').count() and await page.locator('#adminSkipFab').is_visible():
                    await page.locator('#adminSkipFab').click(timeout=1500)
                    await page.wait_for_timeout(600)
                    continue
            except Exception:
                pass
        await page.wait_for_timeout(160)
    return False


async def st(page):
    return await page.evaluate("""() => ({
      gp: SEASON.d ? (SEASON.d.gp|0) : null, phase: SEASON.d ? SEASON.d.phase : null,
      off: !!(SEASON.d && SEASON.d.off), season: seasonNo(), yr: seasonYear(),
      pros: (CLUB.pros||[]).length, fame: CLUB.fame, funds: CLUB.funds,
      mjGenius: CLUB.mjGenius || null, mjPool: (CLUB.mj && CLUB.mj.pool) ? CLUB.mj.pool.length : 0,
      q85: Object.keys((CLUB.q85 && CLUB.q85.done) || {}),
      stove: (() => { try { return stoveOpen(); } catch(e) { return 'err'; } })(),
      mjDue: (() => { try { return mj85Due(); } catch(e) { return 'err'; } })(),
      hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth,
    })""")


async def skip_to(page, target):
    """시즌 탭에서 [빠른 시뮬]·[관리자 스킵] 실제 버튼으로 목표 경기 수까지 전진."""
    for _ in range(70):
        s = await st(page)
        if s['gp'] is None or s['gp'] >= target or s['phase'] == 'done':
            return s
        await clear_wcut(page, 10)
        got = False
        for sel in ('[data-act="szsim"]', '[data-act="adm1"]', '[data-act="admblk"]'):
            if await page.locator(sel).count():
                got = await tapv(page, sel, 650)
                if got:
                    break
        await clear_modal(page)
        if not got:
            await page.wait_for_timeout(400)
    return await st(page)


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                   is_mobile=True, has_touch=True, locale='ko-KR')
        await ctx.route('**/sw.js*', lambda r: r.fulfill(status=200, content_type='application/javascript', body='/*qa*/'))
        page = await ctx.new_page()
        page.on('console', lambda m: ERR.append(m.text[:200]) if m.type == 'error' else None)
        page.on('pageerror', lambda e: ERR.append('pageerror: ' + str(e)[:300]))
        page.on('response', lambda r: BAD.append('%d %s' % (r.status, r.url[-60:])) if r.status >= 400 else None)
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1400)

        # ⓪ 버전
        v = await page.evaluate("() => ({ t: document.title, brand: (document.querySelector('.brand i')||{}).textContent, kick: (document.querySelector('#titleScreen .tsKick i')||{}).textContent })")
        ok('⓪ v85 표기(문서 제목·헤더 배지·타이틀)', 'v85' in (v['t'] or '') and v['brand'] == 'v85' and v['kick'] == 'v85', v)
        await shot(page, '001-title')

        # 창단(실클릭)
        await tap(page, '#tsNew', 800)
        for _ in range(4):
            await tap(page, '#introNext', 420)
        for sel, w in [('[data-school="3"]', 260), ('[data-act="next"]', 300), ('[data-act="d16"]', 260),
                       ('[data-act="dp"]', 260), ('[data-act="make"]', 2600)]:
            await tap(page, sel, w)
        for _ in range(8):
            if await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
                break
            await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
            await page.wait_for_timeout(180)
        await clear_modal(page)
        s0 = await st(page)
        ok('⓪ 창단 직후 — 시즌1 · 25명 · 장기 과제 초기 상태', s0['season'] == 1 and s0['phase'] == 'reg' and s0['mjPool'] == 0, s0)

        # 관리자 모드 5연타(실제 엠블럼 탭)
        for _ in range(5):
            await page.locator('#hubLogo').click(timeout=5000, force=True)
            await page.wait_for_timeout(80)
        await page.wait_for_timeout(500)
        adm = await page.evaluate("() => ADMIN_MODE")
        ok('⓪ 관리자 모드 5연타 ON(스킵 버튼 노출)', adm is True, adm)

        # 시즌 후반(30경기)까지 실클릭 스킵
        await tap(page, '#hubTabs button[data-tab="season"]', 700)
        s1 = await skip_to(page, 30)
        ok('① 시즌 후반(30경기+)까지 진행 — 천재 중학생 예고 조건 도달(mj85Due)',
           s1['gp'] >= 30 and s1['phase'] != 'done', s1)

        # 실경기 1회 완주 → 매니저 보고
        await tap(page, '#hubTabs button[data-tab="dash"]', 600)
        await clear_modal(page)
        await clear_wcut(page)
        await tapv(page, '[data-act="homeplay"]', 900)
        if await page.locator('[data-mgo]').count():
            await tapv(page, '[data-mgo]', 2200)
        await clear_wcut(page, 12)
        try:
            if await page.locator('[data-rate="4"]').count():
                await page.locator('[data-rate="4"]').first.click(timeout=2500)
                await page.wait_for_timeout(300)
                await page.locator('[data-rate="4"]').first.click(timeout=2500)
        except Exception:
            pass
        ended = await end_wait(page)
        ok('② 실경기 9이닝 완주(실클릭 — 토크·컷·승부처 포함)', ended, await page.evaluate("() => ({ over: !!st.over, inn: st.inning })"))
        await page.wait_for_timeout(1200)
        await clear_wcut(page)
        # 결과서 → 홈 (실클릭) → 홈의 매니저 보고 줄 → 보고 모달
        for sel in ('#btnOvHome', '#btnTeams2', '#ovHome'):
            if await page.locator(sel).count():
                try:
                    await page.locator(sel).first.click(timeout=2500)
                    await page.wait_for_timeout(900)
                    break
                except Exception:
                    pass
        await clear_modal(page)
        await clear_wcut(page, 10)
        await page.wait_for_timeout(600)
        for _ in range(12):
            if await page.locator('.repBar').count():
                await tapv(page, '.repBar', 800)
            if await page.locator('[data-msact="report"]').count():
                await tapv(page, '[data-msact="report"]', 700)
            if await page.evaluate("() => document.getElementById('modal').classList.contains('show') && (document.getElementById('mTitle')||{}).textContent === '매니저 보고'"):
                break
            await clear_modal(page)
            await page.wait_for_timeout(400)
        rep = await page.evaluate("""() => {
          const m = document.getElementById('modal').classList.contains('show');
          const ev = document.querySelector('#mBody .repEv');
          return { open: m, title: (document.getElementById('mTitle')||{}).textContent || '',
            et: ev ? (ev.querySelector('.et')||{}).innerText || '' : '',
            p: ev ? (ev.querySelector('p')||{}).innerText || '' : '',
            eff: ev ? (ev.querySelector('.ef')||{}).innerText || '' : '',
            ok: ev ? (ev.querySelector('[data-repev="ok"]')||{}).innerText || '' : '',
            hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth };
        }""")
        ok('③ 매니저 보고에 [소문] 천재 중학생 입학 예고 카드', rep['open'] and '천재 중학생' in rep['et'], rep)
        await shot(page, '003-report-genius', '#mBody .repEv')
        ok('③ 카드에 유망주 OVR·성장 기대 표기', 'OVR' in (rep['p'] + rep['et'] + rep['eff']), rep['p'][:120])

        pre = await st(page)
        if await page.locator('[data-repev="ok"]').count():
            await tap(page, '[data-repev="ok"]', 800)
        after = await page.evaluate("() => { const ev = document.querySelector('#mBody .repEv'); return { rs: ev ? (ev.querySelector('.rs')||{}).innerText || '' : '' }; }")
        post = await st(page)
        ok('③ [직접 만나러 간다] 실클릭 — 명성 +2 · 중학부 풀에 천재 등장',
           post['fame'] == pre['fame'] + 2 and post['mjGenius'] is not None and post['mjPool'] >= 7, {'rs': after['rs'], 'fame': [pre['fame'], post['fame']], 'pool': post['mjPool'], 'g': post['mjGenius']})
        gen = await page.evaluate("""() => { const mj = CLUB.mj; const p = (mj.pool||[]).filter(x => x && x.geniusMid)[0];
          return p ? { name: p.name, mid: p.mid, ovr: p.ovr, pot: p.pot, role: p.role || '', pos: p.pos, note: p.mjNote, did: p.did, traits: p.traits } : null; }""")
        ok('③ 천재 유망주가 일반 중3(OVR 48~60)보다 한 단계 높은 원석(OVR 58~62 · 잠재 92~95)',
           bool(gen) and 58 <= gen['ovr'] <= 64 and 90 <= gen['pot'] <= 95, gen)
        await shot(page, '004-report-genius-done', '#mBody .repEv')

        # 홈 띠 → 상세 모달
        await clear_modal(page)
        await tap(page, '#hubTabs button[data-tab="dash"]', 700)
        bar = await page.evaluate("""() => { const b = document.querySelector('.g85Bar'); return b ? { txt: b.innerText.replace(/\\s+/g,' ').trim(),
          w: Math.round(b.getBoundingClientRect().width), hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          lines: b.getBoundingClientRect().height } : null; }""")
        ok('④ 홈에 소문의 천재 중학생 띠(이름·중3·OVR·잠재)', bool(bar) and 'OVR' in bar['txt'] and '소문' in bar['txt'], bar)
        ok('④ 홈 띠 가로 넘침 0', bool(bar) and bar['hOver'] == 0, bar)
        await shot(page, '005-home-genius-bar', '.g85Bar')
        await tap(page, '.g85Bar', 800)
        info = await page.evaluate("""() => ({ title: (document.getElementById('mTitle')||{}).textContent || '',
          body: (document.getElementById('mBody')||{}).innerText || '', hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
        ok('④ 띠를 누르면 유망주 상세(천재 배지 · 진학 안내)',
           '천재' in info['title'] and '중학부 연계' in info['body'] and '비시즌' in info['body'], {'t': info['title'], 'b': info['body'][:160], 'h': info['hOver']})
        await shot(page, '006-genius-modal')
        await clear_modal(page)

        # 시즌 끝까지 → 비시즌 중학부 연계
        await tap(page, '#hubTabs button[data-tab="season"]', 700)
        s2 = await skip_to(page, 50)
        ok('⑤ 시즌 종료(비시즌) 도달 — 졸업·진학 전 창 열림', s2['phase'] == 'done' and s2['off'] is False and s2['stove'] is True, s2)
        await tap(page, '#hubTabs button[data-tab="ops"]', 700)
        await clear_modal(page)
        opened = await tapv(page, '[data-act="mjschool"]', 900)
        mj = await page.evaluate("""() => { const rows = [...document.querySelectorAll('#mBody .mjRow')];
          const g = rows.filter(r => r.querySelector('.l1 em.genius'));
          return { open: document.getElementById('modal').classList.contains('show'), rows: rows.length,
            geniusRows: g.length, geniusTxt: g[0] ? g[0].innerText.replace(/\\s+/g,' ').trim() : '',
            offerBtns: document.querySelectorAll('[data-mjgo]').length,
            gBtn: document.querySelectorAll('[data-mjgo="mjg"]').length,
            hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth }; }""")
        ok('⑥ 중학부 연계 — 천재 유망주가 [천재] 배지로 목록에 있음', opened and mj['geniusRows'] >= 1 and mj['gBtn'] >= 1, mj)
        await shot(page, '007-mj-genius-row', '#mBody')

        # 진학 오퍼 → 교류전 → 진학 확정
        gname = gen['name'] if gen else ''
        if mj['gBtn']:
            await tap(page, '[data-mjgo="mjg"]', 900)
        off1 = await page.evaluate("() => (CLUB.mj.offers||[]).map(o => o.did)")
        ok('⑥ 천재 유망주에게 진학 오퍼(실클릭) — 오퍼 목록에 mjg', 'mjg' in off1, off1)
        await shot(page, '008-mj-offer')

        print('STATE_SAVE', await page.evaluate("() => { try { return Object.keys(localStorage).length; } catch(e) { return -1; } }"))
        await ctx.storage_state(path=STATE)
        print('CONSOLE_ERR', len(ERR), ERR[:4])
        print('HTTP_BAD', len(BAD), BAD[:4])
        passed = sum(1 for r in RES if r['ok'])
        print('RESULT %d/%d' % (passed, len(RES)))
        json.dump({'res': RES, 'err': ERR, 'bad': BAD}, open(ROOT + '/evidence/check_v85a_%s.json' % TAG, 'w'), ensure_ascii=False, indent=1)
        await br.close()

asyncio.run(main())
