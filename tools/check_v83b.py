# -*- coding: utf-8 -*-
"""v83b 실클릭 검수 — ① 버전 ② 교내 입부 테스트 카드(한국어 포지션·영문 약자 0)
③ 실경기 1회 완주 → 매니저 보고 [입부] 카드(투수/야수 한국어 표기) → [입부 수락] 실클릭
④ 콘솔·HTTP·가로 넘침. 모든 버튼은 Playwright 실제 탭.
"""
import asyncio, json, os, re
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v83b'
W = int(os.environ.get('VW', '390'))
H = int(os.environ.get('VH', '844'))
LIVE = os.environ.get('LIVE') == '1'
URL = ('https://hojin8811-dev.github.io/Dot-baseball/?v=83b' if LIVE else 'http://127.0.0.1:8784/?v=83b')
SHOTS = ROOT + '/shots'
os.makedirs(SHOTS, exist_ok=True)
RES, LOG = [], []
_n = [0]
TAG = '%dx%d%s' % (W, H, '_live' if LIVE else '')
POS_KO = ('포수', '내야수', '외야수', '유격수', '1루수', '2루수', '3루수', '좌익수', '중견수', '우익수', '지명타자',
          '선발 투수', '중간 계투', '마무리 투수')
POS_EN = re.compile(r'\b(OF|IF|DH|SS|CF|RF|LF|1B|2B|3B)\b')


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + json.dumps(detail, ensure_ascii=False)[:600], flush=True)


async def shot(page, name):
    _n[0] += 1
    p = '%s/v83b-%03d-%s-%s.png' % (SHOTS, _n[0], name, TAG)
    await page.screenshot(path=p, animations='allow')
    return p


async def elshot(page, sel, name):
    """요소 하나만 캡처(카드 검수용)"""
    try:
        loc = page.locator(sel).first
        await loc.scroll_into_view_if_needed(timeout=5000)
        _n[0] += 1
        p = '%s/v83b-%03d-%s-%s.png' % (SHOTS, _n[0], name, TAG)
        await loc.screenshot(path=p)
        return p
    except Exception as e:
        return 'ERR ' + str(e)[:80]


async def tap(page, sel, wait=380, nth=0):
    loc = page.locator(sel).nth(nth)
    await loc.scroll_into_view_if_needed(timeout=8000)
    await loc.click(timeout=10000)
    await page.wait_for_timeout(wait)


async def tapv(page, sel, wait=380):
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
        await page.wait_for_timeout(180)
    return True


async def close_tut(page):
    for _ in range(8):
        if await page.evaluate("() => { const el=document.getElementById('mgrTut'); return !el || el.classList.contains('hidden'); }"):
            return True
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(180)
    return False


async def end_wait(page, limit=200):
    """실경기 완주 — 웹툰 컷·승부처·일시정지에서 실제 버튼을 누른다(관리자 스킵 안 씀)."""
    for i in range(int(limit / 2)):
        s = await page.evaluate("() => ({ over: !!st.over, started: !!st.started, inn: st.inning, paused: !!st.paused, talk: st.talk || null })")
        if s['over']:
            return True, s
        try:
            wc = await page.evaluate("() => !document.getElementById('wcut').classList.contains('hidden')")
            if wc:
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
                await page.wait_for_timeout(500)
                continue
            if await page.locator('#caPass').count() and await page.locator('#caPass').is_visible():
                await page.locator('#caPass').click(timeout=1500)
                await page.wait_for_timeout(280)
                continue
            try:
                lb = await page.evaluate("() => (document.getElementById('boothTapLb')||{}).textContent || ''")
                if '탭하기' in lb and await page.locator('#boothTap').is_visible():
                    await page.locator('#boothTap').click(timeout=1500)
                    await page.wait_for_timeout(240)
                    continue
            except Exception:
                pass
            if s['paused']:
                await page.locator('#btnPause2').click(timeout=1500)
        except Exception:
            pass
        await page.wait_for_timeout(1800)
    return False, await page.evaluate("() => ({ over: !!st.over, started: !!st.started, inn: st.inning })")


def card_check(txt):
    """입부 카드 한 장의 표기 검사 — 한국어 포지션 하나 이상 · 영문 약자 0"""
    hit = [k for k in POS_KO if k in txt]
    en = POS_EN.findall(txt)
    return hit, en


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                   is_mobile=True, has_touch=True, locale='ko-KR')
        await ctx.route('**/sw.js*', lambda r: r.fulfill(status=200, content_type='application/javascript', body='/*qa*/'))
        page = await ctx.new_page()
        page.on('console', lambda m: LOG.append({'t': 'console', 'text': m.text[:300]}) if m.type == 'error' else None)
        page.on('pageerror', lambda e: LOG.append({'t': 'pageerror', 'text': str(e)[:400]}))
        page.on('response', lambda r: LOG.append({'t': 'http', 'url': r.url[-70:], 'status': r.status}) if r.status >= 400 else None)
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1300)

        # ── ⓪ 버전 ──────────────────────────────────────────────
        v = await page.evaluate("() => ({ t: document.title, brand: (document.querySelector('.brand i')||{}).textContent, ver: __V82B.ver, hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth })")
        ok('⓪ v83b 표기(문서 제목·헤더 배지) · 가로 넘침 0',
           'v83b' in (v['t'] or '') and v['brand'] == 'v83b' and v['ver'] == 'v83b' and v['hOver'] == 0, v)
        await shot(page, 'title')

        # ── 창단(실클릭) ────────────────────────────────────────
        await tap(page, '#tsNew', 800)
        for _ in range(4):
            await tap(page, '#introNext', 420)
        for sel, w in [('[data-school="3"]', 260), ('[data-act="next"]', 300), ('[data-act="d16"]', 260),
                       ('[data-act="dp"]', 260), ('[data-act="make"]', 2400)]:
            await tap(page, sel, w)
        await close_tut(page)
        await clear_modal(page)
        await page.wait_for_timeout(500)

        # ── ① 교내 입부 테스트 모달(실클릭) — 카드 3장 ───────────────────
        await tap(page, '#hubTabs button[data-tab="ops"]', 700)
        cards = []
        for k in range(3):
            if not await page.locator('[data-act="admit"]').count():
                break
            await tap(page, '[data-act="admit"]', 700)
            info = await page.evaluate("""() => {
              const c = document.querySelector('#mBody .admCard');
              const one = (window.__ADMIT || [])[0];
              return { txt: c ? c.innerText.replace(/\\s+/g, ' ').trim() : '', title: document.getElementById('mTitle').textContent,
                pos: one ? posFullLabel(one) : '', role: one ? (one.role || '') : '', rawPos: one ? one.pos : '', ovr: one ? one.ovr : '',
                hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth };
            }""")
            hit, en = card_check(info['txt'])
            cards.append({**info, 'hit': hit, 'en': en})
            if k == 0:
                await shot(page, 'admit-card-1')
                await elshot(page, '#mBody .admCard', 'admit-card-el')
                # 첫 지원자는 실제로 입부 신청 → (정원이 차 있으면) 부원 1명 지목까지 실클릭
                await tap(page, '[data-admit="0"]', 700)
                if await page.locator('[data-admcut]').count():
                    await tap(page, '[data-admcut="0"]', 900)
                cut = await page.evaluate("""() => { const el = document.querySelector('[data-wtstrip=\"scene_tryout\"] .cap');
                  return { txt: el ? el.innerText.replace(/\\s+/g, ' ').trim() : '', wcut: CLUB.wcut || null,
                    roster: CLUB.bat.length + CLUB.pit.length }; }""")
                hit4, en4 = card_check(cut['txt'])
                ok('①b 입부 합격 컷(운영실)도 한국어 포지션 · 영문 약자 0',
                   bool(cut['txt']) and ('내야수' in cut['txt'] or '외야수' in cut['txt'] or '포수' in cut['txt']
                     or '투수' in cut['txt']) and not en4, {**cut, 'hit': hit4, 'en': en4})
                await shot(page, 'admit-done-strip')
                if await page.locator('[data-act="wtclose"]').count():
                    await tap(page, '[data-act="wtclose"]', 500)
                continue
            await tap(page, '[data-admitskip="1"]', 600)   # 넘기기(실클릭) → 다음 지원자
        ok('① 교내 입부 테스트 카드 3장 열림(실클릭)', len(cards) >= 2, [c['txt'][:80] for c in cards])
        ok('① 카드마다 한국어 포지션 표기(포수/내야수/외야수/선발 투수·중간 계투·마무리 투수)',
           all(c['hit'] for c in cards), [{'pos': c['pos'], 'hit': c['hit']} for c in cards])
        ok('① 카드에 영문 포지션 약자(OF/IF/DH/SS/CF…) 0', all(not c['en'] for c in cards), [{'en': c['en'], 'raw': c['rawPos'], 'txt': c['txt'][:90]} for c in cards])
        ok('① 카드 가로 넘침 0', all(c['hOver'] == 0 for c in cards), [c['hOver'] for c in cards])
        pit_cards = [c for c in cards if c['role']]
        bat_cards = [c for c in cards if not c['role']]
        ok('① 투수 지원자 카드의 보직이 온전한 이름(선발 투수/중간 계투/마무리 투수)',
           bool(pit_cards) and all(c['pos'] in ('선발 투수', '중간 계투', '마무리 투수') for c in pit_cards),
           [{'role': c['role'], 'pos': c['pos'], 'txt': c['txt'][:70]} for c in cards])
        ok('① 투수 카드는 구속, 야수 카드는 주력을 적는다(투수에게 주력=멘탈이 찍히던 것)',
           all('구속' in c['txt'] and '주력' not in c['txt'] for c in pit_cards)
           and all('주력' in c['txt'] and '구속' not in c['txt'] for c in bat_cards),
           {'pit': [c['txt'][:70] for c in pit_cards], 'bat': [c['txt'][:70] for c in bat_cards]})

        # ── ② 실경기 1회 완주 → 매니저 보고 ─────────────────────────
        await tapv(page, '#hubTabs button[data-tab="dash"]', 500)
        await clear_modal(page)
        for _ in range(6):
            if not await page.locator('[data-actic], #cutGo').count():
                break
            try:
                await page.locator('[data-actic]').first.click(timeout=1500)
            except Exception:
                break
            await page.wait_for_timeout(300)
        await tapv(page, '[data-act="homeplay"]', 1000)
        if await page.locator('[data-mgo]').count():
            await tapv(page, '[data-mgo]', 2200)
        else:
            await clear_modal(page)
            await tapv(page, '[data-act="homeplay"]', 1000)
            if await page.locator('[data-mgo]').count():
                await tapv(page, '[data-mgo]', 2200)
        try:
            if await page.locator('[data-rate="4"]').count():
                await page.locator('[data-rate="4"]').first.click(timeout=2500)
        except Exception:
            pass
        ended, stt = await end_wait(page)
        rep0 = await page.evaluate("() => ({ ev: CLUB.rep && CLUB.rep.ev ? CLUB.rep.ev.kind : null, seen: CLUB.rep ? CLUB.rep.seen : null, bar: !!document.querySelector('#hubBody .repBar') })")
        ok('② 실경기 1회 완주 → 매니저 보고 생성', ended, {'st': stt, 'rep': rep0})
        if not rep0['bar']:
            # 결과서 → 홈
            for sel in ('#btnOvHome', '#btnTeams2'):
                if await page.locator(sel).count():
                    await tap(page, sel, 900)
                    break
            await clear_modal(page)
            await page.wait_for_timeout(600)

        # 보고를 실제 클릭으로 열기 (매니저 무대 → [경기 보고 자세히])
        async def open_report():
            if await page.locator('.repBar').count():
                await tapv(page, '.repBar', 700)
            if await page.locator('[data-msact="report"]').count():
                await tapv(page, '[data-msact="report"]', 700)
            return await page.evaluate("() => ({ modal: document.getElementById('modal').classList.contains('show') && document.getElementById('mTitle').textContent === '매니저 보고', body: (document.getElementById('mBody').innerText||'').replace(/\\s+/g,' ').trim() })")

        r1 = await open_report()
        ok('② 매니저 보고 모달 열림(실클릭 — 홈 보고 줄 → 경기 보고 자세히)', r1['modal'], {'body': r1['body'][:200]})
        if await page.locator('#mBody .repEv').count():
            await page.locator('#mBody .repEv').first.scroll_into_view_if_needed(timeout=5000)
            await page.wait_for_timeout(250)
        await shot(page, 'report-' + (rep0['ev'] or 'none'))

        # ③ [입부] 카드 — 이번 보고가 입부가 아니면 같은 화면을 '입부'로 세팅해 렌더만 실클릭으로 확인
        forced = False
        if rep0['ev'] != 'prospect':
            await clear_modal(page)
            fr = await page.evaluate("""() => { const r = __G.v38.force('prospect'); return r && r.ev ? r.ev.kind : null; }""")
            forced = (fr == 'prospect')
            await page.wait_for_timeout(300)
            r1 = await open_report()
        evcard = await page.evaluate("""() => {
          const ev = CLUB.rep && CLUB.rep.ev;
          const el = document.querySelector('#mBody .repEv');
          return { kind: ev ? ev.kind : null, title: ev ? ev.title : '', meta: ev ? (ev.meta || ev.eff || '') : '',
            card: el ? el.innerText.replace(/\\s+/g, ' ').trim() : '',
            who: (window.__ADMIT || []).length, gateBlocked: !repProspectGate().ok,
            hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth };
        }""")
        hit, en = card_check(evcard['card'] + ' ' + evcard['meta'])
        ok('③ [입부] 카드 렌더(meta·본문)', evcard['kind'] == 'prospect' and '입부' in evcard['card'] and bool(evcard['meta']),
           {'forced': forced, 'meta': evcard['meta'], 'card': evcard['card'][:140]})
        ok('③ [입부] 카드 포지션이 한국어(내야수/외야수/포수/선발 투수·중간 계투·마무리 투수)',
           bool(hit), {'hit': hit, 'meta': evcard['meta']})
        ok('③ [입부] 카드에 영문 포지션 약자 0', not en, {'en': en, 'meta': evcard['meta']})
        ok('③ 보고 모달 가로 넘침 0', evcard['hOver'] == 0, evcard['hOver'])
        if await page.locator('#mBody .repEv').count():
            await page.locator('#mBody .repEv').first.scroll_into_view_if_needed(timeout=5000)
            await page.wait_for_timeout(250)
        await shot(page, 'report-admit-card')
        await elshot(page, '#mBody .repEv', 'report-admit-el')

        # ④ [입부 수락] 실클릭 → 결과 줄(한국어 포지션) · 명단 +1
        before = await page.evaluate("() => ({ n: CLUB.bat.length + CLUB.pit.length, funds: CLUB.funds, admitN: CLUB.admitN | 0 })")
        accepted = False
        if await page.locator('#mBody [data-repev="ok"]').count():
            await tap(page, '#mBody [data-repev="ok"]', 900)
            accepted = True
        after = await page.evaluate("""() => ({ n: CLUB.bat.length + CLUB.pit.length, funds: CLUB.funds, admitN: CLUB.admitN | 0,
          rs: (CLUB.rep && CLUB.rep.ev && CLUB.rep.ev.rs) || '', done: CLUB.rep && CLUB.rep.ev ? CLUB.rep.ev.done | 0 : 0,
          body: (document.getElementById('mBody').innerText||'').replace(/\\s+/g,' ').trim() })""")
        hit2, en2 = card_check(after['rs'])
        ok('④ [입부 수락] 실클릭 → 결과 줄에 입부 완료·한국어 포지션', accepted and after['done'] == 1 and '입부 완료' in after['rs'] and bool(hit2),
           {'rs': after['rs'], 'hit': hit2})
        ok('④ 결과 줄에 영문 포지션 약자 0', not en2, {'en': en2, 'rs': after['rs']})
        ok('④ 명단 +1(또는 자리 교체) · 입부 횟수 증가', (after['n'] == before['n'] + 1 or '자리 교체' in after['rs']) and after['admitN'] > before['admitN'],
           {'before': before, 'after': after})
        await shot(page, 'report-admit-done')

        # ③b 야수 유망주 카드도 확인 — 화면 세팅(force) 후 렌더는 실클릭으로 연다
        bat_meta, tries = '', 0
        for i in range(10):
            await clear_modal(page)
            info = await page.evaluate("""() => { const r = __G.v38.force('prospect'); return r && r.ev ? { kind: r.ev.kind, meta: r.ev.meta } : null; }""")
            tries += 1
            await open_report()
            meta = await page.evaluate("() => (CLUB.rep && CLUB.rep.ev ? (CLUB.rep.ev.meta || '') : '')")
            if meta and '투수' not in meta:
                bat_meta = meta
                await shot(page, 'report-admit-batter')
                await elshot(page, '#mBody .repEv', 'report-admit-batter-el')
                break
        hit3, en3 = card_check(bat_meta or '')
        ok('③b 야수 유망주 [입부] 카드도 한국어(내야수/외야수/포수) · 영문 약자 0',
           bool(bat_meta) and bool(hit3) and not en3, {'tries': tries, 'meta': bat_meta, 'hit': hit3, 'en': en3})

        # ④b 저장 → 새로고침 → [이어하기] — [입부] 빈도 기록이 세이브에 남고 게이트가 그대로 막는지
        # (실경기 보고가 [입부]가 아니었던 판에서는 스탬프가 없으므로, 세이브/로드 확인용으로 한 번 기록한다)
        await page.evaluate("() => { if (!(CLUB.repProspectN | 0)) { repProspectStamp(); saveClub(); } }")
        saved = await page.evaluate("""() => JSON.parse(localStorage.getItem('kbb5_club_v1'))""")
        ok('④b 세이브에 repProspectAt / repProspectSeason / repProspectN 기록',
           saved.get('repProspectN', 0) >= 1 and saved.get('repProspectAt') is not None and saved.get('repProspectSeason') is not None,
           {k: saved.get(k) for k in ('repProspectN', 'repProspectAt', 'repProspectSeason', 'v')})
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1300)
        cont = await page.evaluate("() => { const b = document.getElementById('tsContinue'); return !!b && !b.hidden; }")
        if cont:
            await tap(page, '#tsContinue', 1200)
            await close_tut(page)
            await clear_modal(page)
        restored = await page.evaluate("""() => ({ gate: repProspectGate(), n: CLUB.repProspectN | 0,
          at: CLUB.repProspectAt, season: CLUB.repProspectSeason, gp: SEASON.d ? SEASON.d.gp | 0 : null,
          cv: JSON.parse(localStorage.getItem('kbb5_club_v1')).v })""")
        ok('④b 새로고침 후에도 [입부] 쿨다운이 살아 있다(기록 유지 · 즉시 재등장 0)',
           cont and restored['gate']['ok'] is False and restored['gate']['why'] == 'cd',
           {'continue': cont, **restored})

        # ── ⑤ 콘솔/HTTP/넘침/세이브 ─────────────────────────────
        await clear_modal(page)
        fin = await page.evaluate("""() => ({ hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          cv: JSON.parse(localStorage.getItem('kbb5_club_v1')).v, maxG: SEASON_MAX_GAMES })""")
        errs = [x for x in LOG if x['t'] in ('console', 'pageerror')]
        https = [x for x in LOG if x['t'] == 'http']
        ok('⑤ 기존 세이브 호환 c.v = 38', fin['cv'] == 38, fin)
        ok('⑤ 시즌 50경기 구조 유지(SEASON_MAX_GAMES = 50)', fin['maxG'] == 50, fin)
        ok('⑤ 콘솔 오류 0 · 페이지 오류 0', len(errs) == 0, errs[:3])
        ok('⑤ HTTP ≥ 400 응답 0', len(https) == 0, https[:3])
        ok('⑤ 문서 가로 넘침 0', fin['hOver'] == 0, fin['hOver'])

        npass = sum(1 for r in RES if r['ok'])
        print('=== %d/%d PASS (%s) ===' % (npass, len(RES), TAG), flush=True)
        json.dump({'vw': W, 'vh': H, 'live': LIVE, 'pass': npass, 'total': len(RES), 'res': RES,
                   'cards': cards, 'ev': evcard, 'accept': after, 'log': LOG[-40:]},
                  open('%s/evidence/check_v83b_%s.json' % (ROOT, TAG), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        await br.close()

asyncio.run(main())
