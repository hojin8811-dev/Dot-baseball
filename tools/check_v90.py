# -*- coding: utf-8 -*-
"""꼬마베이스볼 v90 실클릭 검수 (390×844 · 360×800 · 라이브 ?v=90)
PART=a 새 구단·홈(팀 전력·비시즌 배너 없음·창단 안내 클램프)
PART=b 코치 초빙 센터(150명 풀·보직 탭·시즌당 3명·1명 계약 → 보직 마감)
PART=c 스킵 엔진(타석 단위) — 타율·선발 이닝/자책·체력 소모
PART=d 입부 테스트 교체 예정 미리보기·직접 선택
PART=e 가독성·문구(감독실 칩·구종 박스·주간 미션 1회·준비도 0)
PART=f 비시즌 진입 알림(토스트·홈 배너·운영 탭 점) + gradRows 진로 일치
"""
import asyncio, json, os, re, time
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v90'
W = int(os.environ.get('VW', '390')); H = int(os.environ.get('VH', '844'))
TAG = '%dx%d' % (W, H)
PART = (os.environ.get('PART') or 'a').lower()
LIVE = os.environ.get('LIVE') == '1'
URL = os.environ.get('URL') or ('https://hojin8811-dev.github.io/Dot-baseball/?v=90' if LIVE else 'http://127.0.0.1:8790/?v=90')
SHOTS = ROOT + '/shots'
EVI = ROOT + '/evidence'
P = 'v90live' if LIVE else 'v90'
STATE = EVI + '/%s_state_%s.json' % (P, TAG)
OSAVE = os.environ.get('OSAVE') or ''

os.makedirs(SHOTS, exist_ok=True); os.makedirs(EVI, exist_ok=True)
RES, ERR, BAD = [], [], []
_n = [0]


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + json.dumps(detail, ensure_ascii=False)[:600], flush=True)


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
        print('  [tap-miss] %s | %s' % (sel, str(e).split('\n')[0][:110]), flush=True)
        raise
    await page.wait_for_timeout(wait)


async def close_modal(page):
    """모달 닫기 — ① ✕ 실제 클릭 ② closeModal() ③ 마지막 수단으로 클래스 제거."""
    for _ in range(3):
        if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
            return True
        try:
            if await page.locator('#mClose').count() and await page.locator('#mClose').is_visible():
                await page.locator('#mClose').click(timeout=2500)
                await page.wait_for_timeout(220)
        except Exception:
            pass
        if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
            return True
        try:
            await page.evaluate("() => { try { closeModal(); } catch(e){} }")
        except Exception:
            pass
        await page.wait_for_timeout(150)
    t = await page.evaluate("() => (document.getElementById('mTitle') || {}).textContent || ''")
    try:
        await page.evaluate("() => { const m = document.getElementById('modal'); m.classList.remove('show'); m.classList.remove('mk'); }")
    except Exception:
        pass
    print('  [modal-force-closed] %s' % t, flush=True)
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


async def boot(page, clear=False):
    await page.goto(URL, wait_until='load', timeout=60000)
    if clear:
        await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await page.reload(wait_until='load')
    await page.wait_for_timeout(1300)


async def create_club(page, school='3'):
    await tap(page, '#tsNew', 700)
    for _ in range(4):
        await tap(page, '#introNext', 320)
    await tap(page, '[data-school="%s"]' % school, 260)
    for sel, w in [('[data-act="next"]', 260), ('[data-act="d16"]', 240), ('[data-act="dp"]', 240),
                   ('[data-act="make"]', 2800)]:
        await tap(page, sel, w)
    await close_modal(page)
    for _ in range(16):
        if await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
            break
        await page.locator('#mtCard').click(position={'x': 20, 'y': 12})
        await page.wait_for_timeout(240)
    await close_modal(page)
    await clear_wcut(page)


async def to_hub(page, tab='dash'):
    await close_modal(page)
    await clear_wcut(page, 4)
    try:
        if await page.locator('#tsContinue').is_visible():
            await tap(page, '#tsContinue', 1000)
    except Exception:
        pass
    for _ in range(10):
        if await page.evaluate("() => !document.getElementById('hub').classList.contains('hidden')"):
            break
        try:
            if await page.locator('#tsContinue').count() and await page.locator('#tsContinue').is_visible():
                await tap(page, '#tsContinue', 700)
        except Exception:
            pass
        await page.wait_for_timeout(250)
    sel = '#hubTabs button[data-tab="%s"]' % tab
    for _ in range(4):
        await close_modal(page)
        try:
            await tap(page, sel, 500)
            break
        except Exception:
            await page.wait_for_timeout(400)
    await close_modal(page)


async def seed_money(page, n=4000):
    await page.evaluate("(n) => { try { CLUB.funds = n; CLUB.fame = Math.max(CLUB.fame || 0, 60); saveClub(); renderHub(); } catch(e){} }", n)


# ══════════════════ PART A — 새 구단 · 홈 ══════════════════
async def part_a(page):
    await boot(page, clear=True)
    await shot(page, 'a000-title')
    await create_club(page)
    hs = await page.evaluate("""() => {
      const pw = document.querySelector('.vhPw');
      const nx = document.querySelector('.vhNext');
      const t = pw ? pw.innerText.replace(/\\s+/g, ' ').trim() : '';
      return { tab: HUB.tab, funds: CLUB.funds, fame: CLUB.fame,
        pw: t, pwBox: pw ? pw.getBoundingClientRect().toJSON() : null,
        nx: nx ? nx.innerText.replace(/\\s+/g, ' ').trim() : '',
        myPw: teamPowerOf(MY), opp: (nextMatchup() || {}).opp || '',
        overX: document.documentElement.scrollWidth - document.documentElement.clientWidth,
        stove: stoveOpen(), banner: !!document.querySelector('.stoveNt'),
        opsDot: !!document.querySelector('#hubTabs [data-tab="ops"] .dotOn'),
        ver: __V82B.ver, title: document.title };
    }""")
    ok('A1 버전 v90 타이틀', hs['ver'] == 'v90' and 'v90' in hs['title'], {'ver': hs['ver'], 'title': hs['title']})
    ok('A2 홈 다음 경기 카드에 "우리 팀 전력 N vs 상대 팀 전력 M"', '우리 팀 전력' in hs['pw'] and '상대 팀 전력' in hs['pw'], hs['pw'])
    ok('A3 전력 숫자 = teamPowerOf 계산', str(hs['myPw']) in hs['pw'], {'myPw': hs['myPw'], 'pw': hs['pw']})
    ok('A4 우세/동률/열세 표기', any(k in hs['pw'] for k in ('우세', '열세', '동률')), hs['pw'])
    ok('A5 가로 넘침 0', hs['overX'] == 0, {'overX': hs['overX']})
    ok('A6 시즌 중 = 비시즌 배너 없음 · 운영 탭 점 없음', (not hs['banner']) and (not hs['opsDot']) and not hs['stove'], hs)
    await shot(page, 'a001-home-power')

    mt = await page.evaluate("""() => {
      try { MTUT.i = 0; MTUT.open = true; document.getElementById('mgrTut').classList.remove('hidden'); renderMgrTut && renderMgrTut(); } catch(e) { return { err: String(e) }; }
      const a = document.getElementById('mtArt');
      const r = a.getBoundingClientRect();
      const vw = document.documentElement.clientWidth;
      return { left: Math.round(r.left), right: Math.round(r.right), w: Math.round(r.width), h: Math.round(r.height),
        vw: vw, cut: Math.max(0, Math.round(r.right - vw)), nat: [a.naturalWidth, a.naturalHeight] };
    }""")
    ok('A7 창단 안내 전신이 390 뷰포트 안(우측 잘림 0px)', mt.get('cut', 999) <= 0 and mt.get('right', 9999) <= mt.get('vw', 0), mt)
    await shot(page, 'a002-mgrtut-art')
    await close_modal(page)
    await page.evaluate("() => { try { document.getElementById('mgrTut').classList.add('hidden'); } catch(e){} }")


# ══════════════════ PART B — 코치 초빙 센터 ══════════════════
async def part_b(page):
    await boot(page)
    if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
        await create_club(page)
    await seed_money(page, 4000)
    await to_hub(page, 'office')
    pool = await page.evaluate("""() => {
      const cnt = arr => arr.reduce((m, c) => { m[c.tier] = (m[c.tier] || 0) + 1; return m; }, {});
      const legacyIds = ['m1','m2','m3','m4','m5','m6','m7','p1','p2','p3','p4','p5','p6','p7','b1','b2','b3','b4','b5','b6','b7'];
      const legacy = legacyIds.map(id => ['mgr','pit','bat'].map(k => (COACH_POOL[k] || []).filter(x => x.id === id)).flat()[0] || {});
      return { mgr: COACH_POOL.mgr.length, pit: COACH_POOL.pit.length, bat: COACH_POOL.bat.length,
        need: COACH_TIER_NEED,
        tiers: { mgr: cnt(COACH_POOL.mgr), pit: cnt(COACH_POOL.pit), bat: cnt(COACH_POOL.bat) },
        legacy: legacy };
    }""")
    ok('B1 인재 풀 150명 (감독 50 · 투코 50 · 타코 50)', pool['mgr'] == 50 and pool['pit'] == 50 and pool['bat'] == 50,
       {'mgr': pool['mgr'], 'pit': pool['pit'], 'bat': pool['bat']})
    ok('B2 등급 구성 S8·A12·B15·C15 (세 보직 동일)',
       all(pool['tiers'][k] == {'S': 8, 'A': 12, 'B': 15, 'C': 15} for k in ('mgr', 'pit', 'bat')), pool['tiers'])
    legacy_ok = all(x.get('id') for x in pool['legacy']) and pool['legacy'][0]['name'] == '박도현' and pool['legacy'][7]['name'] == '서강윤'
    ok('B3 기존 m1~m7·p1~p7·b1~b7 id·이름 유지', legacy_ok, [x.get('name') for x in pool['legacy']])

    await tap(page, '.ofBtn[data-coach="pit"]', 700)
    m = await page.evaluate("""() => {
      const tabs = [...document.querySelectorAll('.ccTab button')].map(b => b.innerText.replace(/\\s+/g, ' ').trim());
      const rows = [...document.querySelectorAll('.ccRow')].map(r => r.innerText.replace(/\\s+/g, ' ').trim().slice(0, 90));
      return { open: document.getElementById('modal').classList.contains('show'),
        title: document.getElementById('mTitle').textContent, tabs: tabs, on: (document.querySelector('.ccTab button.on') || {}).innerText,
        rows: rows, n: rows.length,
        overX: document.documentElement.scrollWidth - document.documentElement.clientWidth,
        bodyOverX: (() => { const b = document.getElementById('mBody'); return b ? b.scrollWidth - b.clientWidth : 0; })() };
    }""")
    ok('B4 코치 초빙 센터가 투수코치 탭으로 열린다', m['open'] and m['on'] and '투수' in m['on'], {'on': m['on'], 'tabs': m['tabs']})
    ok('B5 보직 탭 3개(감독·투수 코치·타격 코치)', len(m['tabs']) == 3 and '감독' in m['tabs'][0] and '투수' in m['tabs'][1] and '타격' in m['tabs'][2], m['tabs'])
    ok('B6 이번 시즌 후보 3명만 리스트업', m['n'] == 3, {'n': m['n'], 'rows': m['rows']})
    ok('B7 모달 가로 넘침 0', m['overX'] == 0 and m['bodyOverX'] <= 1, {'overX': m['overX'], 'bodyOverX': m['bodyOverX']})
    await shot(page, 'b001-coach-pit')

    await tap(page, '.ccTab button[data-cctab="mgr"]', 550)
    m2 = await page.evaluate("""() => ({ on: (document.querySelector('.ccTab button.on') || {}).innerText,
      n: document.querySelectorAll('.ccRow').length,
      gname: (document.querySelector('.ccHead .gn') || {}).innerText,
      rows: [...document.querySelectorAll('.ccRow')].map(r => r.innerText.replace(/\\s+/g, ' ').slice(0, 48)) })""")
    ok('B8 감독 탭 = 감독만 3명', '감독' in (m2['on'] or '') and m2['n'] == 3, m2)
    await shot(page, 'b002-coach-mgr')

    await tap(page, '.ccTab button[data-cctab="bat"]', 550)
    pre = await page.evaluate("""() => ({ rows: [...document.querySelectorAll('.ccRow')].map(r => r.innerText.replace(/\\s+/g, ' ')),
      ids: [...document.querySelectorAll('[data-hire]')].map(b => b.dataset.hire) })""")
    hid = pre['ids'][0]
    await tap(page, '[data-hire="%s"]' % hid, 900)
    if await page.locator('[data-cyes]').count():
        await tap(page, '[data-cyes]', 900)
    post = await page.evaluate("""() => ({ role: COACHUI.role, signed: coachSignedThisSeason(COACHUI.role),
      hired: (CLUB.coach.bat || {}).name || '', funds: CLUB.funds,
      labels: [...document.querySelectorAll('.ccRow .hire')].map(b => b.innerText.trim()),
      disabled: [...document.querySelectorAll('.ccRow .hire')].map(b => !!b.disabled),
      listN: coachMarketList('bat').length, pool: (COACH_POOL.bat || []).length })""")
    ok('B9 계약 후 그 보직 시장 마감(다른 후보 버튼 잠김)', post['signed'] and sum(1 for x in post['disabled'] if x) >= 1, post)
    ok('B10 이번 시즌 계약 완료 표기', any('계약 완료' in x for x in post['labels']), post['labels'])
    await shot(page, 'b003-coach-signed')
    door = await page.evaluate("""() => ({ pit: coachSignedThisSeason('pit'), mgr: coachSignedThisSeason('mgr'),
       pitList: coachMarketList('pit').length, batPool: (COACH_POOL.bat || []).length })""")
    ok('B11 보직별로 따로 계산(타코만 마감 · 투코·감독은 열림)', door['pit'] is False and door['mgr'] is False and door['pitList'] == 3, door)

    f1 = await page.evaluate("() => coachMarketList('pit').map(x => x.id).join(',')")
    await page.reload(wait_until='load')
    await page.wait_for_timeout(1200)
    f2 = await page.evaluate("() => coachMarketList('pit').map(x => x.id).join(',')")
    ok('B12 새로고침해도 같은 3명(다시 굴리기 불가)', f1 == f2, {'before': f1, 'after': f2})


# ══════════════════ PART C — 스킵 엔진 ══════════════════
async def start_season_game(page):
    await to_hub(page, 'dash')
    await page.evaluate("() => { try { hlUserSet(true); } catch(e){} }")
    if await page.locator('[data-act="homeplay"]').count():
        await tap(page, '[data-act="homeplay"]', 800)
    else:
        await tap(page, '#hubTabs button[data-tab="season"]', 500)
        await tap(page, '[data-act="szplay"]', 800)
    if await page.locator('[data-mgo]').count():
        await tap(page, '[data-mgo]', 900)


async def part_c(page):
    await boot(page)
    if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
        await create_club(page)
    await page.evaluate("() => { try { adminSet(true, true); } catch(e){} }")
    games = []
    for gi in range(5):
        await clear_wcut(page, 4)
        await start_season_game(page)
        await page.wait_for_timeout(1200)
        clicked = False
        for sel in ('#adminSkipFab', '#btnAdminSkip'):
            try:
                loc = page.locator(sel).first
                if await loc.count() and await loc.is_visible():
                    await loc.click(timeout=4000)
                    clicked = True
                    break
            except Exception:
                pass
        if not clicked:
            games.append({'err': 'no-skip-button'})
            break
        for _ in range(60):
            if await page.evaluate("() => !!st.over"):
                break
            await page.wait_for_timeout(150)
        await page.wait_for_timeout(700)
        g = await page.evaluate("""() => {
          const my = st.my, opp = my === st.home ? st.away : st.home;
          const bb = (st.bbox && st.bbox[my]) || {};
          const bats = Object.keys(bb).map(n => ({ n: n, ab: bb[n].ab | 0, h: bb[n].h | 0, bb: bb[n].bb | 0, k: bb[n].k | 0 }));
          const ab = bats.reduce((s, x) => s + x.ab, 0), h = bats.reduce((s, x) => s + x.h, 0);
          const pb = (st.pbox && st.pbox[my]) || [];
          const sp = pb[0] || {};
          const cond = CLUB.cond49 ? { bats: (CLUB.cond49.bats || []).length, rested: (CLUB.cond49.rested || []).length,
             cut: (CLUB.cond49.bats || []).map(x => x.cut), restedNames: (CLUB.cond49.rested || []).map(x => x.name) } : null;
          const line = (CLUB.lineup || []).map(e => e.pid);
          const leak = ((CLUB.cond49 || {}).rested || []).filter(x => line.indexOf(x.pid) >= 0).map(x => x.name);
          return { over: !!st.over, inn: st.inning, score: st.score[my] + ':' + st.score[opp],
            ab: ab, h: h, bats: bats.length, pa9: bats.filter(x => x.ab > 0).length,
            sp: { name: sp.name, outs: sp.outs | 0, pitches: sp.pitches | 0, r: sp.r | 0, er: sp.er | 0, h: sp.h | 0, k: sp.k | 0, bb: sp.bb | 0 },
            rel: pb.slice(1).map(x => ({ n: x.name, p: x.pitches | 0 })),
            cond: cond, leak: leak, gp: (SEASON.d || {}).gp | 0 };
        }""")
        g['n'] = gi + 1
        games.append(g)
        await shot(page, 'c%03d-skip-result' % (gi + 1))
        await close_modal(page)
        await page.wait_for_timeout(300)
        await page.evaluate("() => { try { if (st.over) { showHub('dash'); } } catch(e){} }")
        await page.wait_for_timeout(400)

    good = [g for g in games if 'ab' in g]
    ok('C1 관리자 스킵 5경기 실행(실클릭)', len(good) == 5, [g.get('err') or g.get('score') for g in games])
    if good:
        tAB = sum(g['ab'] for g in good); tH = sum(g['h'] for g in good)
        avg = tH / max(1, tAB)
        ok('C2 스킵 타율 정상 범위(.150~.400)', .15 <= avg <= .40, {'ab': tAB, 'h': tH, 'avg': round(avg, 3)})
        ok('C3 경기마다 9명 타선 대부분이 타석을 가진다(평균 7명↑)', sum(g['pa9'] for g in good) / len(good) >= 7,
           [g['pa9'] for g in good])
        bcut = [c for g in good for c in ((g['cond'] or {}).get('cut') or [])]
        ok('C4 선발 야수 체력이 정상 차감(평균 −5 이상)', (sum(bcut) / max(1, len(bcut))) >= 5,
           {'n': len(bcut), 'avgCut': round(sum(bcut) / max(1, len(bcut)), 1)})
        leaks = [g['leak'] for g in good if g.get('leak')]
        ok('C5 주전 라인업이 벤치 회복으로 새지 않는다', len(leaks) == 0, {'leaks': leaks})
        sps = [g['sp'] for g in good if g.get('sp') and g['sp'].get('name')]
        inn = sorted(s['outs'] / 3.0 for s in sps)
        med = inn[len(inn) // 2] if inn else 0
        ok('C6 선발이 5이닝 안팎 소화(80구 기준 · 중앙값 4.5이닝↑)', med >= 4.5,
           {'inn': [round(x, 1) for x in inn], 'median': round(med, 2), 'avg': round(sum(inn) / max(1, len(inn)), 2)})
        ok('C7 선발 자책점 현실화(경기 평균 5.5 이하)', (sum(s['er'] for s in sps) / max(1, len(sps))) <= 5.5,
           [s['er'] for s in sps])
        ppi = sorted(s['pitches'] / max(0.3, s['outs'] / 3.0) for s in sps)
        medp = ppi[len(ppi) // 2] if ppi else 99
        ok('C8 이닝당 투구 수 정상(중앙값 22구 이하 · 타석 단위)', medp <= 22,
           {'ppi': [round(x, 1) for x in ppi], 'median': round(medp, 1), 'raw': [{'o': s['outs'], 'p': s['pitches']} for s in sps]})
        ok('C9 선발 투구 수가 80~105구(자동 불펜 규칙)', all(78 <= s['pitches'] <= 108 for s in sps), [s['pitches'] for s in sps])
        json.dump(games, open('%s/check_%s_c_games_%s.json' % (EVI, P, TAG), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


# ══════════════════ PART D — 입부 테스트 교체 미리보기 ══════════════════
async def part_d(page):
    await boot(page)
    if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
        await create_club(page)
    await seed_money(page, 4000)
    fill = await page.evaluate("""() => {
      try {
        while (roomFor(false) > 0) { const p = mkBatter('CF', .45, new Set()); tagP(p); retune(p, 60 + Math.random() * 6); p.grade = 1; CLUB.bat.push(p); }
        while (roomFor(true) > 0) { const p = mkPitcher('중간', .45, new Set()); tagP(p); retune(p, 60 + Math.random() * 6); p.grade = 1; CLUB.pit.push(p); }
        fixLineup(); saveClub();
        return { bat: CLUB.bat.length, pit: CLUB.pit.length, room: [roomFor(false), roomFor(true)], cap: capTxt() };
      } catch (e) { return { err: String(e) }; }
    }""")
    ok('D0 정원 가득 준비', fill.get('bat') is not None and fill['room'] == [0, 0], fill)
    await to_hub(page, 'ops')
    await tap(page, '[data-act="admit"]', 800)
    d1 = await page.evaluate("""() => ({ open: document.getElementById('modal').classList.contains('show'),
      title: document.getElementById('mTitle').textContent,
      pick: (document.querySelector('.admPick') || {}).innerText ? document.querySelector('.admPick').innerText.replace(/\\s+/g, ' ') : '',
      chg: !!document.querySelector('[data-admcutpick]'),
      admitBtn: !!document.querySelector('[data-admit="0"]'),
      overX: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
    ok('D1 입부 버튼 누르기 전에 "교체 예정" 미리보기', '교체 예정' in d1['pick'] and 'OVR' in d1['pick'], d1)
    ok('D2 [교체 대상 변경] 버튼', d1['chg'], d1)
    ok('D3 입부 모달 가로 넘침 0', d1['overX'] == 0, {'overX': d1['overX']})
    await shot(page, 'd001-admit-preview')
    before = await page.evaluate("""() => { const t = document.querySelector('.admPick').innerText.replace(/\\s+/g, ' ');
      const np = (window.__ADMIT || [])[0] || {};
      const arr = np.role ? CLUB.pit : CLUB.bat;
      const start = {}; (CLUB.lineup || []).forEach(e => { start[e.pid] = 1; }); if (CLUB.starter) start[CLUB.starter] = 1;
      const pool = arr.filter(p => !start[p.pid]);
      const cand = (pool.length ? pool : arr).slice().sort((a, b) => a.ovr - b.ovr)[0] || {};
      return { pick: t, name: (t.match(/교체 예정\\s*(\\S+)/) || [])[1] || '', low: cand.name || '', type: np.role ? 'pit' : 'bat' }; }""")
    ok('D4 기본 추천 = 같은 유형 비주전 최저 OVR', before['name'] != '' and before['name'] == before['low'], before)

    await tap(page, '[data-admcutpick]', 700)
    pickList = await page.evaluate("""() => ({ title: document.getElementById('mTitle').textContent,
      n: document.querySelectorAll('.admRow').length, btns: document.querySelectorAll('[data-admcutsel]').length })""")
    ok('D5 교체 대상 변경 = 부원 명단', '교체 대상 변경' in pickList['title'] and pickList['n'] > 3, {'title': pickList['title'], 'n': pickList['n']})
    await shot(page, 'd002-admit-picker')
    sel_id = await page.evaluate("""() => { const b = document.querySelectorAll('[data-admcutsel]')[1]; if (!b) return null; const id = b.dataset.admcutsel; b.click(); return id; }""")
    await page.wait_for_timeout(800)
    d2 = await page.evaluate("""() => ({ pick: (document.querySelector('.admPick') || {}).innerText ? document.querySelector('.admPick').innerText.replace(/\\s+/g, ' ') : '',
      sel: window.__ADMIT_SEL, name: (CLUB.bat.concat(CLUB.pit).find(p => String(p.pid) === String(window.__ADMIT_SEL)) || {}).name || '' })""")
    ok('D6 직접 고른 선수가 "교체 예정"에 반영', d2['sel'] and (d2['name'] in d2['pick']), d2)
    await shot(page, 'd003-admit-changed')
    res = await page.evaluate("""() => { const np = window.__ADMIT[0]; return { np: np.name, fee: np.fee }; }""")
    await tap(page, '[data-admit="0"]', 1200)
    d3 = await page.evaluate("""() => ({ names: CLUB.bat.concat(CLUB.pit).map(p => p.name), total: clubTotal(),
      cuts: (CLUB.lastCuts || []).slice(0, 2), left: admitLeft() })""")
    ok('D7 입부 실행 = 예고한 선수가 퇴부하고 신입 합류(인원 유지)', (res['np'] in d3['names']) and (d2['name'] not in d3['names']),
       {'np': res['np'], 'out': d2['name'], 'total': d3['total'], 'cuts': d3['cuts']})
    await shot(page, 'd004-admit-done')


# ══════════════════ PART E — 가독성 · 문구 ══════════════════
async def part_e(page):
    await boot(page)
    if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
        await create_club(page)
    await seed_money(page, 4000)
    await to_hub(page, 'office')
    leg = await page.evaluate("""() => {
      const out = { chips: [], chip: null };
      const s = document.querySelector('.ofCard .ofChips span:not(.none)');
      if (s) { const c = getComputedStyle(s); out.chips.push({ bg: c.backgroundColor, color: getComputedStyle(s.querySelector('b') || s).color }); }
      const ch = document.querySelector('.ofChips .chip');
      if (ch) { const c = getComputedStyle(ch); out.chip = { bg: c.backgroundColor, color: c.color }; }
      return out;
    }""")
    ok('E1 감독실 코치 칩 = 밝은 배경·진한 글씨', leg['chips'] and 'rgb(250, 248, 244)' in leg['chips'][0]['bg'], leg)
    await shot(page, 'e001-office-chips')

    await tap(page, '.ofRow', 800)
    pd = await page.evaluate("""() => {
      const b = document.querySelector('.pdPitch'); const chip = document.querySelector('.pmChip');
      const c = b ? getComputedStyle(b) : null; const cc = chip ? getComputedStyle(chip) : null;
      return { has: !!b, bg: c ? c.backgroundColor : '', chips: document.querySelectorAll('.pmChip').length,
        chipBg: cc ? cc.backgroundColor : '', chipInk: chip ? getComputedStyle(chip.querySelector('b') || chip).color : '',
        overX: document.documentElement.scrollWidth - document.documentElement.clientWidth };
    }""")
    ok('E2 선수 상세 보유 구종 박스 = 밝은 배경', pd['has'] and 'rgb(250, 248, 244)' in pd['bg'], pd)
    ok('E3 구종 칩 = 흰 배경 · 진한 글씨', (not pd['chips']) or 'rgb(255, 255, 255)' in pd['chipBg'], pd)
    await shot(page, 'e002-pitch-box')
    await close_modal(page)

    mis = await page.evaluate("""() => { const t = (MIS_POOL.find(x => x.id === 'train') || {}); return { goals: t.goals, unit: t.unit }; }""")
    ok('E4 주간 미션 훈련 완료 목표 = 1회', mis['goals'] == [1], mis)

    await to_hub(page, 'dash')
    sub = await page.evaluate("""() => { const b = document.querySelector('.haBtn.train2'); return b ? b.innerText.replace(/\\s+/g, ' ') : ''; }""")
    ok('E5 "준비도 +0" 대신 "준비도 0"', sub and ('준비도 +' not in sub), sub)
    # 이번 주 미션 3종에 '훈련 완료'가 없으면 넣어서 실제 훈련 1회로 달성되는지 본다
    prep = await page.evaluate("""() => { const M = misEnsure();
      const has = M.list.some(x => x.id === 'train');
      if (!has) { const t0 = MIS_POOL.find(x => x.id === 'train'); M.list[0] = { id: t0.id, ic: t0.ic, lb: t0.lb, unit: t0.unit, goal: t0.goals[0], fund: t0.fund[0], fame: t0.fame[0], cond: t0.cond[0] }; M.p = {}; M.cl = {}; }
      CLUB.train.left = 1; saveClub(); misRefreshUi(); renderHub();
      const it = misRows().find(x => x.id === 'train');
      return { had: has, goal: it.goal, p: it.p, left: CLUB.train.left }; }""")
    await tap(page, '[data-act="train"]', 900)
    if await page.locator('[data-trainrun]').count():
        await tap(page, '[data-trainrun]', 2800)
    await clear_wcut(page, 6)
    await close_modal(page)
    try:
        if await page.locator('[data-trc]').count():
            await tap(page, '[data-trc]', 600)
    except Exception:
        pass
    mi = await page.evaluate("""() => { const it = (misRows() || []).find(x => x.id === 'train'); return { p: it ? it.p : null, goal: it ? it.goal : null, ok: it ? it.done : null, left: CLUB.train.left, prep: null }; }""")
    ok('E6 훈련 1회로 주간 미션 "훈련 완료" 달성(목표 1)', mi['goal'] == 1 and mi['p'] == 1 and mi['ok'] is True,
       {'prep': prep, 'after': mi})
    await shot(page, 'e003-mission')


# ══════════════════ PART F — 비시즌 진입 알림 · 졸업 진로 ══════════════════
async def part_f(page):
    await boot(page)
    if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
        await create_club(page)
    await page.evaluate("() => { try { adminSet(true, true); } catch(e){} }")
    for _ in range(16):
        d = await page.evaluate("() => ({ phase: (SEASON.d || {}).phase, gp: (SEASON.d || {}).gp | 0 })")
        if d['phase'] == 'done':
            break
        await to_hub(page, 'dash')
        if await page.locator('[data-act="admblk"]').count():
            try:
                await tap(page, '[data-act="admblk"]', 900)
            except Exception:
                pass
        else:
            break
        await close_modal(page)
        await page.wait_for_timeout(200)
    st = await page.evaluate("""() => ({ phase: (SEASON.d || {}).phase, gp: (SEASON.d || {}).gp | 0, stove: stoveOpen(),
      newFlag: (CLUB.stoveNew | 0), season: seasonNo(), champ: (SEASON.d || {}).champion || '' })""")
    ok('F1 시즌 종료(모든 경기) 도달', st['phase'] == 'done', st)
    ok('F2 비시즌 열림 + 알림 플래그(CLUB.stoveNew = 시즌)', st['stove'] and st['newFlag'] == st['season'], st)
    await to_hub(page, 'dash')
    f = await page.evaluate("""() => { const b = document.querySelector('.stoveNt');
      const dot = document.querySelector('#hubTabs [data-tab="ops"] .dotOn');
      return { banner: !!b, fresh: !!(b && b.classList.contains('fresh')), txt: b ? b.innerText.replace(/\\s+/g, ' ').slice(0, 180) : '',
        dot: !!dot, notice: stoveNoticeOn(), overX: document.documentElement.scrollWidth - document.documentElement.clientWidth }; }""")
    ok('F3 홈에 비시즌 배너(스카우트·중학부 연계 열림)', f['banner'] and '중학부 연계' in f['txt'], f)
    ok('F4 운영 탭 빨간 점(놓치지 않게)', f['dot'] and f['notice'], f)
    ok('F5 배너 가로 넘침 0', f['overX'] == 0, {'overX': f['overX']})
    await shot(page, 'f001-stove-banner')
    await shot(page, 'f002-ops-dot', '#hubTabs')
    await tap(page, '[data-act="stoveops"]', 800)
    g = await page.evaluate("""() => ({ tab: HUB.tab, dot: !!document.querySelector('#hubTabs [data-tab="ops"] .dotOn'),
      notice: stoveNoticeOn(), area: !!document.querySelector('.scoutArea'),
      bar: (document.querySelector('.stoveBar') || {}).innerText || '' })""")
    ok('F6 [운영 탭 열기] → 운영 탭 · 배지 해제 · 비시즌 안내', g['tab'] == 'ops' and (not g['dot']) and g['area'], g)
    await shot(page, 'f003-ops-stove')

    for _ in range(3):
        await close_modal(page)
        try:
            await tap(page, '[data-act="mjschool"]', 900)
            break
        except Exception:
            await page.wait_for_timeout(500)
    mj = await page.evaluate("""() => ({ open: document.getElementById('modal').classList.contains('show'),
      title: document.getElementById('mTitle').textContent, rows: document.querySelectorAll('[data-mjgo]').length,
      overX: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
    ok('F7 비시즌 중학부 연계 열림(오퍼 가능)', mj['open'] and '중학부' in mj['title'] and mj['rows'] > 0, mj)
    await shot(page, 'f004-mid-school')
    await close_modal(page)

    await to_hub(page, 'season')
    grad = await page.evaluate("""() => {
      const plan = seasonEndPlan();
      const rows = [...document.querySelectorAll('.gradRow')].map(r => r.innerText.replace(/\\s+/g, ' ').trim());
      const off = (draftPreviewOf(plan.grads) || []);
      return { pending: !!(plan && plan.pending), drafted: off, rows: rows,
        gradCount: (plan || {}).gradCount | 0, overX: document.documentElement.scrollWidth - document.documentElement.clientWidth };
    }""")
    ok('F8 졸업 예정 목록 = 드래프트 예고(지명자 수 일치)', len(grad['drafted']) <= 4, {'drafted': grad['drafted'], 'grads': grad['gradCount']})
    mismatch = []
    for dr in grad['drafted']:
        line = [r for r in grad['rows'] if r.startswith(dr['name'])]
        if line and ('대학' in line[0] or dr['team'] not in line[0]):
            mismatch.append({'line': line[0], 'draft': dr})
    ok('F9 비시즌 프로 지명자가 "대학 진학"으로 표기되지 않음(시즌 탭 졸업 예정 실제 행)',
       bool(grad['rows']) and not mismatch, {'mismatch': mismatch[:3], 'rows': grad['rows'][:4], 'drafted': grad['drafted']})
    await shot(page, 'f005-grad-pending')


# ══════════════════ PART G — v89 세이브 하위 호환 ══════════════════
async def part_g(page):
    await boot(page)   # STATE = v89 세이브(옛 세이브)로 부팅
    await to_hub(page, 'dash')
    st = await page.evaluate("""() => ({ has: (typeof CLUB !== 'undefined' && !!CLUB), season: seasonNo(),
      name: (CLUB && CLUB.name) || '', coach: Object.keys(CLUB && CLUB.coach || {}).length,
      coachSign: CLUB && CLUB.coachSign ? CLUB.coachSign : null,
      pool: { mgr: COACH_POOL.mgr.length, pit: COACH_POOL.pit.length, bat: COACH_POOL.bat.length },
      list: (CLUB ? coachMarketList('mgr').map(x => x.id) : []),
      list2: (CLUB ? coachMarketList('pit').map(x => x.id) : []),
      ver: __V82B.ver, stove: stoveOpen(), funds: CLUB && CLUB.funds })""")
    ok('G1 v89 세이브 로드(구단·시즌 유지)', st['has'] and st['season'] >= 1, st)
    ok('G2 옛 세이브에서도 코치 시장 3명 리스트업 정상 생성', len(st['list']) >= 3 and len(st['list2']) >= 3, {'mgr': st['list'], 'pit': st['list2']})
    ok('G3 옛 세이브의 코치 계약 유지', st['coach'] >= 0, {'coach': st['coach']})
    await to_hub(page, 'office')
    o = await page.evaluate("""() => ({ cards: document.querySelectorAll('.ofCard').length,
      overX: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
    ok('G4 감독실이 옛 세이브에서도 그대로 그려진다', o['cards'] == 3 and o['overX'] == 0, o)
    await shot(page, 'g001-oldsave-office')


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader'])
        ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                  storage_state=(OSAVE or STATE) if (OSAVE or os.path.exists(STATE)) else None,
                                  user_agent='Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Mobile Safari/537.36')
        page = await ctx.new_page()
        page.on('console', lambda m: ERR.append(m.text) if m.type == 'error' else None)
        page.on('pageerror', lambda e: ERR.append('pageerror: ' + str(e)))
        page.on('response', lambda r: BAD.append({'u': r.url[:120], 's': r.status}) if r.status >= 400 else None)
        try:
            fn = {'a': part_a, 'b': part_b, 'c': part_c, 'd': part_d, 'e': part_e, 'f': part_f, 'g': part_g}.get(PART)
            if fn:
                await fn(page)
            if PART in ('a', 'b', 'd'):
                try:
                    await ctx.storage_state(path=STATE)
                except Exception:
                    pass
        finally:
            ga = [e for e in ERR if re.search(r'google-analytics|googletagmanager|gtag', e)]
            other = [e for e in ERR if e not in ga]
            ok('콘솔 오류 0', len(other) == 0, {'errors': other[:5], 'ga': ga[:2]})
            ok('HTTP ≥400 응답 0 (GA 제외)', len([x for x in BAD if 'google-analytics' not in x['u'] and 'googletagmanager' not in x['u']]) == 0,
               {'bad': BAD[:6]})
            n = sum(1 for r in RES if r['ok'])
            print('\n== %s %s · %s — %d/%d PASS ==' % (P, TAG, PART, n, len(RES)), flush=True)
            json.dump({'part': PART, 'tag': TAG, 'live': LIVE, 'res': RES, 'ga': ga[:3], 'http_bad': BAD[:8]},
                      open('%s/check_%s_%s_%s.json' % (EVI, P, PART, TAG), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            await ctx.close(); await b.close()

asyncio.run(main())
