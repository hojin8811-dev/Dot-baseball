# -*- coding: utf-8 -*-
"""v85 실클릭 검수 (B) — A에서 이어서: 교류전 → 진학 확정 → 새 시즌 1학년 합류
→ 시즌2 OB 프로 활약 소식 → 명예의전당 카드 1줄 · 학교 장기 과제 보드."""
import asyncio, json, os, time
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v85'
W = int(os.environ.get('VW', '390')); H = int(os.environ.get('VH', '844'))
URL = os.environ.get('URL') or 'http://127.0.0.1:8785/?v=85'
SHOTS = ROOT + '/shots'
STATE = ROOT + '/evidence/v85_state_%dx%d.json' % (W, H)
RES, ERR, BAD = [], [], []
_n = [0]
TAG = '%dx%d' % (W, H)


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name})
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


async def clear_wcut(page, budget=30):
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


async def end_wait(page, limit=200):
    t0 = time.time()
    while time.time() - t0 < limit:
        s = await page.evaluate("() => ({ over: !!st.over, paused: !!st.paused })")
        if s['over']:
            return True
        clicked = False
        try:
            if not await page.evaluate("() => document.getElementById('wcut').classList.contains('hidden')"):
                for sel in ('#wcOpts button', '#wcGo'):
                    if await page.locator(sel).count():
                        el = page.locator(sel).first
                        if await el.is_visible():
                            await el.click(timeout=1200); clicked = True; break
                if not clicked:
                    try:
                        await page.locator('#wcStage').click(timeout=1000, force=True); clicked = True
                    except Exception:
                        pass
                await page.wait_for_timeout(180)
                continue
        except Exception:
            pass
        for sel in ('#caPass', '#boothTap', '#skipBtn'):
            try:
                if await page.locator(sel).count() and await page.locator(sel).is_visible():
                    await page.locator(sel).first.click(timeout=1200); clicked = True; break
            except Exception:
                pass
        if s['paused']:
            try:
                await page.locator('#btnPause2').click(timeout=1200)
            except Exception:
                pass
        if not clicked and time.time() - t0 > 140:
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
      mjGenius: CLUB.mjGenius || null, stove: (() => { try { return stoveOpen(); } catch(e) { return 'err'; } })(),
      obn: CLUB.obn || null, q85: Object.keys((CLUB.q85 && CLUB.q85.done) || {}),
      hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth,
    })""")


async def skip_to(page, target, maxstep=90):
    for _ in range(maxstep):
        s = await st(page)
        if s['gp'] is None or s['gp'] >= target or s['phase'] == 'done':
            return s
        await clear_wcut(page, 8)
        got = False
        for sel in ('[data-act="szsim"]', '[data-act="adm1"]', '[data-act="admblk"]'):
            if await page.locator(sel).count():
                got = await tapv(page, sel, 550)
                if got:
                    break
        await clear_modal(page)
        if not got:
            await page.wait_for_timeout(300)
    return await st(page)


async def open_report(page):
    for _ in range(12):
        if await page.locator('.repBar').count():
            await tapv(page, '.repBar', 800)
        if await page.locator('[data-msact="report"]').count():
            await tapv(page, '[data-msact="report"]', 700)
        if await page.evaluate("() => document.getElementById('modal').classList.contains('show') && (document.getElementById('mTitle')||{}).textContent === '매니저 보고'"):
            return True
        await clear_modal(page)
        await page.wait_for_timeout(400)
    return False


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
        await page.wait_for_timeout(1500)

        # 이어하기(실클릭)
        cont = await page.evaluate("() => { const b = document.getElementById('tsContinue'); return b && !b.hidden ? b.innerText : null; }")
        await tap(page, '#tsContinue', 1400)
        await clear_modal(page)
        await clear_wcut(page, 10)
        s1 = await st(page)
        ok('⑦ 이어하기로 비시즌 복귀(실클릭) — 시즌1 종료 상태 유지', cont is not None and s1['phase'] == 'done' and s1['off'] is False, {'cont': cont, 'st': s1})

        gname = await page.evaluate("() => (CLUB.mjGenius||{}).name || ''")

        # 중학부 연계 → 교류전 → 진학 확정
        await tap(page, '#hubTabs button[data-tab="ops"]', 700)
        await clear_modal(page)
        await tapv(page, '[data-act="mjschool"]', 900)
        ev_btn = await page.evaluate("() => document.querySelectorAll('[data-mjev=\"1\"]').length")
        ok('⑦ 비시즌 중학부 연계에 교류전 초대 버튼(천재 유망주가 찾아옴)', ev_btn >= 1, {'btn': ev_btn})
        if ev_btn:
            await tapv(page, '[data-mjev="1"]', 800)
        await page.wait_for_timeout(500)
        # 컷 대사를 [다음]으로 넘겨 선택지가 나올 때까지 (실제 버튼)
        for _ in range(12):
            if await page.locator('#wcOpts button').count():
                break
            done = False
            for sel in ('#wcGo', '#wcStage'):
                try:
                    if await page.locator(sel).count() and await page.locator(sel).first.is_visible():
                        await page.locator(sel).first.click(timeout=1500)
                        done = True
                        break
                except Exception:
                    pass
            await page.wait_for_timeout(260)
        wc = await page.evaluate("""() => { const w = document.getElementById('wcut');
          return { open: w && !w.classList.contains('hidden'),
            txt: (w ? w.innerText : '').replace(/\\s+/g,' ').slice(0, 200),
            opts: [...document.querySelectorAll('#wcOpts button')].map(b => b.innerText.replace(/\\s+/g,' ').trim()) }; }""")
        ok('⑦ 중학부 교류전 웹툰 컷 + 선택지 2개(합동 연습 · 교류전)', wc['open'] and len(wc['opts']) >= 2, wc)
        await shot(page, '010-mj-exchange-cut')
        if await page.locator('#wcOpts button').count():
            await page.locator('#wcOpts button').nth(1).click(timeout=3000)   # 교류전(+30)
            await page.wait_for_timeout(900)
        await clear_wcut(page, 12)
        await clear_modal(page)
        mg = await page.evaluate("""() => { const mj = CLUB.mj; const p = (mj.pool||[]).filter(x => x && x.geniusMid)[0];
          return { offers: (mj.offers||[]).length, evs: (mj.evs||[]).length, it: p ? mjInterest(p, mj) : null,
            stage: p ? mjStageOf(p, mj) : null, fame: CLUB.fame }; }""")
        ok('⑦ 교류전으로 관심 50+ → 진학 확정(3단계)', mg['stage'] >= 3 and mg['it'] >= 50, mg)
        await shot(page, '011-mj-signed')
        await clear_modal(page)

        # 새 시즌 시작 → 1학년 합류
        await tap(page, '#hubTabs button[data-tab="season"]', 700)
        await clear_wcut(page, 10)
        for _ in range(6):
            if await page.locator('[data-act="szresult"]').count():
                await tapv(page, '[data-act="szresult"]', 900)
                break
            await page.wait_for_timeout(300)
        await clear_wcut(page, 12)
        ns = await tapv(page, '[data-act="newseason"]', 3200)
        await clear_wcut(page, 16)
        await clear_modal(page)
        s2 = await st(page)
        joined = await page.evaluate("""(nm) => { const all = CLUB.bat.concat(CLUB.pit);
          const p = all.filter(x => x.name === nm)[0];
          return p ? { name: p.name, grade: p.grade, ovr: p.ovr, mid: p.mid, midSig: p.midSig || 0, bonus: p.midBonus || 0 } : null; }""", gname)
        ok('⑧ 새 시즌 시작(실클릭) → 천재 중학생이 1학년으로 합류', ns and joined is not None and joined['grade'] == 1,
           {'name': gname, 'joined': joined, 'season': s2['season'], 'pros': s2['pros']})
        ok('⑧ 합류 선수에 중학부 출신 표식(중학교·보너스) 유지', bool(joined) and bool(joined.get('mid')) and joined.get('midSig') == 1, joined)
        ok('⑧ 시즌1 졸업생이 프로에 지명돼 명예의전당 OB가 생김(OB 소식 조건)', s2['pros'] >= 1, {'pros': s2['pros']})
        await shot(page, '012-new-season-home')

        # 시즌2 — 8경기 이후 실경기 → OB 프로 활약 소식
        await tap(page, '#hubTabs button[data-tab="season"]', 700)
        s3 = await skip_to(page, 9)
        ok('⑨ 시즌2 8경기+ 진행(OB 소식 첫 소식 조건)', s3['gp'] >= 9 and s3['phase'] != 'done', s3)
        await tap(page, '#hubTabs button[data-tab="dash"]', 600)
        await clear_modal(page); await clear_wcut(page, 8)
        await tapv(page, '[data-act="homeplay"]', 900)
        if await page.locator('[data-mgo]').count():
            await tapv(page, '[data-mgo]', 2200)
        await clear_wcut(page, 12)
        try:
            if await page.locator('[data-rate="4"]').count():
                await page.locator('[data-rate="4"]').first.click(timeout=2500)
        except Exception:
            pass
        ended = await end_wait(page)
        ok('⑨ 시즌2 실경기 완주(실클릭)', ended, await page.evaluate("() => ({ over: !!st.over, inn: st.inning })"))
        await page.wait_for_timeout(1000)
        await clear_wcut(page)
        for sel in ('#btnOvHome', '#btnTeams2', '#ovHome'):
            if await page.locator(sel).count():
                try:
                    await page.locator(sel).first.click(timeout=2500)
                    await page.wait_for_timeout(900)
                    break
                except Exception:
                    pass
        await clear_modal(page); await clear_wcut(page, 10)
        await page.wait_for_timeout(600)
        opened = await open_report(page)
        rep = await page.evaluate("""() => { const ev = document.querySelector('#mBody .repEv');
          const e = CLUB.rep && CLUB.rep.ev;
          return { open: document.getElementById('modal').classList.contains('show'),
            kind: e ? e.kind : null, et: ev ? (ev.querySelector('.et')||{}).innerText || '' : '',
            p: ev ? (ev.querySelector('p')||{}).innerText || '' : '',
            eff: ev ? (ev.querySelector('.ef')||{}).innerText || '' : '',
            ok: ev ? (ev.querySelector('[data-repev="ok"]')||{}).innerText || '' : '',
            ob: e && e.ob ? e.ob : null }; }""")
        ok('⑩ 매니저 보고 [OB 소식] — 프로 활약 뉴스 카드', opened and rep['kind'] in ('obnews', 'obret'), rep)
        await shot(page, '013-report-obnews', '#mBody .repEv')
        pre = await st(page)
        if await page.locator('[data-repev="ok"]').count():
            await tap(page, '[data-repev="ok"]', 900)
        rs = await page.evaluate("() => { const ev = document.querySelector('#mBody .repEv'); return ev ? (ev.querySelector('.rs')||{}).innerText || '' : ''; }")
        post = await st(page)
        ok('⑩ [모교 게시판에 크게 걸기] 실클릭 — 명성 +1 · 결과 줄', '명성' in rs and post['fame'] == pre['fame'] + 1, {'rs': rs, 'fame': [pre['fame'], post['fame']]})
        await shot(page, '014-report-obnews-done', '#mBody .repEv')
        await clear_modal(page)

        # 명예의전당 — OB 카드 최근 활약 1줄 + 학교 장기 과제 보드
        await tap(page, '#hubTabs button[data-tab="dash"]', 700)
        await clear_modal(page)
        hall = await tapv(page, '[data-act="hall"]', 1100)
        info = await page.evaluate("""() => {
          const body = document.getElementById('mBody');
          const board = document.getElementById('q85Board');
          const rows = board ? [...board.querySelectorAll('.q85Row')] : [];
          const pros = [...document.querySelectorAll('#mBody .proRow')];
          const pn = [...document.querySelectorAll('#mBody .proRow .pn')];
          return { open: document.getElementById('modal').classList.contains('show'),
            title: (document.getElementById('mTitle')||{}).textContent || '',
            board: !!board, rows: rows.length,
            head: board ? (board.querySelector('.q85H')||{}).innerText : '',
            rowTxt: rows.map(r => r.innerText.replace(/\\s+/g,' ').trim()),
            bars: [...document.querySelectorAll('#mBody .q85bar i')].map(i => i.style.width),
            pros: pros.length, pn: pn.map(x => x.innerText.trim()),
            hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth }; }""")
        ok('⑪ 명예의전당에 학교 장기 과제 보드(5분야 · 진행 바 · 달성 칩)', hall and info['board'] and info['rows'] == 5, {'head': info['head'], 'rows': info['rows'], 'n': info['rowTxt']})
        ok('⑪ 장기 과제 진행 바가 실제 누적값으로 채워짐(0%가 아닌 행 1개 이상)', any(v not in ('0%', '') for v in info['bars']), info['bars'])
        ok('⑪ 명예의전당 OB 카드에 최근 프로 활약 1줄', info['pros'] >= 1 and len(info['pn']) >= 1, {'pros': info['pros'], 'pn': info['pn']})
        ok('⑪ 명예의전당 모달 가로 넘침 0', info['hOver'] == 0, info['hOver'])
        await shot(page, '015-hall-quest-board')
        try:
            await page.locator('#q85Board').scroll_into_view_if_needed(timeout=5000)
            await page.wait_for_timeout(300)
            await shot(page, '016-quest-board-el', '#q85Board')
        except Exception:
            pass
        try:
            await page.locator('#mBody .proRow').first.scroll_into_view_if_needed(timeout=5000)
            await page.wait_for_timeout(300)
            await shot(page, '017-hall-ob-news-line', '#mBody .proRow')
        except Exception:
            pass
        await clear_modal(page)

        await ctx.storage_state(path=ROOT + '/evidence/v85_state_pro_%dx%d.json' % (W, H))
        print('CONSOLE_ERR', len(ERR), ERR[:4])
        print('HTTP_BAD', len(BAD), BAD[:4])
        passed = sum(1 for r in RES if r['ok'])
        print('RESULT %d/%d' % (passed, len(RES)))
        json.dump({'res': RES, 'err': ERR, 'bad': BAD}, open(ROOT + '/evidence/check_v85b_%s.json' % TAG, 'w'), ensure_ascii=False, indent=1)
        await br.close()

try:
    asyncio.run(main())
except Exception as e:
    print('TRACE', type(e).__name__, str(e)[:300])
    passed = sum(1 for r in RES if r['ok'])
    print('RESULT %d/%d' % (passed, len(RES)))
    print('CONSOLE_ERR', len(ERR), ERR[:4])
    print('HTTP_BAD', len(BAD), BAD[:4])
    json.dump({'res': RES, 'err': ERR, 'bad': BAD}, open(ROOT + '/evidence/check_v85b_%s.json' % TAG, 'w'), ensure_ascii=False, indent=1)
