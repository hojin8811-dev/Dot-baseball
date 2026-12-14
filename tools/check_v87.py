# -*- coding: utf-8 -*-
"""v87 출시 전 패치 실클릭 검수 — 코치 계약 · 경제 가드레일 · 수치 정합 · 경기 템포/피로/연출.

PART=a  코치 계약(고액 확인창·중복 재계약 0·시즌 만료 표시·등급) + 경제(명성 1,200 승리 흑자·긴급 운영비·의무 케어 가드)
PART=b  실경기 박스스코어/이닝/매니저 보고 정합 + 하이라이트 공격·수비 진입 + 스킵 자동 로테이션
PART=c  직접타격 스윙 마커 고정 + 졸업식 진로 한 줄 + 입학 예정 표기 일치

거래·조작은 전부 Playwright 실제 탭. 세이브 상태 준비(자금·시설·체력·이닝)만 JS로 만든다.
"""
import asyncio, json, os, sys, time
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v87'
W = int(os.environ.get('VW', '390')); H = int(os.environ.get('VH', '844'))
TAG = '%dx%d' % (W, H)
PART = (os.environ.get('PART') or 'a').lower()
LIVE = os.environ.get('LIVE') == '1'
URL = os.environ.get('URL') or ('https://hojin8811-dev.github.io/Dot-baseball/?v=87' if LIVE else 'http://127.0.0.1:8787/?v=87')
SHOTS = ROOT + '/shots'
EVI = ROOT + '/evidence'
P = 'v87live' if LIVE else 'v87'
STATE_A = EVI + '/%s_stateA_%s.json' % (P, TAG)

os.makedirs(SHOTS, exist_ok=True); os.makedirs(EVI, exist_ok=True)
RES, ERR, BAD = [], [], []
_n = [0]


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + json.dumps(detail, ensure_ascii=False)[:700], flush=True)


async def shot(page, name, el=None):
    _n[0] += 1
    p = '%s/v87-%03d-%s-%s.png' % (SHOTS, _n[0], name, TAG)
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
    try:
        await loc.click(timeout=6000)
    except Exception:
        # 웹툰 컷/토스트가 포인터를 가로채면 컷을 먼저 닫고 다시 누른다(실사용자도 같은 순서)
        await clear_wcut(page, 8)
        await loc.scroll_into_view_if_needed(timeout=5000)
        await loc.click(timeout=10000)
    await page.wait_for_timeout(wait)


async def tap_clear(page, sel, wait=350):
    await clear_wcut(page, 6)
    return await tap(page, sel, wait)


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


async def clear_modal(page):
    for _ in range(6):
        if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
            return True
        await page.evaluate("() => { try { closeModal(); } catch(e){} }")
        await page.wait_for_timeout(150)
    return True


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
                        await el.click(timeout=1600)
                        await page.wait_for_timeout(220)
                        done = True
                        break
                except Exception:
                    pass
        if not done:
            try:
                await page.locator('#wcStage').click(timeout=1000, force=True)
            except Exception:
                pass
        await page.wait_for_timeout(160)
    return False


async def end_wait(page, limit=260):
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
                await page.wait_for_timeout(150)
                continue
        except Exception:
            pass
        for sel in ('#caPass', '#boothTap', '#skipBtn', '#cuSwing'):
            try:
                if await page.locator(sel).count() and await page.locator(sel).is_visible():
                    await page.locator(sel).first.click(timeout=900)
                    clicked = True
                    break
            except Exception:
                pass
        if s['paused']:
            try:
                await page.locator('#btnPause2').click(timeout=1000)
            except Exception:
                pass
        if not clicked and time.time() - t0 > 170:
            try:
                if await page.locator('#adminSkipFab').count() and await page.locator('#adminSkipFab').is_visible():
                    await page.locator('#adminSkipFab').click(timeout=1200)
                    await page.wait_for_timeout(500)
                    continue
            except Exception:
                pass
        await page.wait_for_timeout(140)
    return False


async def boot(page, clear=True):
    await page.goto(URL, wait_until='load', timeout=60000)
    if clear:
        await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await page.reload(wait_until='load')
    await page.wait_for_timeout(1200)


async def create_club(page):
    await tap(page, '#tsNew', 700)
    for _ in range(4):
        await tap(page, '#introNext', 380)
    for sel, w in [('[data-school="3"]', 240), ('[data-act="next"]', 280), ('[data-act="d16"]', 240),
                   ('[data-act="dp"]', 240), ('[data-act="make"]', 2600)]:
        await tap(page, sel, w)
    for _ in range(8):
        if await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
            break
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(150)
    await clear_modal(page)


async def admin_on(page):
    for _ in range(5):
        await page.locator('#hubLogo').click(timeout=5000, force=True)
        await page.wait_for_timeout(70)
    await page.wait_for_timeout(350)
    return await page.evaluate("() => ADMIN_MODE")


async def page_state(page):
    return await page.evaluate("""() => ({
      season: seasonNo(), funds: CLUB.funds, fame: CLUB.fame, total: clubTotal(),
      phase: SEASON.d ? SEASON.d.phase : null, gp: SEASON.d ? (SEASON.d.gp | 0) : null,
      hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")


# ═══════════════════════ PART A ═══════════════════════
async def part_a(page):
    await boot(page)
    await create_club(page)
    ok('⓪ v87 표기', 'v87' in (await page.title()), await page.title())
    ok('⓪ 관리자 모드(5연타)', await admin_on(page) is True)
    await shot(page, 'a000-dash')

    # 코치 선임 전 준비(자금·명성만 세이브 상태로 준비 — 조작은 실클릭)
    await page.evaluate("""() => { CLUB.funds = 6000; CLUB.fame = 80; saveClub(); applyClub(); renderHub(); }""")
    await tap(page, '#hubTabs button[data-tab="ops"]', 600)
    await tap(page, '[data-act="coach"]', 800)
    base = await page_state(page)
    hire_btns = await page.evaluate("""() => [...document.querySelectorAll('[data-hire]')].map(b => ({ k: b.dataset.hire, t: b.innerText.replace(/\\s+/g,' ').trim(), dis: b.disabled }))""")
    import re as _re
    def _cost(t):
        m = _re.search(r'([\d,]+)만원', t)
        return int(m.group(1).replace(',', '')) if m else 0
    s_btn = next((b for b in hire_btns if _cost(b['t']) >= 1000), None)
    BIG_FEE = _cost(s_btn['t']) if s_btn else 0
    BIG_FAME = int(_re.search(r'명성 (\d+)', s_btn['t']).group(1)) if s_btn and '명성' in s_btn['t'] else 0
    HIRE_ROLE = s_btn['k'].split(':')[0] if s_btn else 'mgr'
    ok('① 고액(1,000만원+) 코치 매물 존재·선임가 표기', bool(s_btn) and not s_btn['dis'], {'btn': s_btn, 'fee': BIG_FEE, 'fame': BIG_FAME})
    await shot(page, 'a001-coach-center', '#mBody')

    # ① 고액 선임 확인창 — 취소 → 자금 변화 0
    if s_btn:
        await tap(page, '[data-hire="%s"]' % s_btn['k'], 700)
        cf = await page.evaluate("""() => ({ open: document.getElementById('modal').classList.contains('show'),
           title: document.getElementById('mTitle').textContent,
           body: document.getElementById('mBody').innerText.replace(/\\s+/g,' ').slice(0,200),
           yes: document.querySelector('[data-cyes]') ? document.querySelector('[data-cyes]').innerText.trim() : null })""")
        ok('① 고액(S) 코치 선임 확인 시트가 뜬다(취소/선임하기)', cf['open'] and '코치 선임 확인' in cf['title'] and cf['yes'] is not None, cf)
        await shot(page, 'a002-coach-confirm', '#mBody')
        if cf['open'] and await page.locator('[data-cno]').count():
            await tap(page, '[data-cno]', 500)
        mid = await page_state(page)
        ok('① [취소]면 자금·명성 그대로(실수 방지)', mid['funds'] == base['funds'] and mid['fame'] == base['fame'],
           {'before': [base['funds'], base['fame']], 'after': [mid['funds'], mid['fame']]})
        # 다시 열어 [선임하기]
        await page.evaluate("(role) => { try { openCoachCenter(role); } catch(e){} }", HIRE_ROLE)
        await tap(page, '[data-hire="%s"]' % s_btn['k'], 600)
        if await page.locator('[data-cyes]').count():
            await tap(page, '[data-cyes]', 900)
        hired = await page_state(page)
        ok('① [선임하기]로 체결 — 자금 -%d · 명성 -%d' % (BIG_FEE, BIG_FAME),
           round(base['funds'] - hired['funds']) == BIG_FEE and round(base['fame'] - hired['fame']) == BIG_FAME,
           {'funds': [base['funds'], hired['funds']], 'fame': [base['fame'], hired['fame']]})
        # ② 중복 재계약 차감 0 — 버튼 비활성 + 강제 클릭 무효
        cc = await page.evaluate("""() => ({ titles: document.getElementById('mTitle').textContent,
           btns: [...document.querySelectorAll('[data-hire]')].map(b => ({ k: b.dataset.hire, t: b.innerText.replace(/\\s+/g,' ').trim(), dis: b.disabled })),
           tiers: [...document.querySelectorAll('#mBody .ccHead .cur')].map(e => e.innerText.replace(/\\s+/g,' ').trim()),
           locks: [...document.querySelectorAll('#mBody .ofLock')].map(e => e.innerText.replace(/\\s+/g,' ').trim()) })""")
        onbtn = [b for b in cc['btns'] if b['dis'] and (b['t'] in ('재임 중', '이미 재계약 완료'))]
        ok('② 선임 직후 같은 코치 버튼 비활성([재임 중]/[이미 재계약 완료])', bool(onbtn), cc['btns'][:4])
        tier_badges = await page.evaluate("""() => [...document.querySelectorAll('#mBody .ccHead .cur .ofTier')].map(e => ({ t: e.textContent.trim(), cls: e.className }))""")
        ok('② 현재 코치 카드에 등급(S/A/B/C) 표시', bool(tier_badges) and all(x['t'] in ('S', 'A', 'B', 'C', '기본') for x in tier_badges) and any(x['t'] != '기본' for x in tier_badges), tier_badges)
        ok('② 계약 표시 = 이번 시즌 말까지', any('시즌 말까지' in l for l in cc['locks']), cc['locks'][:3])
        await shot(page, 'a003-coach-hired', '#mBody')
        # 비활성 버튼을 실제로 눌러 본다(차감 0 확인)
        try:
            await page.locator('[data-hire="%s"]' % s_btn['k']).click(timeout=2000, force=True)
            await page.wait_for_timeout(500)
        except Exception:
            pass
        after = await page_state(page)
        ok('② 같은 코치를 한 번 더 눌러도 자금이 빠지지 않는다', after['funds'] == hired['funds'],
           {'funds': [hired['funds'], after['funds']]})
        # 시즌 중에는 교체 불가(잠금) 확인
        lock_msg = await page.evaluate("""() => [...document.querySelectorAll('[data-hire]')].map(b => ({ t: b.innerText.replace(/\\s+/g,' ').trim(), dis: b.disabled }))""")
        ok('② 시즌 중 다른 코치 = [계약 중] 비활성', any(x['t'] == '계약 중' and x['dis'] for x in lock_msg), lock_msg[:9])
        await clear_modal(page)
    else:
        ok('① S 코치 매물 찾기', False, hire_btns)

    # ③ 시즌 전환 → 만료 표시 + 빈자리 + 재계약 25%
    await clear_modal(page)
    await tap(page, '#hubTabs button[data-tab="season"]', 600)
    for _ in range(14):
        s = await page_state(page)
        if s['phase'] == 'done':
            break
        if not await tapv(page, '[data-act="admblk"]', 700):
            if not await tapv(page, '[data-act="adm1"]', 500):
                break
        await clear_modal(page)
    s = await page_state(page)
    ok('③ 시즌 종료(비시즌) 도달', s['phase'] == 'done', s)
    if s['phase'] == 'done':
        before_ns = await page.evaluate("""() => ({ mgr: CLUB.coach.mgr, plan: admitPlan(), fresh0: (SEASON.d.off && SEASON.d.off.fresh ? SEASON.d.off.fresh.length : null) })""")
        await tapv(page, '[data-act="newseason"]', 1500)
        await page.wait_for_timeout(900)
        ent = await page.evaluate("""() => ({ open: document.getElementById('modal').classList.contains('show'),
            title: (document.getElementById('mTitle') || {}).textContent || '',
            sub: (document.getElementById('mSub') || {}).textContent || '',
            body: (document.getElementById('mBody') || {}).innerText || '',
            g1: CLUB.bat.concat(CLUB.pit).filter(p => gradeNum(p) === 1).length })""")
        await shot(page, 'a010-entrance-count')
        import re as _re2
        mm = _re2.search(r'새 식구 (\d+)명', ent['body'] or '')
        shown = int(mm.group(1)) if mm else None
        ok('⑤ 졸업식·입학 요약의 새 식구 수 = 실제 1학년 합류 수', shown is not None and shown == ent['g1'],
           {'shown': shown, 'g1': ent['g1'], 'plan': before_ns['plan'], 'title': ent['title'], 'sub': ent['sub']})
        await clear_modal(page)
        await clear_modal(page); await clear_wcut(page, 12)
        ns = await page.evaluate("""(role) => ({ season: seasonNo(), mgr: CLUB.coach[role], hired: !!coachHired(role),
            seat: coachSeat(role) ? coachSeat(role).name : null, st: coachSeat(role) ? coachSeat(role).tier : null,
            ct: coachContractOf(role),
            mk: coachMarketOpen(), fresh: (SEASON.d.off && SEASON.d.off.fresh ? SEASON.d.off.fresh.length : null),
            total: clubTotal() })""", HIRE_ROLE)
        ok('③ 새 시즌 — 코치 계약 만료(until < 시즌) · 효과(빈자리) 해제',
           bool(ns['mgr']) and ns['ct'] and ns['ct']['expired'] and ns['hired'] is False,
           {k: ns[k] for k in ('season', 'mgr', 'hired', 'seat', 'mk', 'total')})
        ok('③ 만료 좌석은 이름·등급을 남긴다(교체 판단)', ns['seat'] is not None, ns['seat'])
        ok('③ 코치 시장 열림(새 시즌)', ns['mk'] is True, ns['mk'])
        # 코치 초빙 센터 — 만료 표시
        await tap(page, '#hubTabs button[data-tab="ops"]', 600)
        await clear_modal(page)
        await tap(page, '[data-act="coach"]', 800)
        dash = await page.evaluate("""() => [...document.querySelectorAll('#mBody .ofLock')].map(e => e.innerText.replace(/\\s+/g,' ').trim())""")
        ok('③ 코치 카드 = 계약 만료 · 재계약 필요(빈자리)', any('계약 만료' in d for d in dash), dash[:4])
        await shot(page, 'a004-coach-expired', '#mBody')
        # 재계약(25%) → 효과 복귀
        ren = await page.evaluate("""() => [...document.querySelectorAll('[data-hire]')].map(b => ({ k: b.dataset.hire, t: b.innerText.replace(/\\s+/g,' ').trim(), dis: b.disabled }))""")
        REN_FEE = int(round(BIG_FEE * 0.25))
        ok('③ 만료 코치 재계약가 = 영입가 25%%(%d만원)' % REN_FEE, any(x['t'].startswith('재계약 %s만원' % format(REN_FEE, ',')) for x in ren), ren[:6])
        await shot(page, 'a005-coach-renew-btn', '#mBody')
        rb = next((x for x in ren if x['t'].startswith('재계약 %s만원' % format(REN_FEE, ','))), None)
        funds0 = (await page_state(page))['funds']
        if rb:
            await tap(page, '[data-hire="%s"]' % rb['k'], 800)
            if await page.locator('[data-cyes]').count():
                await tap(page, '[data-cyes]', 900)
            await clear_modal(page)
            r1 = await page.evaluate("""(role) => ({ hired: !!coachHired(role), ct: coachContractOf(role), funds: CLUB.funds })""", HIRE_ROLE)
            ok('③ 재계약 체결 — %d만원 차감 · 이번 시즌 계약 · 효과 복귀' % REN_FEE,
               round(funds0 - r1['funds']) == REN_FEE and r1['hired'] and r1['ct']['covered'],
               {'d': funds0 - r1['funds'], 'hired': r1['hired'], 'ct': r1['ct']})
            await page.evaluate("(role) => { try { openCoachCenter(role); } catch(e){} }", HIRE_ROLE)
            again = await page.evaluate("""() => [...document.querySelectorAll('[data-hire]')].map(b => ({ t: b.innerText.replace(/\\s+/g,' ').trim(), dis: b.disabled }))""")
            ok('③ 재계약 직후 다시 [이미 재계약 완료] 비활성', any('이미 재계약 완료' in x['t'] and x['dis'] for x in again), again[:4])
            await clear_modal(page)
        # ⑤ 입학 예정 표기 = 실제 합류
        await page.wait_for_timeout(900)
        ent = await page.evaluate("""() => ({ open: document.getElementById('modal').classList.contains('show'),
            title: document.getElementById('mTitle').textContent,
            sub: (document.getElementById('mSub') || {}).textContent || '',
            body: (document.getElementById('mBody') || {}).innerText || '',
            g1: CLUB.bat.concat(CLUB.pit).filter(p => gradeNum(p) === 1).length })""")
        await shot(page, 'a010-entrance-count')
        await clear_modal(page)

    # ④ 경제 — 명성 1,200 · 고시설에서 승리 흑자
    await page.evaluate("""() => { CLUB.fame = 1202; CLUB.fac = { train:5, stad:5, farm:5, scout:5, med:5, mgr:5 }; saveClub(); applyClub(); renderHub(); }""")
    ec = await page.evaluate("""() => ({ inc: incomePreview(true), loss: incomePreview(false), upkeep: clubUpkeep(),
        fame: CLUB.fame, mul: fameIncMul(), stars: facSum() })""")
    ok('④ 명성 1,202·★30 — 승리 순수익이 마이너스가 아니다', ec['inc']['net'] > 0, ec)
    ok('④ 승리 최소 흑자 보장(≥6만원)', ec['inc']['net'] >= 6, ec['inc'])
    await tap(page, '#hubTabs button[data-tab="ops"]', 600)
    money = await page.evaluate("""() => { const m = document.querySelector('.moneyCard'); return m ? m.innerText.replace(/\\s+/g,' ').slice(0, 220) : null }""")
    ok('④ 운영 탭 수입 견적에 승리 실수령 +금액 표기', bool(money) and '승리 시 실수령' in money and '마이너스' not in money, money)
    await shot(page, 'a006-economy-1200', '.moneyCard')

    # 실제 1경기 빠른 시뮬 — 승리 시 순수익 흑자
    await tap(page, '#hubTabs button[data-tab="season"]', 500)
    incs = []
    for _ in range(2):
        if await page.locator('[data-act="szsim"]').count():
            await tapv(page, '[data-act="szsim"]', 800)
        elif await page.locator('[data-act="adm1"]').count():
            await tapv(page, '[data-act="adm1"]', 700)
        else:
            break
        await clear_modal(page)
        inc = await page.evaluate("() => st.income ? { net: st.income.net, boost: st.income.boost, win: (SEASON.d.results.slice(-1)[0]||{}).w } : null")
        if inc:
            incs.append(inc)
        await page.wait_for_timeout(200)
    ok('④ 실제 시뮬 경기 — 이긴 경기의 운영비 순수익 > 0', bool(incs) and all(i['net'] > 0 for i in incs if i['win']),
       incs)

    # ⑤ 긴급 운영비 지원 — 자금 0 → 스카우트 1회
    await clear_modal(page)
    await page.evaluate("() => { CLUB.funds = 0; CLUB.rescueS = 0; saveClub(); applyClub(); renderHub(); }")
    await tap(page, '#hubTabs button[data-tab="ops"]', 600)
    r0 = await page.evaluate("""() => ({ row: document.querySelector('.rcRow') ? document.querySelector('.rcRow').innerText.replace(/\\s+/g,' ').trim() : null,
       dis: document.querySelector('[data-act="opsrescue"]') ? document.querySelector('[data-act="opsrescue"]').disabled : null,
       fee: scoutFee(), funds: CLUB.funds })""")
    ok('⑤ 자금 0 — 긴급 운영비 버튼 활성', r0['row'] is not None and r0['dis'] is False, r0)
    await shot(page, 'a007-rescue-before', '.rcRow')
    await tap(page, '[data-act="opsrescue"]', 900)
    r1 = await page.evaluate("""() => ({ funds: CLUB.funds, fame: CLUB.fame, used: CLUB.rescueS, fee: scoutFee(),
       dis: document.querySelector('[data-act="opsrescue"]') ? document.querySelector('[data-act="opsrescue"]').disabled : null,
       row: document.querySelector('.rcRow') ? document.querySelector('.rcRow').innerText.replace(/\\s+/g,' ').trim() : null })""")
    ok('⑤ 지원 +90만원 → 스카우트 1회(파견비) 가능', r1['funds'] >= r1['fee'] and r1['funds'] == 90, r1)
    ok('⑤ 시즌 1회 — 두 번째 신청 차단', r1['dis'] is True or (r1['row'] or '').find('사용 완료') >= 0, r1)
    await shot(page, 'a008-rescue-after', '.rcRow')

    # ⑥ 의무실 케어 — 전원 컨디션 100이면 미차감
    await page.evaluate("""() => { CLUB.bat.concat(CLUB.pit).forEach(p => { p.cond = 100; }); CLUB.funds = 500; CLUB.ops.care = 0; saveClub(); applyClub(); renderHub(); }""")
    await tap(page, '#hubTabs button[data-tab="ops"]', 600)
    care0 = await page.evaluate("() => ({ funds: CLUB.funds, cost: opsInfo().careCost, done: opsInfo().careDone })")
    await tap(page, '[data-act="opscare"]', 800)
    care1 = await page.evaluate("""() => ({ funds: CLUB.funds, done: opsInfo().careDone,
        toast: (document.getElementById('toast') || {}).textContent || '' })""")
    ok('⑥ 컨디션 100 → 케어 자금 미차감 + 안내 문구', round(care0['funds'] - care1['funds']) == 0,
       {'before': care0, 'after': care1})
    ok('⑥ 안내 = 이미 선수단 컨디션이 가득', '가득' in (care1['toast'] or ''), care1['toast'])
    await shot(page, 'a009-care-full')

    await page.evaluate("() => { try { saveClub(); } catch(e){} }")
    await page.context.storage_state(path=STATE_A)
    return True


# ═══════════════════════ PART B ═══════════════════════
async def part_b(page):
    await boot(page, clear=not os.path.exists(STATE_A))
    if not await page.evaluate("() => !!window.CLUB"):
        await create_club(page)
    await admin_on(page)
    # ⑦ 스킵 자동 로테이션 — 주전 체력 15 · 벤치 100
    await page.evaluate("""() => {
      const nl = []; const bench = [];
      CLUB.lineup.forEach(e => { const p = findP1(e.pid); if (p) { p.cond = 15; nl.push(p.name); } });
      CLUB.bat.filter(p => !p.role && CLUB.lineup.every(e => e.pid !== p.pid)).forEach(p => { p.cond = 100; bench.push(p.name); });
      CLUB.rot87 = null; saveClub(); applyClub(); renderHub(); window.__bench = bench; window.__start = nl;
    }""")
    await tap(page, '#hubTabs button[data-tab="season"]', 500)
    await tapv(page, '[data-act="adm1"]', 900) or await tapv(page, '[data-act="szsim"]', 900)
    await clear_modal(page)
    rot = await page.evaluate("""() => ({ rot: CLUB.rot87, lineup: CLUB.lineup.map(e => { const p = findP1(e.pid); return p ? { n: p.name, c: Math.round(p.cond) } : null; }) })""")
    ok('⑦ 스킵 시 체력 40 미만 주전 자동 로테이션', bool(rot['rot'] and rot['rot']['moves']), rot['rot'])
    ok('⑦ 교체된 주전은 벤치(체력 60+) 선수', bool(rot['rot']) and all(m['inCond'] >= 60 for m in rot['rot']['moves']), rot['rot'])
    await tap(page, '#hubTabs button[data-tab="season"]', 400)
    note = await page.evaluate("""() => { const e = [...document.querySelectorAll('.mNote')].find(x => x.innerText.indexOf('자동 로테이션') >= 0); return e ? e.innerText.replace(/\\s+/g,' ').trim() : null }""")
    ok('⑦ 시즌 탭에 자동 로테이션 기록 표시', bool(note), note)
    await shot(page, 'b001-rotation')

    # ⑧ 실경기 — 박스스코어·이닝·매니저 보고 정합 + 하이라이트 공/수 균형
    await page.evaluate("""() => { try { hlUserSet(true); } catch(e){} }""")
    await tap(page, '#hubTabs button[data-tab="dash"]', 500)
    await clear_modal(page); await clear_wcut(page, 10)
    await tapv(page, '[data-act="homeplay"]', 900) or await tap(page, '[data-act="szplay"]', 900)
    if await page.locator('[data-mgo]').count():
        await tapv(page, '[data-mgo]', 2200)
    await clear_wcut(page, 10)
    try:
        if await page.locator('[data-rate="4"]').count():
            await page.locator('[data-rate="4"]').first.click(timeout=2500)
            await page.wait_for_timeout(250)
            await page.locator('[data-rate="4"]').first.click(timeout=2500)
    except Exception:
        pass
    hlm = await page.evaluate("() => ({ on: HL.on, live: HL.live, mine: HL.liveMine|0, opp: HL.liveOpp|0, mode: HL.mode })")
    ended = await end_wait(page)
    post = await page.evaluate("""() => ({
      over: !!st.over, hl: { mine: HL.liveMine|0, opp: HL.liveOpp|0, live: HL.live },
      box: st.bbox ? Object.keys(st.bbox[st.my] || {}).map(n => ({ n, ab: st.bbox[st.my][n].ab|0, h: st.bbox[st.my][n].h|0,
        hr: st.bbox[st.my][n].hr|0, rbi: st.bbox[st.my][n].rbi|0 })) : null,
      opp: st.bbox ? Object.keys(st.bbox[st.my === st.away ? st.home : st.away] || {}).map(n => ({ n, ab: st.bbox[st.my === st.away ? st.home : st.away][n].ab|0,
        h: st.bbox[st.my === st.away ? st.home : st.away][n].h|0, hr: st.bbox[st.my === st.away ? st.home : st.away][n].hr|0,
        rbi: st.bbox[st.my === st.away ? st.home : st.away][n].rbi|0 })) : null,
      hits: st.hits, boxFix: st.boxFix87 || [], score: st.score, pbox: (st.pbox && st.pbox[st.my]) ? st.pbox[st.my].map(p => ({ n: p.name, outs: p.outs|0, h: p.h|0, er: p.er|0 })) : null,
      report: (typeof coachNotesFrom === 'function') ? coachNotesFrom() : null })""")
    ok('⑧ 실경기 9이닝 완주(실클릭)', ended and post['over'], {'over': post['over']})
    bad = [x for x in (post['box'] or []) + (post['opp'] or []) if x['hr'] > x['h'] or x['h'] > x['ab'] or x['rbi'] < x['hr']]
    ok('⑧ 박스스코어에 불가능한 기록(0타수 2홈런 등) 없음', not bad, bad[:5])
    if post['box']:
        ok('⑧ 팀 안타 = 타자 안타 합', sum(x['h'] for x in post['box']) == post['hits'][await page.evaluate("() => st.my")],
           {'sum': sum(x['h'] for x in post['box']), 'team': post['hits']})
    rep = post['report'] or {}
    ok('⑧ 매니저 보고 안타 수 = 박스스코어 실제 안타', rep.get('opH') is not None and sum(x['h'] for x in (post['opp'] or [])) == rep.get('opH'), {'report': rep.get('opH'), 'box': sum(x['h'] for x in (post['opp'] or []))})
    ok('⑧ 하이라이트 우리 공격 라이브 진입 있음', post['hl']['mine'] > 0, post['hl'])
    ok('⑧ 하이라이트 수비/공격 균형(어느 한쪽 0 아님)', post['hl']['mine'] > 0 and post['hl']['opp'] > 0, post['hl'])
    # 박스스코어 화면 · 매니저 보고 화면
    for sel in ('#btnOvHome', '#btnTeams2', '#ovHome'):
        if await page.locator(sel).count():
            try:
                await page.locator(sel).first.click(timeout=2500); await page.wait_for_timeout(800); break
            except Exception:
                pass
    await clear_modal(page); await clear_wcut(page, 8)
    await page.wait_for_timeout(500)
    # 이닝 표기 확인(3아웃 진법)
    ips = await page.evaluate("""() => ({ ipText: [0,1,2,3,4,5,10,11].map(o => ipText(o)),
       boxOuts: (st.pbox && st.pbox[st.my]) ? st.pbox[st.my].map(p => ({ outs: p.outs|0, txt: ipText(p.outs|0) })) : [] })""")
    ok('⑧ 이닝 표기가 3아웃 진법(.1/.2만)', all(not t.endswith('.0') and ('.' not in t or t.split('.')[1] in ('1', '2')) for t in ips['ipText']), ips['ipText'])
    return True


# ═══════════════════════ PART C ═══════════════════════
async def part_c(page):
    """⑩ 졸업식 진로 한 줄 + ⑨ 입학 예정 표기 = 실제 합류."""
    await boot(page, clear=False)
    has = await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)")
    if not has:
        await create_club(page)
    await admin_on(page)
    await tap(page, '#hubTabs button[data-tab="season"]', 500)
    for _ in range(16):
        s = await page_state(page)
        if s['phase'] == 'done':
            break
        got = False
        for sel in ('[data-act="admblk"]', '[data-act="adm1"]'):
            if await page.locator(sel).count():
                try:
                    await page.locator(sel).first.scroll_into_view_if_needed(timeout=5000)
                    await page.locator(sel).first.click(timeout=6000)
                    got = True
                    await page.wait_for_timeout(450)
                    break
                except Exception:
                    pass
        await clear_modal(page)
        if not got:
            break
    s = await page_state(page)
    ok('⑩ 시즌 종료(비시즌) 도달', s['phase'] == 'done', s)
    await clear_modal(page)
    opened = False
    if await page.locator('[data-act="szresult"]').count():
        try:
            await page.locator('[data-act="szresult"]').first.scroll_into_view_if_needed(timeout=5000)
            await page.locator('[data-act="szresult"]').first.click(timeout=8000)
            await page.wait_for_timeout(900)
            opened = True
        except Exception as e:
            print('szresult click fail', str(e)[:120])
    gr = await page.evaluate("""() => ({ open: document.getElementById('modal').classList.contains('show'),
       title: (document.getElementById('mTitle') || {}).textContent || '',
       rows: [...document.querySelectorAll('#mBody .gradRow')].map(e => e.innerText.replace(/\\s+/g,' ').trim()),
       plan: admitPlan(), hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
    labels = ('프로', '대학', '실업', 'OB')
    ok('⑩ 졸업식 모달이 열린다', opened and gr['open'] and '시즌 결과' in gr['title'], {'open': gr['open'], 'title': gr['title']})
    ok('⑩ 졸업생마다 진로 1줄(프로/대학/실업/OB 코치)', bool(gr['rows']) and all(any(l in r for l in labels) for r in gr['rows']), gr['rows'])
    await shot(page, 'c001-grad-career', '#mBody')
    # ⑨ 새 시즌 시작 → 입학 요약 수 = 실제 1학년
    clicked = False
    if await page.locator('[data-act="newseason"]').count():
        try:
            await page.locator('[data-act="newseason"]').first.click(timeout=4000)
            clicked = True
            await page.wait_for_timeout(1400)
        except Exception as e:
            print('modal newseason fail', str(e)[:100])
    if not clicked:
        await clear_modal(page)
        await page.wait_for_timeout(300)
        try:
            await page.locator('[data-act="newseason"]').first.scroll_into_view_if_needed(timeout=5000)
            await page.locator('[data-act="newseason"]').first.click(timeout=8000)
            await page.wait_for_timeout(1400)
        except Exception as e:
            print('tab newseason fail', str(e)[:120])
    ent = await page.evaluate("""() => ({ open: document.getElementById('modal').classList.contains('show'),
        title: (document.getElementById('mTitle') || {}).textContent || '',
        sub: (document.getElementById('mSub') || {}).textContent || '',
        body: (document.getElementById('mBody') || {}).innerText || '',
        g1: CLUB.bat.concat(CLUB.pit).filter(p => gradeNum(p) === 1).length, season: seasonNo() })""")
    import re as _re3
    mm = _re3.search(r'새 식구 (\d+)명', ent['body'] or '')
    shown = int(mm.group(1)) if mm else None
    ok('⑨ 입학 요약의 새 식구 수 = 실제 1학년 합류 수', shown is not None and shown == ent['g1'],
       {'shown': shown, 'g1': ent['g1'], 'plan': gr['plan'], 'title': ent['title'], 'sub': ent['sub'], 'season': ent['season']})
    await shot(page, 'c002-entrance')
    await clear_modal(page)
    return True


async def part_d(page):
    """⑪ 직접타격 스윙 마커 고정 — 실제 클릭으로 승부처 진입."""
    await boot(page, clear=True)
    await create_club(page)
    await admin_on(page)
    await page.evaluate("() => { try { hlUserSet(false); } catch(e){} }")
    await tap(page, '#hubTabs button[data-tab="dash"]', 400)
    await clear_modal(page); await clear_wcut(page, 8)
    if await page.locator('[data-act="homeplay"]').count():
        await tapv(page, '[data-act="homeplay"]', 900)
    else:
        await tapv(page, '[data-act="szplay"]', 900)
    if await page.locator('[data-mgo]').count():
        await tapv(page, '[data-mgo]', 2200)
    await clear_wcut(page, 8)
    for _ in range(30):
        if await page.evaluate("() => !!(st.started && !st.over && st.stage === 'idle')"):
            break
        await page.wait_for_timeout(300)
    got_ask = False
    for _ in range(90):
        if await page.locator('#caGo').count() and await page.locator('#caGo').is_visible():
            got_ask = True
            break
        # 8회 우리 공격 + 2루 주자 상태를 계속 재장전(타석이 끝나며 주자가 사라질 수 있다)
        await page.evaluate("""() => {
          if (!st.started || st.over) return;
          if (battingKey() !== st.my) return;
          if (st.inning < 8) st.inning = 8;
          if (st.outs >= 3) st.outs = 1;
          if (!st.bases[1]) {
            const r = st.roster[st.my]; const b = (r.lineup || [])[4] || (r.lineup || [])[0];
            if (b) st.bases[1] = { name: b.name, pid: b.pid };
          }
          if (st.clutch) st.clutch.used = false;
          try { updateHud(); } catch(e){}
        }""")
        await page.wait_for_timeout(260)
    dbg = await page.evaluate("""() => ({ started: !!st.started, over: !!st.over, paused: !!st.paused, auto: !!st.auto,
        stage: st.stage, inning: st.inning, half: st.half, my: st.my, bat: (typeof battingKey === 'function') ? battingKey() : null,
        outs: st.outs, bases: (st.bases || []).map(b => b ? (b.name || 'x') : null),
        clutch: st.clutch ? { on: !!st.clutch.on, ask: !!st.clutch.ask, used: !!st.clutch.used } : null,
        hubHidden: document.getElementById('hub').classList.contains('hidden') })""")
    ok('⑪ 8회 득점권 → 승부처 제안(직접 타격) 노출', got_ask, dbg)
    if got_ask:
        await shot(page, 'c003-clutch-ask', '#clutchAsk')
        await tap(page, '#caGo', 900)
        for _ in range(60):
            if await page.evaluate("() => !!(st.manual && st.manual.p > 0.55)"):
                break
            await page.wait_for_timeout(60)
        pre = await page.evaluate("() => st.manual ? { p: st.manual.p, at: st.manual.at } : null")
        if await page.locator('#cuSwing').count():
            await page.locator('#cuSwing').click(timeout=2500)
        await page.wait_for_timeout(60)
        f1 = await page.evaluate("() => st.manual ? { p: st.manual.p, atP: st.manual.atP, q: st.manual.q, at: st.manual.at, fx: st.manual.fx } : null")
        await shot(page, 'c004-clutch-frozen')
        await page.wait_for_timeout(240)
        f2 = await page.evaluate("() => st.manual ? { p: st.manual.p, atP: st.manual.atP } : (st.clutch && st.clutch.lastJudge ? { last: st.clutch.lastJudge } : null)")
        frozen = bool(f1 and f1.get('at') is not None and f1.get('atP') is not None and
                      ((f2 or {}).get('p') == f1.get('p') or (f2 or {}).get('last')))
        ok('⑪ 스윙 순간 마커가 판정 위치에 고정(0.24초 뒤에도 같은 자리)', frozen, {'pre': pre, 'at_swing': f1, 'later': f2})
        perf = await page.evaluate("() => ({ last: st.clutch ? st.clutch.last : null, judge: st.clutch ? st.clutch.lastJudge : null, fb: (document.getElementById('cuFb')||{}).textContent || '' })")
        ok('⑪ 스윙 판정(FAST/LATE/PERFECT/MISS) 표기', bool(perf['last']), perf)
        await shot(page, 'c005-clutch-feedback')
    return True


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                   is_mobile=True, has_touch=True, locale='ko-KR')
        if PART != 'a' and os.path.exists(STATE_A):
            pass
        await ctx.route('**/sw.js*', lambda r: r.fulfill(status=200, content_type='application/javascript', body='/*qa*/'))
        page = await ctx.new_page()
        page.on('console', lambda m: ERR.append(m.text[:250]) if m.type == 'error' else None)
        page.on('pageerror', lambda e: ERR.append('pageerror: ' + str(e)[:300]))
        page.on('response', lambda r: BAD.append('%d %s' % (r.status, r.url[-60:])) if r.status >= 400 else None)
        if PART == 'a':
            await part_a(page)
        elif PART == 'b':
            await part_b(page)
        elif PART == 'c':
            await part_c(page)
        else:
            await part_d(page)
        s = await page_state(page)
        ok('⑫ 가로 넘침 0', s['hOver'] == 0, s)
        ok('⑫ 콘솔 오류 0', len(ERR) == 0, ERR[:4])
        ok('⑫ HTTP ≥400 0', len(BAD) == 0, BAD[:4])
        passed = sum(1 for r in RES if r['ok'])
        print('RESULT %d/%d' % (passed, len(RES)))
        json.dump({'part': PART, 'res': RES, 'err': ERR, 'bad': BAD},
                  open(EVI + '/check_v87%s_%s.json' % (PART, TAG), 'w'), ensure_ascii=False, indent=1)
        await br.close()

asyncio.run(main())
