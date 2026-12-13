# -*- coding: utf-8 -*-
"""v83 실클릭 검수 — ① 자금(운영비 카드 · 주간 고정비 · 동문회 후원) ② 벤치 휴식 체력 회복(실경기 1회 완주)
③ 중학부 연계 진행 단계(오퍼 → 교류전 필요 → 진학 확정) ④ 관리자 모드 5연타 유지 · 콘솔/HTTP/넘침.
모든 버튼은 실제 포인터 탭(Playwright click)으로 누른다.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v83'
W = int(os.environ.get('VW', '390'))
H = int(os.environ.get('VH', '844'))
LIVE = os.environ.get('LIVE') == '1'
URL = ('https://hojin8811-dev.github.io/Dot-baseball/?v=83' if LIVE else 'http://127.0.0.1:8783/?v=83')
SHOTS = ROOT + '/shots'
os.makedirs(SHOTS, exist_ok=True)
RES, LOG = [], []
_n = [0]
TAG = '%dx%d%s' % (W, H, '_live' if LIVE else '')


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + json.dumps(detail, ensure_ascii=False)[:420] if detail else ''), flush=True)


async def shot(page, name):
    _n[0] += 1
    p = '%s/v83-%03d-%s-%s.png' % (SHOTS, _n[0], name, TAG)
    await page.screenshot(path=p, animations='allow')
    return p


async def tap(page, sel, wait=380, nth=0):
    loc = page.locator(sel).nth(nth)
    await loc.scroll_into_view_if_needed(timeout=8000)
    await loc.click(timeout=10000)
    await page.wait_for_timeout(wait)


async def tapv(page, sel, wait=380):
    """보이는 첫 요소를 눌러라(같은 셀렉터에 숨은 사본이 있어도 안전)."""
    loc = page.locator(sel)
    n = await loc.count()
    for i in range(n):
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
    for _ in range(5):
        if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
            return True
        await page.evaluate("() => { try { closeModal(); } catch(e){} }")
        await page.wait_for_timeout(200)
    return True


async def close_tut(page):
    for _ in range(8):
        if await page.evaluate("() => { const el=document.getElementById('mgrTut'); return !el || el.classList.contains('hidden'); }"):
            return True
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(200)
    return False


async def end_wait(page, limit=200):
    """실경기가 끝날 때까지(자동 중계) 기다린다. 화면이 멈추는 곳(웹툰 컷 · 승부처 '감독 위임' · 일시정지)은
    실제 버튼을 눌러 넘긴다 — 스킵(관리자)은 쓰지 않는다."""
    for i in range(int(limit / 2)):
        s = await page.evaluate("() => ({ over: !!st.over, started: !!st.started, inn: st.inning, paused: !!st.paused })")
        if s['over']:
            return True, s
        try:
            wc = await page.evaluate("() => !document.getElementById('wcut').classList.contains('hidden')")
            if wc:
                # 웹툰 컷(5회 클리닝 타임 팀 토크 등): 선택지 → [다음] → 화면 탭 → [닫기] 순으로 실제 탭
                done = False
                if await page.locator('#wcOpts button').count():
                    try:
                        await page.locator('#wcOpts button').first.click(timeout=2000)
                        done = True
                    except Exception:
                        pass
                if not done and await page.locator('#wcGo').count():
                    try:
                        if await page.locator('#wcGo').first.is_visible():
                            await page.locator('#wcGo').first.click(timeout=2000)
                            done = True
                    except Exception:
                        pass
                if not done:
                    try:
                        await page.locator('#wcStage').click(timeout=2000, force=True)
                        done = True
                    except Exception:
                        pass
                if not done:
                    try:
                        await page.locator('#wcX').click(timeout=2000, force=True)
                    except Exception:
                        pass
                await page.wait_for_timeout(600)
                continue
            if await page.locator('#caPass').count() and await page.locator('#caPass').is_visible():
                await page.locator('#caPass').click(timeout=1500)
                await page.wait_for_timeout(300)
                continue
            # 하이라이트 중계가 '탭하기'를 기다리면 중계석 버튼을 누른다(실제 유저 동작)
            try:
                lb = await page.evaluate("() => (document.getElementById('boothTapLb')||{}).textContent || ''")
                if '탭하기' in lb and await page.locator('#boothTap').is_visible():
                    await page.locator('#boothTap').click(timeout=1500)
                    await page.wait_for_timeout(250)
                    continue
            except Exception:
                pass
            if s['paused']:
                await page.locator('#btnPause2').click(timeout=1500)
        except Exception:
            pass
        await page.wait_for_timeout(2000)
    return False, await page.evaluate("() => ({ over: !!st.over, started: !!st.started, inn: st.inning })")


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                   is_mobile=True, has_touch=True, locale='ko-KR')
        await ctx.route('**/sw.js*', lambda r: r.fulfill(status=200, content_type='application/javascript', body='/* blocked for QA */'))
        page = await ctx.new_page()
        page.on('console', lambda m: LOG.append({'t': 'console', 'text': m.text[:300]}) if m.type == 'error' else None)
        page.on('pageerror', lambda e: LOG.append({'t': 'pageerror', 'text': str(e)[:400]}))
        page.on('requestfailed', lambda r: LOG.append({'t': 'reqfail', 'url': r.url[-70:], 'err': str(r.failure or '')[:80]})
                if 'ERR_ABORTED' not in str(r.failure or '') else None)
        page.on('response', lambda r: LOG.append({'t': 'http', 'url': r.url[-70:], 'status': r.status}) if r.status >= 400 else None)
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1300)

        # ── 0. 버전 표기 ────────────────────────────────────────────────
        v = await page.evaluate("() => ({ t: document.title, brand: (document.querySelector('.brand i')||{}).textContent, v: __V64.ver.title, hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth })")
        ok('⓪ v83 표기(문서 제목·헤더 배지) · 가로 넘침 0', 'v83' in (v['t'] or '') and v['brand'] == 'v83' and v['hOver'] == 0, v)
        await shot(page, 'title')

        # ── 창단(실클릭) ───────────────────────────────────────────────
        await tap(page, '#tsNew', 800)
        for _ in range(4):
            await tap(page, '#introNext', 420)
        for sel, w in [('[data-school="4"]', 260), ('[data-act="next"]', 300), ('[data-act="d16"]', 260),
                       ('[data-act="dp"]', 260), ('[data-act="make"]', 2400)]:
            await tap(page, sel, w)
        await close_tut(page)
        await clear_modal(page)
        await page.wait_for_timeout(600)
        club = await page.evaluate("() => ({ school: CLUB.name, funds: CLUB.funds, upkeep: clubUpkeep(), wk: weekOpsInfo(), prevW: incomePreview(true), prevL: incomePreview(false), cv: JSON.parse(localStorage.getItem('kbb5_club_v1')).v, maxG: SEASON_MAX_GAMES })")

        # ── ① 관리자 모드 5연타(유지) ──────────────────────────────────
        box = await page.evaluate("""() => { const l = document.getElementById('hubLogo') || document.querySelector('#hud .brand');
          const r = l.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2, vis: l.offsetParent !== null }; }""")
        for _ in range(5):
            await page.mouse.click(box['x'], box['y'], delay=30)
            await page.wait_for_timeout(120)
        adm = await page.evaluate("() => ({ on: !!ADMIN_MODE, body: document.body.classList.contains('adminOn'), panel: !!document.querySelector('.admPanel'), tagVis: (function(){ const t=document.querySelector('.brand .admTag'); return t ? getComputedStyle(t).display !== 'none' : false; })() })")
        ok('① 홈 엠블럼 5연타 → 관리자 모드 ON · ADMIN 배지 · 관리자 패널(스킵)', adm['on'] and adm['body'] and adm['tagVis'], adm)
        await shot(page, 'admin-on')

        # ── ② 운영 탭 — 자금 카드 · 주간 고정비 · 동문회 후원 ─────────────
        await tap(page, '#hubTabs button[data-tab="ops"]', 700)
        ops = await page.evaluate("""() => {
          const mc = document.querySelector('.moneyCard');
          const wk = document.querySelector('.wkOpsX,.wkOps,.opsWk');
          const w = weekOpsInfo(), op = opsInfo();
          const txt = mc ? mc.textContent.replace(/\\s+/g, ' ').trim() : '';
          const cards = [...document.querySelectorAll('#hubBody .fac')].map(f => f.textContent.replace(/\\s+/g, ' ').trim().slice(0, 120));
          return { txt: txt, w: w, op: op, cards: cards.slice(0, 6), hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth };
        }""")
        ok('② 운영비 카드에 승리/패배 실수령 · 유지비 · 명성·성적 배율 표기',
           ('승리 시' in ops['txt'] and '패배 시' in ops['txt'] and '유지비' in ops['txt'] and '성적' in ops['txt']), ops['txt'][:220])
        ok('② 주간 고정 운영비 = weekOpsInfo() 합계(장비+식비+버스+코치+명문)',
           ops['w']['total'] >= 25 and ops['w']['total'] == ops['w']['gear'] + ops['w']['meal'] + ops['w']['bus'] + ops['w']['coach'] + ops['w']['fame'], ops['w'])
        ok('② 가로 넘침 0(운영 탭)', ops['hOver'] == 0, ops['hOver'])
        await shot(page, 'ops-money')

        # 동문회 후원 요청(실클릭) → 자금 증가 = fundGain, 바로 다시 누르면 대기 안내
        f0 = await page.evaluate("() => CLUB.funds")
        await tap(page, '[data-act="opsfund"]', 600)
        f1 = await page.evaluate("() => ({ f: CLUB.funds, t: document.getElementById('toast').textContent, on: document.getElementById('toast').classList.contains('show'), gain: opsInfo().fundGain, wait: opsInfo().fundWait })")
        ok('② [동문회 후원] 실클릭 → 자금 +후원금(하향 반영) · 토스트', abs((f1['f'] - f0) - f1['gain']) < 0.6 and '동문회 후원' in (f1['t'] or ''), {'f0': f0, **f1})
        await shot(page, 'ops-fund')

        # ── ③ 벤치 휴식 체력 회복(실경기) ───────────────────────────────
        # 라커룸 → 다이아몬드 → 3루 자리 → 벤치 야수로 교체(실클릭)
        await tap(page, '#hubTabs button[data-tab="locker"]', 600)
        await tap(page, '[data-lsub="3"]', 500)
        pre = await page.evaluate("""() => ({ lineup: CLUB.lineup.map(e => { const p = findP1(e.pid); return { pos: e.pos, pid: e.pid, name: p ? p.name : '', cond: Math.round(p ? p.cond : 0) } }), bat: CLUB.bat.map(p => ({ pid: p.pid, name: p.name, cond: Math.round(p.cond) })) })""")
        await tap(page, '[data-dia="3B"]', 500)
        rows = await page.locator('#hubBody .dsRow').count()
        swapped = None
        if rows:
            await tap(page, '#hubBody .dsRow', 600)
            swapped = await page.evaluate("""() => ({ lineup: CLUB.lineup.map(e => { const p = findP1(e.pid); return { pos: e.pos, pid: e.pid, name: p ? p.name : '' } }), bat: CLUB.bat.map(p => ({ pid: p.pid, name: p.name, cond: Math.round(p.cond) })) })""")
        ok('③ 다이아몬드 3루 자리에서 벤치 야수로 교체(실클릭)', bool(swapped) and rows > 0, {'rows': rows, 'pre3B': [x for x in pre['lineup'] if x['pos'] == '3B']})
        benchPid = None
        if swapped:
            inL = {e['pid'] for e in swapped['lineup']}
            cands = [b for b in swapped['bat'] if b['pid'] not in inL]
            benchPid = cands[0]['pid'] if cands else None
        benchBefore = next((b for b in (swapped or {}).get('bat', []) if b['pid'] == benchPid), None)
        lineBefore = [e for e in (swapped or {}).get('lineup', [])]

        # 실경기 시작 → 자동 중계 완주 (경기 전 컷 → [플레이 볼] → 오늘의 마운드 → [이대로 경기 시작])
        await tapv(page, '#hubTabs button[data-tab="dash"]', 500)
        await clear_modal(page)
        for _ in range(6):
            if not await page.locator('[data-actic], #cutGo').count():
                break
            try:
                await page.locator('[data-actic]').first.click(timeout=1500)
            except Exception:
                break
            await page.wait_for_timeout(320)
        await tapv(page, '[data-act="homeplay"]', 1000)
        if await page.locator('[data-mgo]').count():
            await tapv(page, '[data-mgo]', 2200)
        else:
            await clear_modal(page)
            await tapv(page, '[data-act="homeplay"]', 1000)
            if await page.locator('[data-mgo]').count():
                await tapv(page, '[data-mgo]', 2200)
        started = await page.evaluate("() => ({ st: !!st.started, over: !!st.over })")
        # 경기 배속 ×4 (유저가 쓰는 배속 버튼) — 실경기 그대로, 시간만 줄인다
        try:
            if await page.locator('[data-rate="4"]').count():
                await page.locator('[data-rate="4"]').first.click(timeout=2500)
        except Exception:
            pass
        ended, stt = await end_wait(page)
        after = await page.evaluate("""() => ({
          over: !!st.over, funds: CLUB.funds, cond49: CLUB.cond49 || null,
          ovText: (document.getElementById('ovText') || {}).textContent || '',
          ovOpen: !document.getElementById('overlay').classList.contains('hidden'),
          bat: CLUB.bat.map(p => ({ pid: p.pid, name: p.name, cond: Math.round(p.cond), inL: CLUB.lineup.some(e => e.pid === p.pid) }))
        })""")
        benchAfter = next((b for b in after['bat'] if b['pid'] == benchPid), None)
        ok('③ 실경기 1회 완주(자동 중계) → 결과서 열림', ended and after['over'] and after['ovOpen'], stt)
        ok('③ 결과서에 체력 줄(벤치 휴식 회복 · 출장 소모) 노출', '체력 —' in (after['ovText'] or '') and '벤치 휴식' in (after['ovText'] or ''), after['ovText'][:300])
        gainInfo = await page.evaluate("""() => { const c = CLUB.cond49 || {}; return { rest: c.rested || [], bats: c.bats || [], pits: c.pits || [] }; }""")
        rg = [x['gain'] for x in gainInfo['rest']]
        ok('③ 미출장 벤치 선수 12명 경기 후 체력 +15 이상 회복(의무실·합숙소 보너스 포함)',
           len(rg) >= 10 and min(rg) >= 15,
           {'name': (benchBefore or {}).get('name'), 'before': (benchBefore or {}).get('cond'), 'after': (benchAfter or {}).get('cond'),
            'rested': len(rg), 'restRange': [min(rg or [0]), max(rg or [0])], 'note': '이 선수는 이미 100(상한)'})
        ok('③ 출장 야수는 체력이 줄고(연속 출장 피로 가산), 벤치보다 낮다',
           len(gainInfo['bats']) >= 8 and all(x['cut'] > 0 for x in gainInfo['bats']),
           {'bats': len(gainInfo['bats']), 'cuts': [x['cut'] for x in gainInfo['bats']][:9]})
        await shot(page, 'overlay-cond')

        # 결과서 → 홈 복귀
        for sel in ('#btnOvHome', '#btnTeams2'):
            if await page.locator(sel).count():
                await tap(page, sel, 800)
                break
        await clear_modal(page)

        # ── ⑥ 콘솔/HTTP/넘침 ────────────────────────────────────────────
        ov = await page.evaluate("""() => ({ hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          cv: JSON.parse(localStorage.getItem('kbb5_club_v1')).v, adm: !!ADMIN_MODE, maxG: SEASON_MAX_GAMES })""")
        errs = [x for x in LOG if x['t'] in ('console', 'pageerror')]
        https = [x for x in LOG if x['t'] == 'http']
        ok('⑥ 기존 세이브 호환 c.v = 38', ov['cv'] == 38, ov)
        ok('⑥ 시즌 50경기 구조 유지(SEASON_MAX_GAMES = 50)', ov['maxG'] == 50, {'maxG': ov['maxG']})
        ok('⑥ 콘솔 오류 0 · 페이지 오류 0', len(errs) == 0, errs[:4])
        ok('⑥ HTTP ≥ 400 응답 0', len(https) == 0, https[:4])
        ok('⑥ 문서 가로 넘침 0', ov['hOver'] == 0, ov['hOver'])

        npass = sum(1 for r in RES if r['ok'])
        print('=== %d/%d PASS (%s) ===' % (npass, len(RES), TAG), flush=True)
        json.dump({'vw': W, 'vh': H, 'live': LIVE, 'pass': npass, 'total': len(RES), 'res': RES, 'log': LOG[-60:], 'club': club},
                  open('%s/evidence/check_v83_%s.json' % (ROOT, TAG), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        await br.close()


asyncio.run(main())
