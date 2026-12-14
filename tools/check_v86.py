# -*- coding: utf-8 -*-
"""v86 실클릭 검수 — 관리자 상점 가격표 정리 + 감독 패스 30일.

PART=a  ⓪ v86 표기 · ① 관리자 5연타 ON/OFF(일반 화면엔 상점 미노출) · ② 카탈로그 7종(conv/ad/합본 삭제)
        · ③ 전체 초기화 · ④ 대조군 훈련(패스 없음, 배율 1.00) · ⑤ 감독 패스 구매(D-30 · conv/ad 동기)
PART=b  ⑥ 새 시즌 리필 → 패스 훈련(+5% 실제 적용 · 결과 칩) · ⑦ 30일 누적 연장(D-60) · ⑧ 실경기 ×4 배속
        · ⑨ sp_mgr 단품 1,900원 1명 해금 → 10/10 완료 · ⑩ alumni +400만원/★+1/용품+2
        · ⑪ 옛 세이브(conv/ad) 하위 호환 · ⑫ 넘침·오류 0

모든 조작은 Playwright 실제 탭. PART=a 가 남긴 세이브(evidence/v86_stateA_{W}x{H}.json)를 PART=b 가 물려받는다.
"""
import asyncio, json, os, time
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v86'
W = int(os.environ.get('VW', '390')); H = int(os.environ.get('VH', '844'))
TAG = '%dx%d' % (W, H)
PART = (os.environ.get('PART') or 'a').lower()
LIVE = os.environ.get('LIVE') == '1'
URL = os.environ.get('URL') or ('https://hojin8811-dev.github.io/Dot-baseball/?v=86' if LIVE else 'http://127.0.0.1:8785/?v=86')
SHOTS = ROOT + '/shots'
STATE_A = ROOT + '/evidence/v86_stateA_%s.json' % TAG
STATE_B = ROOT + '/evidence/v86_stateB_%s.json' % TAG
STATE_C = ROOT + '/evidence/v86_stateC_%s.json' % TAG
V85 = ROOT + '/evidence/v85_state_%s.json' % TAG
_chain = {'b': (STATE_A, V85), 'c': (STATE_B, STATE_A, V85)}
if PART == 'a':
    STATE = STATE_C if os.path.exists(STATE_C) else V85
else:
    STATE = next((f for f in _chain[PART] if os.path.exists(f)), V85)
os.makedirs(SHOTS, exist_ok=True); os.makedirs(ROOT + '/evidence', exist_ok=True)
RES, ERR, BAD = [], [], []
_n = [0]
DAY = 86400000

SHOP_JS = """() => {
  const cards = [...document.querySelectorAll('#modal .shopIt')];
  const one = id => {
    const c = cards.find(x => x.dataset.shopit === id);
    if (!c) return null;
    return { name: (c.querySelector('.shopItH>b') || {}).textContent || '',
      status: (c.querySelector('.st') || {}).textContent || '',
      prices: [...c.querySelectorAll('.shopPr span')].map(s => (s.innerText || '').replace(/\\s+/g, ' ').trim()),
      perks: [...c.querySelectorAll('.shopFet li')].map(s => (s.textContent || '').trim()),
      btns: [...c.querySelectorAll('.shopBtns button')].map(b => ({ t: (b.innerText || '').replace(/\\s+/g, ' ').trim(), dis: !!b.disabled })),
      note: (c.querySelector('.shopNote') || {}).textContent || '' };
  };
  const dp = directorPassState();
  return { n: cards.length, ids: cards.map(x => x.dataset.shopit),
    sp: one('sp_mgr'), dpCard: one('director_pass'), alum: one('alumni'),
    modalTxt: (document.getElementById('mBody') || {}).innerText || '',
    dpState: { active: dp.active, legacy: dp.legacy, days: dp.days, until: dp.until },
    trainMul: trainPassMul(),
    flags: hasClub() ? { pass: JSON.parse(JSON.stringify(CLUB.pass || {})), mgrSp: (CLUB.mgrSp || []).slice(),
      funds: CLUB.funds, fac: JSON.parse(JSON.stringify(CLUB.fac || {})), gear: CLUB.gear | 0,
      owned: JSON.parse(JSON.stringify((CLUB.shop || {}).owned || {})),
      bought: JSON.parse(JSON.stringify((CLUB.shop || {}).bought || {})) } : null,
    overflow: (() => { const m = document.getElementById('mBody'); return m ? m.scrollWidth - m.clientWidth : -1; })(),
    hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth };
}"""


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + json.dumps(detail, ensure_ascii=False)[:560], flush=True)


async def shot(page, name, el=None):
    _n[0] += 1
    p = '%s/v86%s-%03d-%s-%s.png' % (SHOTS, PART, _n[0], name, TAG)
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
    await loc.click(timeout=12000)
    await page.wait_for_timeout(wait)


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
        await page.wait_for_timeout(180)
    return False


async def clear_modal(page):
    for _ in range(6):
        if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
            return True
        try:
            await page.locator('#mClose').click(timeout=2500)
        except Exception:
            await page.evaluate("() => { try { closeModal(); } catch(e){} }")
        await page.wait_for_timeout(200)
    return True


async def close_train(page):
    for _ in range(3):
        try:
            if await page.evaluate("() => document.getElementById('train').classList.contains('hidden')"):
                return True
        except Exception:
            return True
        try:
            await page.locator('#train [data-trc]').first.click(timeout=2500)
        except Exception:
            await page.evaluate("() => { try { closeTrain(); } catch(e){} }")
        await page.wait_for_timeout(350)
    return True


async def shop_click(page, sel, wait=880):
    """상점 버튼 실클릭 — 연타 가드(700ms)·토스트 페이드 뒤에 누른다."""
    await page.wait_for_timeout(100)
    loc = page.locator(sel).first
    await loc.scroll_into_view_if_needed(timeout=8000)
    try:
        await loc.click(timeout=8000)
    except Exception:
        await page.wait_for_timeout(500)
        await loc.click(timeout=8000)
    await page.wait_for_timeout(wait)


async def shop(page):
    return await page.evaluate(SHOP_JS)


async def open_shop(page):
    await close_train(page)
    await clear_modal(page)
    await clear_wcut(page)
    if not await page.evaluate("() => ADMIN_MODE"):
        for _ in range(5):
            await page.locator('#hubLogo').click(timeout=5000, force=True)
            await page.wait_for_timeout(90)
        await page.wait_for_timeout(400)
    await tap(page, '#hubTabs button[data-tab="dash"]', 550)
    await tap(page, '#shopBar', 750)


async def train(page):
    """실클릭 훈련 — [훈련하기] → [훈련 실행] → 결과 패널."""
    await close_train(page)
    await clear_modal(page)
    await clear_wcut(page)
    await tap(page, '#hubTabs button[data-tab="dash"]', 550)
    await tap(page, '[data-act="train"]', 1000)
    left = await page.evaluate("() => (CLUB && CLUB.train) ? CLUB.train.left : -1")
    if left <= 0:
        return {'left': left, 'ran': False}
    await tap(page, '[data-trainrun]', 2000)
    await clear_wcut(page, 8)
    await page.wait_for_timeout(400)
    out = await page.evaluate("""() => typeof TRN_RESULT !== 'undefined' ? {
        passMul: TRN_RESULT.passMul, passN: TRN_RESULT.passN | 0, sess: TRN_RESULT.sess,
        gains: (TRN_RESULT.gains || []).length, left: (typeof CLUB !== 'undefined' && CLUB.train) ? CLUB.train.left : -1,
        panel: (document.getElementById('trPanel') || {}).innerText ? document.getElementById('trPanel').innerText.replace(/\\s+/g, ' ').slice(0, 300) : '',
        chip: !!(document.getElementById('trPanel') || {innerText:''}).innerText.match(/감독 패스 훈련 \\+5%/) } : null""")
    out['ran'] = True
    return out


async def boot(page):
    await page.goto(URL, wait_until='load', timeout=60000)
    await page.wait_for_timeout(1500)
    if await page.locator('#tsContinue').count() and await page.locator('#tsContinue').first.is_visible():
        await tap(page, '#tsContinue', 1600)
    for _ in range(8):
        if not await page.locator('#mtSkip').count():
            break
        try:
            if await page.locator('#mtSkip').first.is_visible():
                await page.locator('#mtSkip').first.click(timeout=2000)
                await page.wait_for_timeout(250)
        except Exception:
            break
    await clear_modal(page); await clear_wcut(page)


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
        await boot(page)

        v = await page.evaluate("() => ({ t: document.title, brand: (document.querySelector('.brand i')||{}).textContent, kick: (document.querySelector('#titleScreen .tsKick i')||{}).textContent, ver: (window.__V82B||{}).ver })")
        ok('⓪ v86 표기(문서 제목·헤더 배지·타이틀·__V82B.ver)',
           'v86' in (v['t'] or '') and v['brand'] == 'v86' and v['kick'] == 'v86' and v['ver'] == 'v86', v)
        base = await page.evaluate("() => ({ started: st.started, admin: ADMIN_MODE, club: hasClub(), phase: (window.SEASON && SEASON.d) ? SEASON.d.phase : null, sid: (window.SEASON && SEASON.d) ? SEASON.d.sid : null, gp: (window.SEASON && SEASON.d) ? SEASON.d.gp : null })")
        ok('⓪ 이어하기 — 창단 세이브 로드', base['club'] is True and base['started'] is False, base)
        if PART == 'a':
            await shot(page, 'title')

        if PART == 'a':
            # ① 관리자 OFF → 상점 미노출 → ON
            if base['admin']:
                for _ in range(5):
                    await page.locator('#hubLogo').click(timeout=5000, force=True)
                    await page.wait_for_timeout(90)
                await page.wait_for_timeout(450)
            await tap(page, '#hubTabs button[data-tab="dash"]', 650)
            off = await page.evaluate("() => ({ admin: ADMIN_MODE, bar: !!document.querySelector('#hubBody .shopBar') })")
            ok('① 관리자 OFF(5연타) — 일반 플레이어 화면에 상점 바 없음', off['admin'] is False and off['bar'] is False, off)
            for _ in range(5):
                await page.locator('#hubLogo').click(timeout=5000, force=True)
                await page.wait_for_timeout(90)
            await page.wait_for_timeout(550)
            on = await page.evaluate("() => ({ admin: ADMIN_MODE, bar: !!document.querySelector('#hubBody .shopBar'), barTxt: ((document.querySelector('#hubBody .shopBar')||{}).innerText||'').replace(/\\s+/g,' ') })")
            ok('① 관리자 5연타 ON — 상점 바 노출', on['admin'] is True and on['bar'] is True and '상점' in on['barTxt'], on)

            # ② 카탈로그 7종
            await tap(page, '#shopBar', 850)
            s = await shop(page)
            ok('② 카탈로그 7종 — conv · ad_remove · bundle_pass 삭제, director_pass 1종으로 통합',
               s['n'] == 7 and 'director_pass' in s['ids']
               and not any(i in s['ids'] for i in ('conv', 'ad_remove', 'bundle_pass')),
               {'n': s['n'], 'ids': s['ids'], 'overflow': s['overflow'], 'hOver': s['hOver']})
            dpc = s['dpCard'] or {}
            ok('② 감독 패스 카드 — 이름 · 「30일 3,900원」 · 혜택 3줄(4배속 / 광고 제거 / 훈련 +5%)',
               dpc.get('name') == '감독 패스 30일' and dpc.get('prices') == ['30일 3,900원']
               and any('4배속' in x for x in dpc.get('perks', []))
               and any('광고' in x for x in dpc.get('perks', []))
               and any('훈련 효율 +5%' in x for x in dpc.get('perks', [])),
               {'name': dpc.get('name'), 'prices': dpc.get('prices'), 'perks': dpc.get('perks'), 'status': dpc.get('status')})
            await shot(page, 'shop-top')
            await shot(page, 'dp-card', '#modal [data-shopit="director_pass"]')

            # ③ 전체 초기화
            await shop_click(page, '#modal [data-shopresetall]')
            s0 = await shop(page)
            ok('③ 전체 초기화 — 감독 패스 미보유 · directorUntil 0 · 훈련 배율 1.00',
               s0['dpCard']['status'] == '미보유' and s0['dpState']['active'] is False
               and not s0['dpState']['until'] and s0['trainMul'] == 1
               and not s0['flags']['pass'].get('conv') and not s0['flags']['pass'].get('ad'),
               {'card': s0['dpCard']['status'], 'dp': s0['dpState'], 'mul': s0['trainMul'], 'pass': s0['flags']['pass']})

            # ④ 대조군 훈련
            await clear_modal(page)
            t0 = await train(page)
            ok('④ 대조군 훈련(패스 없음) — TRN_RESULT.passMul 1.00 · 결과 칩 없음',
               t0.get('ran') and t0.get('passMul') == 1 and t0.get('chip') is False, t0)
            await shot(page, 'train-no-pass', '#trPanel')
            await close_train(page)

            # ⑤ 감독 패스 구매
            await open_shop(page)
            t_buy = time.time() * 1000
            await shop_click(page, '#modal [data-shopit="director_pass"] button[data-shopbuy]')
            s1 = await shop(page)
            until1 = s1['dpState']['until']
            d1 = (until1 - t_buy) / DAY
            ok('⑤ 감독 패스 구매 — 활성 D-30 · directorUntil ≈ now+30일 · conv/ad=1 · 훈련 배율 1.05',
               s1['dpState']['active'] is True and s1['dpState']['legacy'] is False
               and s1['dpState']['days'] == 30 and 29.9 < d1 < 30.1
               and s1['flags']['pass'].get('conv') == 1 and s1['flags']['pass'].get('ad') == 1
               and s1['trainMul'] == 1.05
               and s1['dpCard']['status'] == '활성 중 · D-30'
               and '남은 30일' in s1['dpCard']['note'] and '만료' in s1['dpCard']['note'],
               {'dp': s1['dpState'], 'daysFromNow': round(d1, 3), 'pass': s1['flags']['pass'],
                'card': s1['dpCard']['status'], 'note': s1['dpCard']['note'], 'mul': s1['trainMul']})
            await shot(page, 'dp-active', '#modal [data-shopit="director_pass"]')

        elif PART == 'b':
            # ⑥ 새 시즌 시작 → 주간 훈련 리필 → 패스 훈련 +5%
            await clear_modal(page)
            await tap(page, '#hubTabs button[data-tab="season"]', 800)
            rolled = False
            if await page.locator('[data-act="newseason"]').count():
                await tap(page, '[data-act="newseason"]', 2200)
                await clear_modal(page)
                rolled = True
            await page.wait_for_timeout(600)
            t1 = await train(page)
            ok('⑥ 새 시즌 리필 후 패스 훈련 — TRN_RESULT.passMul 1.05 · 확률 적용 인원(passN) 10명+ · 결과 칩 [감독 패스 훈련 +5%]',
               rolled and t1.get('ran') and t1.get('passMul') == 1.05 and (t1.get('passN') or 0) >= 10 and t1.get('chip') is True,
               t1)
            await shot(page, 'train-with-pass', '#trPanel')
            await close_train(page)

            # ⑦ 30일 연장
            await open_shop(page)
            before = await shop(page)
            until1 = before['dpState']['until']
            await shop_click(page, '#modal [data-shopit="director_pass"] button[data-shopbuy]')
            s2 = await shop(page)
            add = (s2['dpState']['until'] - until1) / DAY
            ok('⑦ 재구매 — 남은 기간 뒤로 +30일 누적 · D-60 · 버튼 [30일 연장]',
               abs(add - 30) < 0.02 and s2['dpState']['days'] == 60
               and s2['dpCard']['status'] == '활성 중 · D-60'
               and '연장' in (s2['dpCard']['btns'][0]['t'] if s2['dpCard']['btns'] else ''),
               {'added': round(add, 3), 'days': s2['dpState']['days'], 'until': s2['dpState']['until'],
                'card': s2['dpCard']['status'], 'btn': s2['dpCard']['btns'], 'note': s2['dpCard']['note']})
            await shot(page, 'dp-d60', '#modal [data-shopit="director_pass"]')

            # ⑧ 실경기 ×4 배속
            await clear_modal(page); await clear_wcut(page)
            await tap(page, '#hubTabs button[data-tab="dash"]', 650)
            match = None
            try:
                await tap(page, '[data-act="homeplay"]', 900)
                if await page.locator('[data-mgo]').count():
                    await page.locator('[data-mgo]').first.click(timeout=6000)
                    await page.wait_for_timeout(2200)
                await clear_wcut(page, 10)
                if await page.locator('[data-rate="4"]').count():
                    rloc = page.locator('[data-rate="4"]').first
                    dis = await rloc.evaluate("el => !!el.disabled")
                    await rloc.click(timeout=8000)
                    await page.wait_for_timeout(600)
                    match = await page.evaluate("""() => ({ started: st.started, rate: st.rate,
                      btns: [...document.querySelectorAll('[data-rate]')].map(b => ({ r: b.dataset.rate, on: b.classList.contains('on'), dis: !!b.disabled })),
                      pass: (CLUB && CLUB.pass) ? { conv: CLUB.pass.conv, ad: CLUB.pass.ad, until: CLUB.pass.directorUntil } : null })""")
                    match['dis'] = dis
                    await shot(page, 'match-4x')
            except Exception as e:
                print('match err', e, flush=True)
            ok('⑧ 실경기 ×4 배속 — 감독 패스 보유 상태에서 잠금 없이 ×4 적용',
               bool(match) and match['started'] is True and match['rate'] == 4 and match['dis'] is False
               and any(b['r'] == '4' and b['on'] for b in match['btns']), match or 'no match')
            try:
                if await page.locator('#adminSkipFab').count() and await page.locator('#adminSkipFab').is_visible():
                    await page.locator('#adminSkipFab').click(timeout=4000)
                    await page.wait_for_timeout(1200)
                for _ in range(6):
                    if await page.locator('[data-mclose]').count() and await page.locator('[data-mclose]').first.is_visible():
                        await page.locator('[data-mclose]').first.click(timeout=3000)
                        await page.wait_for_timeout(450)
                        break
                    await page.wait_for_timeout(350)
            except Exception as e:
                print('end match err', e, flush=True)
            await clear_modal(page); await clear_wcut(page)

        else:
            # ⑨ sp_mgr
            await open_shop(page)
            await shop_click(page, '#modal [data-shopresetall]')
            sp0 = (await shop(page))['sp']
            await shop_click(page, '#modal [data-shopit="sp_mgr"] button[data-shopbuy]')
            s1b = await shop(page)
            ok('⑨ sp_mgr 단품 1회 — 1,900원 단일 가격 · 1명 해금 · 해금 1/10명 · 다음 매니저 안내',
               sp0['prices'] == ['스페셜 매니저 1명 1,900원'] and '2,500' not in s1b['modalTxt'] and '10종' not in s1b['modalTxt']
               and len(s1b['flags']['mgrSp']) == 1 and s1b['sp']['status'] == '해금 1/10명'
               and '해금 1/10명' in s1b['sp']['note'],
               {'prices0': sp0['prices'], 'mgrSp': s1b['flags']['mgrSp'], 'status': s1b['sp']['status'], 'btn': s1b['sp']['btns']})
            for _ in range(9):
                try:
                    await shop_click(page, '#modal [data-shopit="sp_mgr"] button[data-shopbuy]', 800)
                except Exception as e:
                    print('sp buy skip', e, flush=True)
            s10 = await shop(page)
            bt = (s10['sp']['btns'] or [{}])[0]
            ok('⑨ sp_mgr 10회 누적 — 10명 전원 · 버튼 비활성(구매 완료 10/10명)',
               len(s10['flags']['mgrSp']) == 10 and s10['sp']['status'] == '해금 10/10명'
               and bt.get('dis') is True and '구매 완료' in bt.get('t', ''),
               {'n': len(s10['flags']['mgrSp']), 'status': s10['sp']['status'], 'btn': bt})
            await shot(page, 'sp-10of10', '#modal [data-shopit="sp_mgr"]')

            # ⑩ alumni
            await shop_click(page, '#modal [data-shopresetall]')
            # 1회 지급 상품 — 이미 받은 세이브는 다시 주지 않으므로 '첫 구매' 상황을 만들고 실클릭으로 산다
            await page.evaluate("() => { delete CLUB.pass.alumniAt; saveClub(); }")
            await page.wait_for_timeout(200)
            b0 = (await shop(page))['flags']
            await shop_click(page, '#modal [data-shopit="alumni"] button[data-shopbuy]')
            a0 = (await shop(page))['flags']
            ok('⑩ alumni — 운영비 +400만원 · 실내 연습장/합숙소 ★+1 · 용품 +2회',
               abs((a0['funds'] - b0['funds']) - 400) < 0.01
               and a0['fac']['train'] == min(5, b0['fac']['train'] + 1)
               and a0['fac']['farm'] == min(5, b0['fac']['farm'] + 1) and a0['gear'] == b0['gear'] + 2,
               {'dfund': round(a0['funds'] - b0['funds'], 3), 'fac0': b0['fac'], 'fac1': a0['fac'], 'gear': [b0['gear'], a0['gear']]})
            await shot(page, 'alumni', '#modal [data-shopit="alumni"]')

            # ⑪ 옛 세이브 하위 호환 (conv/ad 영구 플래그만 있는 세이브를 모사 → 재부팅)
            await page.evaluate("""() => { const raw = localStorage.getItem('kbb5_club_v1');
                if (!raw) return; const c = JSON.parse(raw);
                c.pass = Object.assign({}, c.pass || {}); delete c.pass.directorUntil;
                c.pass.conv = 1; c.pass.ad = 1; localStorage.setItem('kbb5_club_v1', JSON.stringify(c)); }""")
            await page.reload(wait_until='load')
            await page.wait_for_timeout(1700)
            if await page.locator('#tsContinue').count() and await page.locator('#tsContinue').first.is_visible():
                await tap(page, '#tsContinue', 1500)
            await clear_modal(page); await clear_wcut(page)
            await open_shop(page)
            s3 = await shop(page)
            ok('⑪ 옛 세이브(conv/ad 영구 플래그만) 하위 호환 — 활성 중 · 무기한 · 훈련 배율 1.05',
               s3['dpState']['legacy'] is True and s3['dpState']['active'] is True
               and s3['dpCard']['status'] == '활성 중 · 무기한' and s3['trainMul'] == 1.05,
               {'dp': s3['dpState'], 'card': s3['dpCard']['status'], 'note': s3['dpCard']['note'], 'mul': s3['trainMul']})
            await shot(page, 'legacy-save', '#modal [data-shopit="director_pass"]')

        # 넘침 · 오류 (양쪽 파트 공통)
        ov = await page.evaluate("""() => ({ body: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          mBody: (() => { const m = document.getElementById('mBody'); return m ? m.scrollWidth - m.clientWidth : -1; })(),
          hub: (() => { const b = document.getElementById('hubBody'); return b ? b.scrollWidth - b.clientWidth : -1; })() })""")
        ok('⑫ 가로 넘침 0(문서·모달·허브)', ov['body'] == 0 and ov['mBody'] <= 0 and ov['hub'] <= 0, ov)
        ok('⑫ 콘솔·페이지 오류 0 · HTTP≥400 0', len(ERR) == 0 and len(BAD) == 0, {'err': ERR[:6], 'bad': BAD[:6]})

        await page.evaluate("() => { try { saveClub(); } catch(e){} }")
        await ctx.storage_state(path={'a': STATE_A, 'b': STATE_B, 'c': STATE_C}[PART])
        await br.close()

    npass = sum(1 for r in RES if r['ok'])
    print('\n=== v86 %s PART=%s — %d/%d PASS ===' % (TAG, PART, npass, len(RES)), flush=True)
    out = ROOT + '/evidence/check_v86%s_%s%s.json' % (PART, TAG, '_live' if LIVE else '')
    json.dump({'tag': TAG, 'part': PART, 'live': LIVE, 'url': URL, 'pass': npass, 'total': len(RES),
               'console': ERR, 'http4xx': BAD, 'items': RES}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps({'tag': TAG, 'part': PART, 'live': LIVE, 'pass': npass, 'total': len(RES),
                      'console': ERR[:5], 'http4xx': BAD[:5],
                      'fails': [r['name'] for r in RES if not r['ok']]}, ensure_ascii=False), flush=True)
    print('saved', out, flush=True)
    if npass != len(RES):
        raise SystemExit(1)


asyncio.run(main())
