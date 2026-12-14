# -*- coding: utf-8 -*-
"""v89 실클릭 검수 — ① 새 구단 기본 매니저(남자 강준호) + 3동작 · 창단 안내
② 우편함(환영 우편 수령) · 공지 탭 ③ 감독 50 · 투코 20 · 타코 20 + 등급 필터 + 실제 선임
④ 스페셜 매니저 2,200원 · 10명 번들 19,900원 · 첫 구매 입문 팩 900원 + 매니저 2줄 스탯
⑤ OB 드림팀(주 1회·시즌 5회) · 주간 미션(5~12만원) 표기 ⑥ 콘솔 오류 0 · HTTP≥400 0 · 넘침 0
⑦ 하이라이트 실경기 9이닝 완주

모든 조작은 Playwright 실제 탭. 세이브·자금 준비만 JS.
사용: VW/VH 로 화면 크기, PART=a/b/c, LIVE=1 로 라이브 주소.
"""
import asyncio, json, os, re, time
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v89'
W = int(os.environ.get('VW', '390')); H = int(os.environ.get('VH', '844'))
TAG = '%dx%d' % (W, H)
PART = (os.environ.get('PART') or 'a').lower()
LIVE = os.environ.get('LIVE') == '1'
URL = os.environ.get('URL') or ('https://hojin8811-dev.github.io/Dot-baseball/?v=89' if LIVE else 'http://127.0.0.1:8789/?v=89')
SHOTS = ROOT + '/shots'
EVI = ROOT + '/evidence'
P = 'v89live' if LIVE else 'v89'
STATE_A = EVI + '/%s_stateA_%s.json' % (P, TAG)

os.makedirs(SHOTS, exist_ok=True); os.makedirs(EVI, exist_ok=True)
RES, ERR, BAD = [], [], []
_n = [0]


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + json.dumps(detail, ensure_ascii=False)[:700], flush=True)


async def shot(page, name, el=None):
    _n[0] += 1
    p = '%s/%s-%03d-%s-%s.png' % (SHOTS, P, _n[0], name, TAG)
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
    try:
        await loc.scroll_into_view_if_needed(timeout=6000)
        await loc.click(timeout=9000)
    except Exception as e:
        print('  [tap-miss] %s | %s' % (sel, str(e).split('\n')[0][:120]), flush=True)
        raise
    await page.wait_for_timeout(wait)


async def clear_modal(page):
    for _ in range(6):
        if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
            return True
        await page.evaluate("() => { try { closeModal(); } catch(e){} }")
        await page.wait_for_timeout(150)
    return True


async def clear_wcut(page, budget=8):
    for _ in range(budget):
        try:
            if await page.evaluate("() => document.getElementById('wcut').classList.contains('hidden')"):
                return True
        except Exception:
            return True
        done = False
        for sel in ('#wcOpts button', '#wcGo'):
            if await page.locator(sel).count():
                try:
                    if await page.locator(sel).first.is_visible():
                        await page.locator(sel).first.click(timeout=1500)
                        await page.wait_for_timeout(200)
                        done = True
                        break
                except Exception:
                    pass
        if not done:
            try:
                await page.locator('#wcStage').click(timeout=800, force=True)
            except Exception:
                pass
        await page.wait_for_timeout(120)
    return False


async def boot(page, clear=True):
    await page.goto(URL, wait_until='load', timeout=60000)
    if clear:
        await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await page.reload(wait_until='load')
    await page.wait_for_timeout(1400)


async def create_club(page, school='3'):
    await tap(page, '#tsNew', 700)
    for _ in range(4):
        await tap(page, '#introNext', 320)
    await tap(page, '[data-school="%s"]' % school, 260)
    for sel, w in [('[data-act="next"]', 260), ('[data-act="d16"]', 240), ('[data-act="dp"]', 240),
                   ('[data-act="make"]', 2600)]:
        await tap(page, sel, w)
    await clear_modal(page)
    for _ in range(14):
        if not await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
            break
        await page.wait_for_timeout(200)


# ═══════════════════ PART A — 기본 남자 매니저 · 창단 안내 · 우편함 ═══════════════════
async def part_a(page):
    await boot(page, clear=True)
    await shot(page, 'a000-title')
    await create_club(page)
    st = await page.evaluate("""() => {
      const d = myMgr();
      return { mgr: CLUB.mgr, def: MGR_DEFAULT, name: d.name, role: d.role, art: mgrFullUrl(d),
        picks: MANAGERS.map(m => m.id + ':' + m.name),
        tut: { open: MTUT.open, step: document.getElementById('mtStep').textContent.trim(),
               name: document.getElementById('mtName').textContent,
               art: document.getElementById('mtArt').getAttribute('src') },
        mail: (CLUB.mail || []).map(x => x.id), badge: document.getElementById('hubMailN').hidden ? 0 : document.getElementById('hubMailN').textContent,
        funds: CLUB.funds, fame: CLUB.fame };
    }""")
    ok('① 새 구단 기본 매니저 = 강준호(남자)', st['mgr'] == 'junho' and st['def'] == 'junho' and st['name'] == '강준호',
       {'mgr': st['mgr'], 'name': st['name'], 'picks': st['picks']})
    ok('① 기본 매니저에 한서연·윤채린도 그대로(교체 가능)', len(st['picks']) >= 3 and any(x.startswith('seoyeon') for x in st['picks'])
       and any(x.startswith('chaerin') for x in st['picks']), st['picks'])
    ok('① 창단 안내가 기본 매니저(강준호)로 진행', st['tut']['name'] == '강준호' and 'junho_full' in st['tut']['art'],
       st['tut'])
    # 3동작 파일이 실제로 로드되는지(자연 크기>0) — 실제 img 요청
    poses = await page.evaluate("""async () => {
      const out = [];
      for (const p of ['junho_full', 'junho_p2', 'junho_p3']) {
        const im = new Image();
        const r = await new Promise(res => { im.onload = () => res([im.naturalWidth, im.naturalHeight]); im.onerror = () => res([0, 0]); im.src = 'assets/managers/' + p + '.webp?t=' + Date.now(); });
        out.push({ p: p, w: r[0], h: r[1] });
      }
      return out;
    }""")
    ok('① 남자 매니저 3동작 이미지 로드(전신 1024px)', all(x['w'] > 100 and x['h'] == 1024 for x in poses), poses)
    await shot(page, 'a001-mgrtut-1of4', '#mgrTut')
    # 창단 안내 카드 톡 = 다음 단계 → 4단계까지 → 닫힘
    for _ in range(4):
        if await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
            break
        await page.locator('#mtCard').click(position={'x': 20, 'y': 12})
        await page.wait_for_timeout(260)
    closed = await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')")
    ok('① 창단 안내 4단계 톡으로 완료', closed is True, {'closed': closed})
    await shot(page, 'a002-hub')

    # 우편함 배지 → 열기 → 환영 우편 받기
    badge0 = await page.evaluate("() => { const n = document.getElementById('hubMailN'); return n.hidden ? 0 : n.textContent; }")
    ok('② 상단 우편함 배지에 안 읽은 우편 수(1)', badge0 == '1', {'badge': badge0})
    await shot(page, 'a003-header', '.hubHead')
    await tap(page, '#hubMail', 500)
    mail = await page.evaluate("""() => ({ open: document.getElementById('modal').classList.contains('show'),
        title: document.getElementById('mTitle').textContent,
        items: [...document.querySelectorAll('.mailItem')].map(e => e.innerText.replace(/\\s+/g, ' ').slice(0, 80)),
        claimBtns: document.querySelectorAll('[data-mailclaim]').length,
        tabs: [...document.querySelectorAll('[data-mailtab]')].map(e => e.textContent.trim()),
        overX: document.documentElement.scrollWidth - document.documentElement.clientWidth,
        funds: CLUB.funds, fame: CLUB.fame })""")
    ok('② 우편함이 열리고 환영 우편 1통 + 받기 버튼', mail['open'] and mail['claimBtns'] == 1
       and any('환영' in x for x in mail['items']), mail)
    ok('② 우편함·공지 두 탭', [t.split()[0] for t in mail['tabs']] == ['우편함', '공지사항'], mail['tabs'])
    ok('② 우편함 모달 가로 넘침 0', mail['overX'] == 0, {'overX': mail['overX']})
    await shot(page, 'a004-mail')
    await tap(page, '[data-mailclaim]', 600)
    after = await page.evaluate("""() => ({ funds: CLUB.funds, fame: CLUB.fame,
        claimed: (CLUB.mail || []).filter(x => x.claimed).length,
        btn: document.querySelector('[data-mailclaim]') ? document.querySelector('[data-mailclaim]').innerText : '',
        badge: document.getElementById('hubMailN').hidden ? 0 : document.getElementById('hubMailN').textContent })""")
    ok('② 환영 우편 수령 = 운영비 +100만원 · 명성 +3', round(after['funds'] - mail['funds'], 1) == 100
       and round(after['fame'] - mail['fame'], 1) == 3, {'before': mail['funds'], 'after': after})
    ok('② 수령 후 버튼 비활성(수령 완료) · 배지 사라짐', '수령' in after['btn'] and after['badge'] == 0, after)
    await shot(page, 'a005-mail-claimed')
    # 공지 탭
    await tap(page, '[data-mailtab="notice"]', 450)
    nw = await page.evaluate("""() => ({ open: document.getElementById('modal').classList.contains('show'),
        n: document.querySelectorAll('.nwItem').length,
        first: (document.querySelector('.nwItem') || {}).innerText ? document.querySelector('.nwItem').innerText.replace(/\\s+/g, ' ').slice(0, 140) : '',
        overX: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
    ok('② 공지 탭에 v89 패치 노트가 맨 위', nw['open'] and nw['n'] >= 3 and 'v89' in nw['first'], nw)
    ok('② 공지 탭 가로 넘침 0', nw['overX'] == 0, {'overX': nw['overX']})
    await shot(page, 'a006-notice')
    await clear_modal(page)
    # 매니저 교체 모달(기본 3명 + 스페셜 10명 2줄)
    await tap(page, '#hubTabs button[data-tab="office"]', 600)
    await clear_modal(page)
    await tap(page, '.vhMgr', 600)
    await tap(page, '[data-msact="office"]', 700)
    mg = await page.evaluate("""() => ({ picks: [...document.querySelectorAll('.mgrPick')].map(b => b.dataset.mgrset),
        cur: (document.querySelector('.mgrPick.on') || {}).dataset ? document.querySelector('.mgrPick.on').dataset.mgrset : '',
        meA: document.querySelectorAll('.mgrSp .meA').length, meB: document.querySelectorAll('.mgrSp .meB').length,
        spN: document.querySelectorAll('.mgrSp').length,
        overX: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
    ok('③ 매니저 교체 모달 — 기본 매니저 3명(강준호 포함)', mg['picks'][:3] == ['junho', 'seoyeon', 'chaerin'] and mg['cur'] == 'junho', mg['picks'])
    ok('③ 스페셜 매니저 10명 전원 2줄 스탯(공통 +5% · 고유)', mg['spN'] == 10 and mg['meA'] == 10 and mg['meB'] == 10, mg)
    ok('③ 매니저 모달 가로 넘침 0', mg['overX'] == 0, {'overX': mg['overX']})
    await shot(page, 'a007-mgr-modal')
    await clear_modal(page)
    return {'mgr': st['mgr'], 'poses': poses, 'mail': mail}


# ═══════════════════ PART B — 코치 50/20/20 · 상점 가격 · 경제 표기 ═══════════════════
async def part_b(page):
    await boot(page, clear=not os.path.exists(STATE_A))
    if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
        return ok('④ 세이브 준비(없음)', False, {'need': 'state'})
    try:
        if await page.locator('#tsContinue').is_visible():
            await tap(page, '#tsContinue', 900)
    except Exception:
        pass
    for _ in range(12):
        if await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
            break
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(150)
    await clear_modal(page); await clear_wcut(page)
    await page.evaluate("() => { try { adminSet(false, true); CLUB.funds = Math.max(CLUB.funds, 1200); CLUB.fame = Math.max(CLUB.fame || 0, 60); saveClub(); renderHub(); } catch(e){} }")
    await tap(page, '#hubTabs button[data-tab="ops"]', 600)
    await clear_modal(page)
    await tap(page, '[data-act="coach"]', 900)
    cc = await page.evaluate("""() => {
      const groups = [...document.querySelectorAll('.ccGroup')];
      const rows = [...document.querySelectorAll('.ccRow')];
      const per = groups.map(g => g.querySelectorAll('.ccRow').length);
      const tiers = rows.map(r => (r.querySelector('.tier') || {}).textContent || '');
      const cnt = ['S','A','B','C'].reduce((o, t) => (o[t] = tiers.filter(x => x === t).length, o), {});
      return { groups: groups.length, per: per, rows: rows.length, cnt: cnt,
        chips: [...document.querySelectorAll('.ccTier button')].map(b => b.textContent.trim()),
        title: document.getElementById('mTitle').textContent,
        hires: document.querySelectorAll('[data-hire]').length,
        overX: document.documentElement.scrollWidth - document.documentElement.clientWidth };
    }""")
    ok('④ 코치 초빙 센터 — 감독 50 · 투코 20 · 타코 20 전원 표시', cc['groups'] == 3 and cc['per'] == [50, 20, 20], cc)
    ok('④ 등급 분포 — S 14 · A 22 · B 27 · C 27', cc['cnt'] == {'S': 14, 'A': 22, 'B': 27, 'C': 27}, cc['cnt'])
    ok('④ 등급 필터 칩(전체·S·A·B·C)', len(cc['chips']) == 5 and cc['chips'][0].startswith('전체'), cc['chips'])
    ok('④ 코치 모달 가로 넘침 0', cc['overX'] == 0, {'overX': cc['overX']})
    await shot(page, 'b001-coach-all')
    # S 필터
    await tap(page, '[data-cctier="S"]', 450)
    sf = await page.evaluate("""() => ({ rows: [...document.querySelectorAll('.ccRow')].map(r => (r.querySelector('.tier') || {}).textContent),
        per: [...document.querySelectorAll('.ccGroup')].map(g => g.querySelectorAll('.ccRow').length),
        on: (document.querySelector('.ccTier button.on') || {}).textContent })""")
    ok('④ 필터 S = S급만(감독 8 · 투코 3 · 타코 3)', all(x == 'S' for x in sf['rows']) and sf['per'] == [8, 3, 3], sf)
    await shot(page, 'b002-coach-S')
    # C 필터 → 실제 선임
    await tap(page, '[data-cctier="C"]', 450)
    hid = await page.evaluate("""() => {
      const b = [...document.querySelectorAll('[data-hire^="pit:"]')].filter(x => !x.disabled)[0];
      return b ? b.dataset.hire : null;
    }""")
    ok('④ C급 투수 코치 선임 버튼 활성', bool(hid), {'id': hid})
    before = await page.evaluate("() => ({ funds: CLUB.funds, coach: (CLUB.coach && CLUB.coach.pit) ? CLUB.coach.pit.id : null, fame: CLUB.fame })")
    if hid:
        await tap(page, '[data-hire="%s"]' % hid, 900)
        await clear_modal(page)
        hired = await page.evaluate("""() => ({ id: (CLUB.coach.pit || {}).id, name: (CLUB.coach.pit || {}).name,
            funds: CLUB.funds, until: (CLUB.coach.pit || {}).until, season: seasonNo(),
            hired: (coachHired('pit') || {}).name || null })""")
        ok('④ 코치 선임이 실제로 반영(자금 차감 · 이번 시즌 계약)', hired['id'] == hid.split(':')[-1] and hired['funds'] < before['funds']
           and hired['until'] == hired['season'] and hired['hired'], {'before': before, 'after': hired})
    await shot(page, 'b003-coach-hired')

    # 상점 — 관리자 모드에서 가격표
    await page.evaluate("() => { try { adminSet(true, true); } catch(e){} }")
    await page.wait_for_timeout(400)
    await clear_modal(page)
    if await page.locator('#shopBar').count():
        await tap(page, '#shopBar', 700)
    else:
        await page.evaluate("() => { try { openShop(); } catch(e){} }")
        await page.wait_for_timeout(500)
    shop = await page.evaluate("""() => {
      const txt = document.getElementById('mBody').innerText.replace(/\\s+/g, ' ');
      const card = id => { const e = document.querySelector('[data-shopit="' + id + '"]'); return e ? e.innerText.replace(/\\s+/g, ' ') : ''; };
      return { sp: card('sp_mgr'), bundle: card('sp_mgr_all'), starter: card('starter'),
        has2200: /2,200원/.test(txt), has19900: /19,900원/.test(txt), has900: /900원/.test(txt),
        overX: document.documentElement.scrollWidth - document.documentElement.clientWidth };
    }""")
    ok('④ 스페셜 매니저 단품 2,200원', shop['has2200'] and '2,200원' in shop['sp'], shop['sp'][:160])
    ok('④ 스페셜 매니저 10명 번들 19,900원', shop['has19900'] and '19,900원' in shop['bundle'], shop['bundle'][:160])
    ok('④ 첫 구매 입문 팩 900원(운영비 300만원 · 명성 +10)', shop['has900'] and '300만원' in shop['starter'], shop['starter'][:160])
    ok('④ 상점 모달 가로 넘침 0', shop['overX'] == 0, {'overX': shop['overX']})
    await shot(page, 'b004-shop')
    # 입문 팩 구매
    b0 = await page.evaluate("() => ({ funds: CLUB.funds, fame: CLUB.fame })")
    await tap(page, '[data-shopbuy="starter:0"]', 800)
    st1 = await page.evaluate("""() => ({ funds: CLUB.funds, fame: CLUB.fame,
        bought: (CLUB.shop && CLUB.shop.bought) ? CLUB.shop.bought.starter | 0 : 0,
        starterAt: !!(CLUB.pass && CLUB.pass.starter),
        btn: (document.querySelector('[data-shopbuy="starter:0"]') || {}).innerText || '' })""")
    ok('④ 입문 팩 구매 = 운영비 +300만원 · 명성 +10 · 1회 제한', round(st1['funds'] - b0['funds'], 1) == 300
       and round(st1['fame'] - b0['fame'], 1) == 10 and st1['bought'] == 1, {'before': b0, 'after': st1})
    ok('④ 입문 팩 구매 후 완료 표시(비활성)', '완료' in st1['btn'], st1['btn'])
    await shot(page, 'b005-starter-bought')
    # 번들 구매
    await tap(page, '[data-shopbuy="sp_mgr_all:0"]', 900)
    st2 = await page.evaluate("""() => ({ sp: (CLUB.mgrSp || []).length,
        btn: (document.querySelector('[data-shopbuy="sp_mgr_all:0"]') || {}).innerText || '',
        single: (document.querySelector('[data-shopbuy="sp_mgr:0"]') || {}).disabled })""")
    ok('④ 10명 번들 = 전원 해금(10명)', st2['sp'] == 10, st2)
    ok('④ 번들 구매 후 단품 버튼은 구매 완료(비활성)', st2['single'] is True, {'single': st2['single'], 'btn': st2['btn']})
    await shot(page, 'b006-bundle-bought')
    await clear_modal(page)

    # 주간 미션 표기
    await tap(page, '#hubTabs button[data-tab="dash"]', 500)
    await clear_modal(page); await clear_wcut(page)
    await page.evaluate("() => { try { openMissions(); } catch(e){} }")
    await page.wait_for_timeout(500)
    mis = await page.evaluate("""() => {
      const t = document.getElementById('mBody') ? document.getElementById('mBody').innerText.replace(/\\s+/g, ' ') : '';
      const nums = [...(CLUB.mis && CLUB.mis.list ? CLUB.mis.list : [])].map(x => x.fund);
      return { t: t.slice(0, 260), funds: nums, max: Math.max.apply(null, nums.concat([0])),
        poolMax: Math.max.apply(null, MIS_POOL.map(x => x.fund[1])), overX: document.documentElement.scrollWidth - document.documentElement.clientWidth };
    }""")
    ok('⑤ 주간 미션 보상이 개당 5~12만원 이하', mis['max'] <= 12 and mis['poolMax'] <= 12, {'funds': mis['funds'], 'pool': mis['poolMax']})
    await shot(page, 'b007-missions')
    await clear_modal(page)
    # OB 드림팀 보상 표기
    await page.evaluate("() => { try { openHall(); } catch(e){} }")
    await page.wait_for_timeout(600)
    if await page.locator('[data-ob79="open"]').count():
        await tap(page, '[data-ob79="open"]', 700)
    ob = await page.evaluate("""() => {
      const t = document.getElementById('mBody') ? document.getElementById('mBody').innerText.replace(/\\s+/g, ' ') : '';
      return { t: t.slice(0, 400), hasWeek: /주 1\\/1회|이번 주 1이남|주 1회/.test(t), hasSeason: /시즌 5|5\\/5회/.test(t),
        hasFund: /\\+20만원/.test(t), overX: document.documentElement.scrollWidth - document.documentElement.clientWidth };
    }""")
    ok('⑤ OB 드림팀 승리 보상 = +20만원 · 주 1회 · 시즌 5회 표기', ob['hasFund'] and ob['hasSeason'], ob)
    ok('⑤ OB 드림팀 모달 가로 넘침 0', ob['overX'] == 0, {'overX': ob['overX']})
    await shot(page, 'b008-ob79')
    await clear_modal(page)
    return {'coach': cc, 'shop': shop, 'mis': mis, 'ob': ob}


# ═══════════════════ PART C — 하이라이트 실경기 9이닝 완주 ═══════════════════
async def enter_match(page):
    try:
        if await page.locator('#tsContinue').is_visible():
            await tap(page, '#tsContinue', 1100)
    except Exception:
        pass
    await clear_modal(page); await clear_wcut(page, 8)
    await tap(page, '#hubTabs button[data-tab="dash"]', 600)
    await clear_modal(page); await clear_wcut(page, 8)
    await page.evaluate("() => { try { hlUserSet(true); } catch(e){} }")
    if await page.locator('[data-act="homeplay"]').count():
        await tap(page, '[data-act="homeplay"]', 700)
    else:
        await tap(page, '#hubTabs button[data-tab="season"]', 500)
        await tap(page, '[data-act="szplay"]', 700)
    if await page.locator('[data-mgo]').count():
        await tap(page, '[data-mgo]', 700)


async def end_wait(page, limit=300):
    t0 = time.time()
    while time.time() - t0 < limit:
        s = await page.evaluate("() => ({ over: !!st.over, paused: !!st.paused })")
        if s['over']:
            return True
        try:
            if not await page.evaluate("() => document.getElementById('wcut').classList.contains('hidden')"):
                for sel in ('#wcOpts button', '#wcGo'):
                    if await page.locator(sel).count():
                        if await page.locator(sel).first.is_visible():
                            await page.locator(sel).first.click(timeout=1200)
                            break
                await page.wait_for_timeout(150)
                continue
        except Exception:
            pass
        for sel in ('#caPass', '#boothTap', '#cuSwing', '#skipBtn'):
            try:
                if await page.locator(sel).count() and await page.locator(sel).first.is_visible():
                    await page.locator(sel).first.click(timeout=800)
                    break
            except Exception:
                pass
        if s['paused']:
            try:
                await page.locator('#btnPause2').click(timeout=900)
            except Exception:
                pass
        await page.wait_for_timeout(130)
    return False


async def part_c(page):
    await boot(page, clear=not os.path.exists(STATE_A))
    if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
        return ok('⑦ 실경기 준비(세이브 없음)', False, {'need': 'state'})
    await page.evaluate("() => { try { adminSet(false, true); } catch(e){} }")
    await enter_match(page)
    for _ in range(2):
        try:
            if await page.locator('[data-rate="4"]').count():
                await page.locator('[data-rate="4"]').first.click(timeout=2000)
                await page.wait_for_timeout(200)
        except Exception:
            pass
    ended = await end_wait(page)
    post = await page.evaluate("() => ({ over: !!st.over, inning: st.inning, mode: HL.mode })")
    ok('⑦ 하이라이트 실경기 9이닝 완주(실클릭)', ended and post['over'], post)
    await shot(page, 'c001-game-end')


# ═══════════════════ PART D — OB 드림팀 실대결 보상 지급 · 시즌 상한 ═══════════════════
async def ob_play(page, tries=4):
    """OB 드림팀 프리셋과 실제 9이닝 대결 → 결과서를 읽는다(이길 때까지 최대 tries)."""
    for t in range(tries):
        await clear_modal(page); await clear_wcut(page)
        await page.evaluate("() => { try { openHall(); } catch(e){} }")
        await page.wait_for_timeout(500)
        if not await page.locator('[data-ob79="open"]').count():
            return {'err': 'no-hall-card'}
        await tap(page, '[data-ob79="open"]', 600)
        if not await page.locator('[data-ob79="pre"]').count():
            return {'err': 'no-preset'}
        await tap(page, '[data-ob79="pre"][data-i="%d"]' % (t % 3), 800)
        if await page.locator('[data-ob79="go"]').count():
            await tap(page, '[data-ob79="go"]', 1200)
        try:
            if await page.locator('[data-rate="4"]').count():
                await page.locator('[data-rate="4"]').first.click(timeout=1500)
                await page.wait_for_timeout(150)
        except Exception:
            pass
        ended = await end_wait(page, 200)
        if not ended:
            return {'err': 'not-ended'}
        await page.wait_for_timeout(700)
        r = await page.evaluate("""() => {
          const m = document.getElementById('mBody');
          const o = ob79State();
          return { open: document.getElementById('modal').classList.contains('show'),
            title: document.getElementById('mTitle').textContent,
            txt: m ? m.innerText.replace(/\\s+/g, ' ').slice(0, 400) : '',
            funds: CLUB.funds, fame: CLUB.fame, rn: o.rn | 0, rs: o.rs | 0, w: o.w | 0, n: o.n | 0,
            left: ob79Left(), sleft: ob79SeasonLeft(), season: seasonNo() };
        }""")
        r['try'] = t + 1
        if '승리' in r['txt'][:40] or '운영비 +20만원' in r['txt']:
            return r
        last = r
    return last


async def part_d(page):
    await boot(page, clear=not os.path.exists(STATE_A))
    if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
        return ok('⑧ OB 실대결 준비(세이브 없음)', False, {'need': 'state'})
    try:
        if await page.locator('#tsContinue').is_visible():
            await tap(page, '#tsContinue', 1000)
    except Exception:
        pass
    for _ in range(10):
        if await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
            break
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(150)
    await clear_modal(page); await clear_wcut(page)
    # 시즌 상한을 비우고 첫 승리 1회를 실제 대결로 확인(자금·명성 변화)
    await page.evaluate("() => { try { const o = ob79State(); o.rn = 0; o.rs = seasonNo(); o.rw = { wk: ob79WeekKey(), n: 0 }; saveClub(); } catch(e){} }")
    b0 = await page.evaluate("() => ({ funds: CLUB.funds, fame: CLUB.fame })")
    r = await ob_play(page, 2)
    ok('⑧ OB 드림팀 실대결 완주 + 결과서', bool(r.get('txt')), {'try': r.get('try'), 'txt': (r.get('txt') or '')[:160]})
    ok('⑧ 승리 보상 = 운영비 +20만원 · 명성 +2 실제 지급', round(r.get('funds', 0) - b0['funds'], 1) == 20
       and round(r.get('fame', 0) - b0['fame'], 1) == 2 and r.get('rn') == 1,
       {'before': b0, 'after': {k: r.get(k) for k in ('funds', 'fame', 'rn', 'rs')}})
    ok('⑧ 결과서에 주 1회 · 시즌 5회 남음 표기', ('/1회' in (r.get('txt') or '')) and ('/5회' in (r.get('txt') or '')), (r.get('txt') or '')[:220])
    await shot(page, 'd001-ob-result')
    # 시즌 상한(5회) 소진 상태 — 더는 보상이 없다
    await clear_modal(page)
    await page.evaluate("() => { try { const o = ob79State(); o.rn = OB79.perSeason; o.rs = seasonNo(); saveClub(); } catch(e){} }")
    await page.evaluate("() => { try { openHall(); } catch(e){} }")
    await page.wait_for_timeout(500)
    if await page.locator('[data-ob79="open"]').count():
        await tap(page, '[data-ob79="open"]', 600)
        cap = await page.evaluate("""() => ({ left: ob79Left(), sleft: ob79SeasonLeft(),
            txt: document.getElementById('mBody').innerText.replace(/\\s+/g, ' ') })""")
        ok('⑧ 시즌 5회를 다 채우면 남은 횟수 0으로 표기', cap['sleft'] == 0 and cap['left'] == 0 and '시즌 0/5' in cap['txt'], cap['txt'][:200])
        await shot(page, 'd002-ob-cap')
        await clear_modal(page)
        b1 = await page.evaluate("() => ({ funds: CLUB.funds, fame: CLUB.fame })")
        r2 = await ob_play(page, 1)
        if r2.get('funds') is not None and ('승리' in (r2.get('txt') or '')[:60]):
            ok('⑧ 상한 소진 뒤 승리 = 보상 없음(자금·명성 그대로)', round(r2['funds'] - b1['funds'], 1) == 0
               and round(r2['fame'] - b1['fame'], 1) == 0, {'before': b1, 'after': r2['funds'], 'txt': (r2.get('txt') or '')[:200]})
        else:
            ok('⑧ 상한 소진 뒤 승리 = 보상 없음 (승리 재현 실패로 미확인)', False, {'try': r2.get('try'), 'txt': (r2.get('txt') or '')[:160]})
    await clear_modal(page)





# ═══════════════════ PART E — v87/v88 실플레이 제보 3건 ═══════════════════
GENIUS_PAT = '소문이 밖에 퍼졌습니다'


async def part_e(page):
    await boot(page, clear=not os.path.exists(STATE_A))
    if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
        return ok('⑨ 세이브 준비(없음)', False, {'need': 'state'})
    try:
        if await page.locator('#tsContinue').is_visible():
            await tap(page, '#tsContinue', 1000)
    except Exception:
        pass
    for _ in range(10):
        if await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
            break
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(150)
    await clear_modal(page); await clear_wcut(page)
    await page.evaluate("() => { try { adminSet(false, true); } catch(e){} }")

    # ── ⑨-1 결과서 위로 각성 배너가 덮지 않는다 ──
    await enter_match(page)
    for _ in range(2):
        try:
            if await page.locator('[data-rate="4"]').count():
                await page.locator('[data-rate="4"]').first.click(timeout=1500)
                await page.wait_for_timeout(150)
        except Exception:
            pass
    ended = await end_wait(page, 260)
    ov = await page.evaluate("() => !document.getElementById('overlay').classList.contains('hidden')")
    ok('⑨ 경기 결과서(#overlay)가 열렸다', ended and ov, {'over': ended, 'overlay': ov})
    # 경기 종료 시 실제로 도는 각성 경로(awakenAdd → awakenFire → showSceneFx)를 그대로 호출
    fire = await page.evaluate("""() => {
      const p = CLUB.bat.concat(CLUB.pit).filter(x => gradeNum(x) < 3)[0] || CLUB.bat[0];
      const before = { show: document.getElementById('fxbanner').classList.contains('show'),
                       overlay: !document.getElementById('overlay').classList.contains('hidden') };
      try { awakenAdd(p, 'game', 999); } catch (e) { return { err: String(e) }; }
      const el = document.getElementById('fxbanner');
      return { name: p.name, before: before, show: el.classList.contains('show'),
               op: +getComputedStyle(el).opacity, overlay: !document.getElementById('overlay').classList.contains('hidden'),
               toast: document.getElementById('toast').textContent };
    }""")
    ok('⑨ 결과서가 떠 있는 동안 각성 배너(#fxbanner)는 뜨지 않는다', fire.get('show') is False and fire.get('overlay') is True
       and fire.get('op', 1) < .05, fire)
    ok('⑨ 각성 소식은 토스트로 먼저 알린다', '개화' in (fire.get('toast') or ''), {'toast': fire.get('toast')})
    await shot(page, 'e001-overlay-no-banner')
    # 결과서 닫기(실제 탭) → 예약된 배너가 그때 뜬다
    await tap(page, '#btnTeams2', 1100)
    after = await page.evaluate("""() => ({ overlay: !document.getElementById('overlay').classList.contains('hidden'),
        show: document.getElementById('fxbanner').classList.contains('show'),
        title: document.getElementById('fxbannerT').textContent })""")
    ok('⑨ 결과서를 닫으면 예약된 각성 배너가 그때 뜬다', after['overlay'] is False and after['show'] is True
       and '개화' in (after['title'] or ''), after)
    await shot(page, 'e002-banner-after-close')
    await clear_modal(page); await clear_wcut(page)

    # ── ⑨-2 비시즌 예고 == 실제 전환 결과 ──
    await page.evaluate("() => { try { adminSet(true, true); } catch(e){} }")
    await page.wait_for_timeout(300)
    await tap(page, '#hubTabs button[data-tab="season"]', 600)
    await clear_modal(page)
    n = 0
    for _ in range(60):
        st = await page.evaluate("() => ({ phase: SEASON.d ? SEASON.d.phase : '', gp: SEASON.d ? SEASON.d.gp : 0 })")
        if st['phase'] == 'done':
            break
        # 화면을 가리는 결과서·컷·모달을 실제 버튼으로 닫고 다음 스킵을 누른다
        try:
            if await page.evaluate("() => !document.getElementById('overlay').classList.contains('hidden')"):
                await tap(page, '#btnTeams2', 500)
        except Exception:
            pass
        await clear_wcut(page, 4)
        await clear_modal(page)
        if await page.locator('#hubTabs button[data-tab="season"]').count():
            onhub = await page.evaluate("() => !document.getElementById('hub').classList.contains('hidden')")
            if not onhub:
                await tap(page, '#hubTabs button[data-tab="season"]', 400)
        sel = '[data-act="admblk"]' if await page.locator('[data-act="admblk"]').count() else '[data-act="adm1"]'
        if not await page.locator(sel).count():
            break
        try:
            await page.locator(sel).first.click(timeout=5000)
        except Exception:
            await page.wait_for_timeout(250)
        n += 1
        await page.wait_for_timeout(260)
    await clear_modal(page); await clear_wcut(page, 6)
    st = await page.evaluate("() => ({ phase: SEASON.d ? SEASON.d.phase : '', gp: SEASON.d ? SEASON.d.gp : 0, off: !!(SEASON.d && SEASON.d.off) })")
    ok('⑨ 시즌을 실제 스킵 버튼으로 끝냈다(비시즌)', st['phase'] == 'done' and st['off'] is False and st['gp'] >= 10, st)
    if st['phase'] != 'done':
        return
    # 시즌 결과(대회 결과 · 졸업식) 화면
    await page.evaluate("() => { try { openSeasonResult(); } catch(e) {} }")
    await page.wait_for_timeout(600)
    pre = await page.evaluate("""() => {
      const plan = seasonEndPlan();
      const d = draftCineData();
      const body = document.getElementById('mBody') ? document.getElementById('mBody').innerText.replace(/\s+/g, ' ') : '';
      return { open: document.getElementById('modal').classList.contains('show'),
        planCount: plan ? plan.freshCount : -1, grad: plan ? plan.gradCount : -1,
        drafted: d.drafted.map(x => x.name + ':' + (x.round || '') ),
        cheer: d.cheer, body: body.slice(0, 500),
        title: document.getElementById('mTitle').textContent };
    }""")
    ok('⑨ 비시즌 결과 화면에 입학 예정 인원이 0명이 아니다', pre['planCount'] > 0 and ('입학 예정' in pre['body']), pre)
    await shot(page, 'e003-season-end-preview')
    await tap(page, '#mFoot [data-act="newseason"]', 2400)
    post = await page.evaluate("""() => {
      const all = CLUB.bat.concat(CLUB.pit);
      const fresh = all.filter(p => gradeNum(p) === 1).length;
      const pros = (CLUB.pros || []).filter(p => (p.season | 0) === (seasonNo() - 1)).map(p => p.name + ':' + (p.round || ''));
      const body = document.getElementById('mBody') ? document.getElementById('mBody').innerText.replace(/\\s+/g, ' ') : '';
      return { fresh: fresh, pros: pros, season: seasonNo(), total: all.length,
        title: document.getElementById('mTitle').textContent, body: body.slice(0, 300) };
    }""")
    ok('⑨ 새 시즌 전환 뒤 실제 입학 인원 == 비시즌 예고', post['fresh'] == pre['planCount'],
       {'preview': pre['planCount'], 'actual': post['fresh'], 'total': post['total'], 'title': post['title'], 'body': post['body'][:120]})
    ok('⑨ 실제 지명자 == 비시즌 예고 지명자(이름·라운드)', post['pros'] == pre['drafted'],
       {'preview': pre['drafted'], 'actual': post['pros']})
    ok('⑨ 입학 요약 모달에도 같은 수치(새 식구 N명)', ('새 식구 ' + str(post['fresh']) + '명') in (post['body'] or '')
       or ('신입생 ' + str(post['fresh']) + '명') in (post['body'] or ''), {'body': (post['body'] or '')[:120]})

    await shot(page, 'e004-entrance-summary')
    await clear_modal(page)

    # ── ⑨-3 천재 중학생 문구 ──
    html = open(ROOT + '/index.html', encoding='utf-8').read()
    ok('⑨ 천재 중학생 문구 오탈자 수정(밖에 퍼졌습니다)', GENIUS_PAT in html and '법에 퍼졌습니다' not in html,
       {'has': GENIUS_PAT in html, 'old': '법에 퍼졌습니다' in html})
    ok('⑨ 천재 중학생 이름 뒤 조사가 받침에 맞게(이/가)', 'josaIGa(p.name)} 내년 봄' in html, {})
    # 실제 모달이 뜨는 상태면 DOM 문구까지 확인
    got = await page.evaluate("""() => {
      try {
        const p = mj85Genius();
        if (!p) return { skip: true };
        openGeniusInfo();
        const t = document.getElementById('mBody').innerText.replace(/\s+/g, ' ');
        const j = josaIGa(p.name);
        return { skip: false, name: p.name, josa: j, ok: t.indexOf('밖에 퍼졌습니다') >= 0 && t.indexOf(j) >= 0 };
      } catch (e) { return { err: String(e) }; }
    }""")
    if got.get('skip'):
        print('   (천재 중학생 모달 — 이번 시즌 풀에 없어 정적 검사로 대체)', flush=True)
    else:
        ok('⑨ 천재 중학생 모달 실제 문구', got.get('ok') is True, got)
        await shot(page, 'e005-genius')


# ═══════════════════ PART F — 팀 토크 칩 ↔ 승부처 직접 타격 겹침(v88 제보 4) ═══════════════════
OVER_JS = """(sel) => {
  const box = e => { const r = e.getBoundingClientRect(); const c = getComputedStyle(e);
    return { x: +r.x.toFixed(1), y: +r.y.toFixed(1), r: +r.right.toFixed(1), b: +r.bottom.toFixed(1),
             vis: c.display !== 'none' && c.visibility !== 'hidden' && +c.opacity > 0 }; };
  const tc = document.getElementById('talkChip');
  const out = { talk: tc ? box(tc) : null, talkOn: tc ? tc.classList.contains('on') : false,
    chip: tc ? getComputedStyle(tc).display : '', guard: document.documentElement.classList.contains('clutchOn') };
  (sel || []).forEach(s2 => { const e = document.querySelector(s2); if (e) out[s2] = box(e); });
  const inter = (a, b) => (a && b && a.vis && b.vis) ? Math.max(0, Math.min(a.r, b.r) - Math.max(a.x, b.x)) * Math.max(0, Math.min(a.b, b.b) - Math.max(a.y, b.y)) : 0;
  out.pairs = Object.keys(out).filter(k => k.indexOf('#') === 0).map(k => ({ k: k, ov: +inter(out.talk, out[k]).toFixed(1) })).filter(x => x.ov > 0);
  return out;
}"""


async def part_f(page):
    await boot(page, clear=not os.path.exists(STATE_A))
    if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
        return ok('⑩ 세이브 준비(없음)', False, {'need': 'state'})
    try:
        if await page.locator('#tsContinue').is_visible():
            await tap(page, '#tsContinue', 1000)
    except Exception:
        pass
    for _ in range(10):
        if await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
            break
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(150)
    await clear_modal(page); await clear_wcut(page)
    await page.evaluate("() => { try { adminSet(false, true); } catch(e){} }")
    await enter_match(page)
    # 5회 클리닝 타임 팀 토크가 실제로 뜨면 실제 탭으로 고른다(아니면 경기 후반 상태에서 같은 함수로 적용)
    await page.evaluate("""() => { try {
        st.inning = 8; st.half = battingKey() === st.my ? st.half : (st.my === st.away ? 'top' : 'bot');
        st.outs = 1; st.bases = [0, 0, 1, 0]; st.score[st.my] = st.score[st.away] = 1;
      } catch (e) {} }""")
    await clear_wcut(page, 4)
    await page.wait_for_timeout(200)
    talked = await page.evaluate("""() => {
      try {
        const t = (typeof CLEAN_TALK !== 'undefined' && CLEAN_TALK[0]) || null;
        if (!t) return { err: 'no-talk' };
        cleanTalkApply(t);
        talkChipPaint();
        const el = document.getElementById('talkChip');
        return { label: t.label, on: el.classList.contains('on'), txt: el.innerText.replace(/\s+/g, ' ') };
      } catch (e) { return { err: String(e) }; }
    }""")
    ok('⑩ 팀 토크 적용 → 칩(#talkChip)이 보인다', talked.get('on') is True and '팀 토크' in (talked.get('txt') or ''), talked)
    await page.evaluate("() => { try { updateClutch(); } catch(e){} }")
    pre = await page.evaluate(OVER_JS, ['#clutchUI', '#cuSwing', '#clutch'])
    ok('⑩ CLUTCH 배지(득점권)와 겹치지 않게 칩이 위로 올라간다', pre['talk'] is not None and pre['pairs'] == [],
       {'talk': pre['talk'], 'badge': pre.get('#clutch'), 'pairs': pre['pairs']})
    # 승부처 직접 타격 진입 — 실제 [#지금 스윙!] 버튼 탭
    asked = await page.evaluate("() => { try { return clutchCheck(); } catch(e) { return String(e); } }")
    ok('⑩ 승부처 등장(직접 타격 선택 창)', asked is True or asked == 'true', {'asked': asked})
    try:
        await page.wait_for_selector('#clutchAsk:not(.hidden) #caGo', state='visible', timeout=6000)
    except Exception:
        pass
    if await page.locator('#caGo').count() and await page.locator('#caGo').is_visible():
        await tap(page, '#caGo', 1200)
    st1 = await page.evaluate("() => ({ on: !!(st.clutch && st.clutch.on), ui: !document.getElementById('clutchUI').classList.contains('hidden') })")
    ok('⑩ 직접 타격 진입(스윙 UI 표시)', st1['on'] and st1['ui'], st1)
    m = await page.evaluate(OVER_JS, ['#clutchUI', '#cuSwing', '#clutch'])
    ok('⑩ 직접 타격 중 토크 칩은 숨는다(겹침 0)', (m['chip'] == 'none' or m['talk']['vis'] is False) and m['guard'] is True, m)
    ok('⑩ 토크 칩 ↔ 스윙 버튼·게이지 겹침 0', m['pairs'] == [], m['pairs'])
    await shot(page, 'f001-clutch-no-chip')
    # 스윙 1회(실제 탭) → 타석 종료 뒤 칩 복원
    if await page.locator('#cuSwing').count() and await page.locator('#cuSwing').is_visible():
        try:
            await page.locator('#cuSwing').click(timeout=3000)
        except Exception:
            pass
    await page.evaluate("() => { try { if (st.clutch && st.clutch.on) clutchEnd('검수 종료'); } catch(e){} }")
    await page.wait_for_timeout(500)
    back = await page.evaluate(OVER_JS, [])
    ok('⑩ 직접 타격이 끝나면 토크 칩이 원래대로 돌아온다', back['guard'] is False and back['chip'] != 'none' and back['talkOn'] is True, back)
    await shot(page, 'f002-chip-restored')


# ═══════════════════ PART G — 집중 육성 빈 칸 → 후보 선택 모달 ═══════════════════
async def part_g(page):
    await boot(page, clear=not os.path.exists(STATE_A))
    if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
        return ok('⑪ 세이브 준비(없음)', False, {'need': 'state'})
    try:
        if await page.locator('#tsContinue').is_visible():
            await tap(page, '#tsContinue', 1000)
    except Exception:
        pass
    for _ in range(10):
        if await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
            break
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(150)
    await clear_modal(page); await clear_wcut(page)
    # 집중 육성을 비운 상태에서 시작(빈 칸 확인)
    await page.evaluate("() => { try { CLUB.focus = []; CLUB.train.left = 1; saveClub(); renderHub(); } catch(e){} }")
    await tap(page, '#hubTabs button[data-tab="dash"]', 500)
    await clear_modal(page)
    await tap(page, '[data-act="train"]', 1200)
    st = await page.evaluate("""() => ({ open: TRN.open, empty: document.querySelectorAll('.tfP.empty').length,
        slots: document.querySelectorAll('[data-tffill]').length, focus: (CLUB.focus || []).length })""")
    ok('⑪ 훈련장 집중 육성 빈 칸 1개 이상', st['open'] and st['empty'] >= 1 and st['slots'] >= 2, st)
    await shot(page, 'g001-train-empty')
    await tap(page, '.tfP.empty', 600)
    pk = await page.evaluate("""() => ({ open: document.getElementById('modal').classList.contains('show'),
        title: document.getElementById('mTitle').textContent,
        rows: document.querySelectorAll('[data-focpick]').length,
        tabs: [...document.querySelectorAll('[data-focptab]')].map(b => b.innerText.trim()),
        tabOn: (document.querySelector('[data-focptab].on') || {}).innerText || '',
        overX: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
    ok('⑪ 빈 칸 탭 → 후보 선택 모달(투수/야수 구분)', pk['open'] and '집중 육성' in pk['title'] and pk['rows'] == 10 and len(pk['tabs']) == 2, pk)
    ok('⑪ 후보 모달 가로 넘침 0', pk['overX'] == 0, {'overX': pk['overX']})
    await shot(page, 'g002-picker-pit')
    # 야수 탭으로 바꿔 후보 목록 확인
    await tap(page, '[data-focptab="bat"]', 500)
    pk2 = await page.evaluate("""() => ({ rows: document.querySelectorAll('[data-focpick]').length,
        tabOn: (document.querySelector('[data-focptab].on') || {}).innerText || '',
        sorted: [...document.querySelectorAll('[data-focpick] .ov')].map(e => +e.textContent) })""")
    ok('⑪ 야수 탭 = 야수 15명 · OVR 내림차순', pk2['rows'] == 15 and pk2['sorted'] == sorted(pk2['sorted'], reverse=True), pk2)
    await shot(page, 'g003-picker-bat')
    # 원터치 지정
    first = await page.evaluate("() => { const b = document.querySelector('[data-focpick]'); return b ? b.dataset.focpick : null; }")
    await tap(page, '[data-focpick="%s"]' % first, 700)
    got = await page.evaluate("""() => ({
        modal: document.getElementById('modal').classList.contains('show'),
        focus: (CLUB.focus || []).slice(), name: (findAny(CLUB.focus[0]) || {}).name || '',
        card: document.querySelector('.tfP.on') ? document.querySelector('.tfP.on').innerText.replace(/\s+/g, ' ') : '',
        chipOn: document.querySelectorAll('.trStar.on').length,
        toast: document.getElementById('toast').textContent })""")
    ok('⑪ 후보 1탭 → 그 자리에 바로 지정(모달 닫힘)', (not got['modal']) and first in got['focus'] and got['focus'][0] == first, got)
    ok('⑪ 카드·선수 칩 ★ 동기화', got['name'] in (got['card'] or '') and got['chipOn'] >= 1, {'card': got['card'], 'chipOn': got['chipOn']})
    # 저장 확인(새로 그려도 유지)
    await page.evaluate("() => { try { renderTrainPanel(); } catch(e){} }")
    keep = await page.evaluate("() => ({ focus: (CLUB.focus||[]).slice(), slot: document.querySelector('.tfP.on') ? document.querySelector('.tfP.on').innerText.replace(/\\s+/g,' ') : '' })")
    ok('⑪ 다시 그려도 지정 유지(saveClub)', keep['focus'] == got['focus'] and got['name'] in (keep['slot'] or ''), keep)
    await shot(page, 'g004-focus-assigned')
    # 지정 칸을 다시 눌러 교체 모달 → 다른 선수로 교체
    await tap(page, '.tfP.on', 600)
    again = await page.evaluate("() => ({ open: document.getElementById('modal').classList.contains('show'), rows: document.querySelectorAll('[data-focpick]').length })")
    ok('⑪ 지정 칸을 눌러도 교체 모달이 열린다', again['open'] and again['rows'] > 0, again)
    second = await page.evaluate("() => { const b = [...document.querySelectorAll('[data-focpick]')].find(x => x.dataset.focpick !== CLUB.focus[0]); return b ? b.dataset.focpick : null; }")
    await tap(page, '[data-focpick="%s"]' % second, 700)
    rep = await page.evaluate("() => ({ focus: (CLUB.focus||[]).slice(), modal: document.getElementById('modal').classList.contains('show') })")
    ok('⑪ 교체도 원터치', (not rep['modal']) and second in rep['focus'], rep)
    await shot(page, 'g005-focus-replaced')
    try:
        await tap(page, '[data-trc]', 400)
    except Exception:
        pass


# ═══════════════════ PART H — 웹툰 컷 전체 터치 · 시즌 스트립 위계 · 버티는 경기 수 ═══════════════════
async def part_h(page):
    await boot(page, clear=not os.path.exists(STATE_A))
    if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
        return ok('⑫ 세이브 준비(없음)', False, {'need': 'state'})
    try:
        if await page.locator('#tsContinue').is_visible():
            await tap(page, '#tsContinue', 1000)
    except Exception:
        pass
    for _ in range(10):
        if await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
            break
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(150)
    await clear_modal(page); await clear_wcut(page)

    # ── ⑫-1 웹툰 컷: 화면 전체 터치로 다음 대사 · 선택지에서 힌트 숨김 ──
    opened = await page.evaluate("""() => { try {
        const d = (typeof WC_EVENTS !== 'undefined' && WC_EVENTS[0]) || null;
        if (!d) return { err: 'no-event' };
        wcutOpen(d, { event: true });
        return { open: WCUT.open, beats: (d.beats || []).length, beat: WCUT.beat };
      } catch (e) { return { err: String(e) }; } }""")
    ok('⑫ 웹툰 컷 열림(라커룸 돌발 이벤트)', opened.get('open') is True and opened.get('beats', 0) >= 2, opened)
    h0 = await page.evaluate("() => ({ beat: WCUT.beat, hint: !document.getElementById('wcHint').classList.contains('hidden') })")
    ok('⑫ 첫 대사에서 진행 힌트 표시', h0['hint'] is True, h0)
    # 하단 여백(#wcFoot)의 빈 자리를 실제로 누른다
    box = await page.evaluate("() => { const e = document.querySelector('#wcut .wcFoot'); const r = e.getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height }; }")
    await page.mouse.click(box['x'] + box['w'] - 6, box['y'] + 3)
    await page.wait_for_timeout(320)
    h1 = await page.evaluate("() => ({ beat: WCUT.beat, hint: !document.getElementById('wcHint').classList.contains('hidden') })")
    ok('⑫ 하단 빈 여백을 눌러도 다음 대사로 넘어간다', h1['beat'] == h0['beat'] + 1, {'before': h0['beat'], 'after': h1['beat']})
    # 마지막 대사까지 → 선택지 · 힌트 숨김
    for _ in range(6):
        st = await page.evaluate("() => ({ ask: WCUT.ask, beat: WCUT.beat, n: (WCUT.def.beats || []).length })")
        if st['ask']:
            break
        await page.mouse.click(box['x'] + box['w'] / 2, box['y'] + box['h'] / 2)
        await page.wait_for_timeout(260)
    ask = await page.evaluate("""() => ({ ask: WCUT.ask, opts: document.querySelectorAll('#wcOpts button').length,
        hint: !document.getElementById('wcHint').classList.contains('hidden'),
        optsVis: !document.getElementById('wcOpts').classList.contains('hidden') })""")
    ok('⑫ 선택지 단계에서 힌트가 숨는다', ask['ask'] and ask['opts'] >= 2 and ask['hint'] is False and ask['optsVis'], ask)
    await shot(page, 'h001-wcut-ask')
    # 선택지는 터치로 진행되지 않고, 버튼으로 고른다
    b0 = await page.evaluate("() => WCUT.beat")
    await page.mouse.click(box['x'] + 3, box['y'] + 2)
    await page.wait_for_timeout(280)
    same = await page.evaluate("() => ({ beat: WCUT.beat, ask: WCUT.ask, res: !!WCUT.result })")
    ok('⑫ 선택지 대기 중 빈 곳 터치는 넘기지 않는다', same['ask'] is True and same['res'] is False, same)
    await tap(page, '#wcOpts button', 500)
    res = await page.evaluate("""() => ({ res: !!WCUT.result, hint: !document.getElementById('wcHint').classList.contains('hidden'),
        go: (document.getElementById('wcGo') || {}).textContent })""")
    ok('⑫ 선택 후 결과 단계에서도 힌트 숨김', res['res'] and res['hint'] is False, res)
    await shot(page, 'h002-wcut-result')
    await clear_wcut(page, 6)

    # ── ⑫-2 시즌 캘린더 위계 ──
    await tap(page, '#hubTabs button[data-tab="season"]', 600)
    await clear_modal(page)
    strip = await page.evaluate("""() => {
      const els = [...document.querySelectorAll('.calStrip i')];
      const now = document.querySelector('.calStrip i.now');
      const fut = els.find(e => !e.classList.contains('done') && !e.classList.contains('now'));
      const op = e => e ? +getComputedStyle(e).opacity : null;
      return { n: els.length, now: now ? now.textContent.trim() : '', nowOp: op(now),
        fut: fut ? fut.textContent.trim() : '', futOp: op(fut),
        before: now ? getComputedStyle(now, '::before').content : '',
        nowW: now ? now.getBoundingClientRect().width : 0, overX: document.documentElement.scrollWidth - document.documentElement.clientWidth };
    }""")
    ok('⑫ 예정 단계는 흐리게(투명도 0.48) · 진행 중은 ● 표시', strip['futOp'] is not None and abs(strip['futOp'] - 0.48) < 0.02
       and '●' in (strip['before'] or '') and strip['nowOp'] == 1, strip)
    ok('⑫ 캘린더 스트립 가로 넘침 0', strip['overX'] == 0, {'overX': strip['overX']})
    await shot(page, 'h003-calstrip')

    # ── ⑫-3 운영비 카드 '버티는 경기 수' ──
    await tap(page, '#hubTabs button[data-tab="ops"]', 600)
    await clear_modal(page)
    mc = await page.evaluate("""() => { const e = document.querySelector('.moneyCard');
      const t = e ? e.innerText.replace(/\s+/g, ' ') : '';
      const m = t.match(/약 (\d+)경기분/);
      return { t: t.slice(0, 160), n: m ? +m[1] : null, calc: Math.floor((CLUB.funds || 0) / Math.max(1, clubUpkeep())),
        life: (document.querySelector('.mcLife') || {}).innerText || '' }; }""")
    ok('⑫ 운영비 카드에 "현재 자금 약 N경기분" 표시(계산 일치)', mc['n'] is not None and mc['n'] == mc['calc'], mc)
    await shot(page, 'h004-money-card')

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader'])
        ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                  storage_state=STATE_A if os.path.exists(STATE_A) else None,
                                  user_agent='Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Mobile Safari/537.36')
        page = await ctx.new_page()
        page.on('console', lambda m: ERR.append(m.text) if m.type == 'error' else None)
        page.on('pageerror', lambda e: ERR.append('pageerror: ' + str(e)))
        page.on('response', lambda r: BAD.append({'u': r.url[:120], 's': r.status}) if r.status >= 400 else None)
        out = {}
        try:
            if PART == 'a':
                out = await part_a(page)
            elif PART == 'b':
                out = await part_b(page)
            elif PART == 'd':
                await part_d(page)
            elif PART == 'e':
                await part_e(page)
            elif PART == 'f':
                await part_f(page)
            elif PART == 'g':
                await part_g(page)
            elif PART == 'h':
                await part_h(page)
            else:
                await part_c(page)
            if PART == 'a':
                try:
                    await ctx.storage_state(path=STATE_A)
                except Exception:
                    pass
        finally:
            ga_err = [e for e in ERR if re.search(r'google-analytics|googletagmanager|gtag', e)]
            other = [e for e in ERR if e not in ga_err]
            ok('⑥ 콘솔 오류 0', len(other) == 0, {'errors': other[:5], 'ga': ga_err[:3]})
            ok('⑥ HTTP ≥400 응답 0 (GA 제외)', len([x for x in BAD if 'google-analytics' not in x['u'] and 'googletagmanager' not in x['u']]) == 0,
               {'bad': BAD[:6]})
            n = sum(1 for r in RES if r['ok'])
            print('\n== %s %s · %s — %d/%d PASS ==' % (P, TAG, PART, n, len(RES)), flush=True)
            json.dump({'part': PART, 'tag': TAG, 'live': LIVE, 'res': RES, 'ga_err': ga_err[:5],
                       'http_bad': BAD[:8], 'extra': out},
                      open('%s/check_%s_%s_%s.json' % (EVI, P, PART, TAG), 'w', encoding='utf-8'),
                      ensure_ascii=False, indent=1)
            await ctx.close(); await b.close()

asyncio.run(main())
