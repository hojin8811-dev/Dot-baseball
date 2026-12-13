# -*- coding: utf-8 -*-
"""v83 중학부 연계 진행 단계 실클릭 검수 — ④ 비시즌 진입 → ⑤ 오퍼(미확정) → 교류전(진학 확정) → 새 시즌 입학.
관리자 5연타로 연 모드의 [블록 끝까지 스킵]은 게임에 있는 기능 그대로 쓴다(결과·기록은 그대로 반영)."""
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
    p = '%s/v83-mj-%03d-%s-%s.png' % (SHOTS, _n[0], name, TAG)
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
        await page.wait_for_timeout(180)
    return False


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                   is_mobile=True, has_touch=True, locale='ko-KR')
        await ctx.route('**/sw.js*', lambda r: r.fulfill(status=200, content_type='application/javascript', body='/* qa */'))
        page = await ctx.new_page()
        page.on('console', lambda m: LOG.append({'t': 'console', 'text': m.text[:300]}) if m.type == 'error' else None)
        page.on('pageerror', lambda e: LOG.append({'t': 'pageerror', 'text': str(e)[:400]}))
        page.on('response', lambda r: LOG.append({'t': 'http', 'url': r.url[-70:], 'status': r.status}) if r.status >= 400 else None)
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1300)

        # 창단
        await tapv(page, '#tsNew', 800)
        for _ in range(4):
            await tapv(page, '#introNext', 420)
        for sel, w in [('[data-school="4"]', 260), ('[data-act="next"]', 300), ('[data-act="d16"]', 260),
                       ('[data-act="dp"]', 260), ('[data-act="make"]', 2400)]:
            await tapv(page, sel, w)
        await close_tut(page)
        await clear_modal(page)
        await page.wait_for_timeout(500)

        # 관리자 모드(5연타)
        box = await page.evaluate("""() => { const l = document.getElementById('hubLogo') || document.querySelector('#hud .brand');
          const r = l.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; }""")
        for _ in range(5):
            await page.mouse.click(box['x'], box['y'], delay=30)
            await page.wait_for_timeout(120)
        adm = await page.evaluate("() => !!ADMIN_MODE")

        # 홈(대시보드)의 관리자 패널에서 [블록 끝까지 스킵] 으로 시즌 종료까지
        await tapv(page, '#hubTabs button[data-tab="dash"]', 500)
        await clear_modal(page)
        skips = 0
        for i in range(50):
            st0 = await page.evaluate("() => ({ phase: SEASON.d ? SEASON.d.phase : 'none', gp: SEASON.d ? SEASON.d.gp : 0 })")
            if st0['phase'] == 'done':
                break
            if not await page.locator('[data-act="admblk"]').count():
                await tapv(page, '#hubTabs button[data-tab="dash"]', 300)
                await clear_modal(page)
            if await tapv(page, '[data-act="admblk"]', 300):
                skips += 1
            await clear_modal(page)
        st1 = await page.evaluate("() => ({ phase: SEASON.d.phase, gp: SEASON.d.gp, funds: CLUB.funds, stove: stoveOpen(), fame: CLUB.fame })")
        ok('④ 관리자 블록 스킵으로 시즌 종료 → 비시즌(스토브리그) · 관리자 모드 유지', adm and st1['phase'] == 'done' and st1['stove'], {'skips': skips, **st1})
        await shot(page, 'stove')

        # 시즌 탭 비시즌 카드
        await tapv(page, '#hubTabs button[data-tab="season"]', 500)
        await clear_modal(page)
        stv = await page.evaluate("() => { const c = document.querySelector('.stoveCard'); return { card: !!c, txt: c ? c.textContent.replace(/\\s+/g,' ').trim() : '' }; }")
        ok('④ 시즌 탭 비시즌 카드 — 졸업·중학부·스카우트·[교류전 진행] 안내', stv['card'] and '중학부' in stv['txt'], stv['txt'][:260])
        await shot(page, 'stove-card')

        # ── 중학부 연계 화면 ──
        opened = await tapv(page, '[data-act="mjschool"]', 900)
        if not opened:
            await tapv(page, '#hubTabs button[data-tab="ops"]', 400)
            opened = await tapv(page, '[data-act="mjschool"]', 900)
        m1 = await page.evaluate("""() => {
          const notes = [...document.querySelectorAll('#mBody .mNote')].map(x => x.textContent.replace(/\\s+/g, ' ').trim());
          const rows = [...document.querySelectorAll('#mBody .mjRow')];
          return { open: document.getElementById('modal').classList.contains('show'), title: document.getElementById('mTitle').textContent,
            rows: rows.length, chips: [...document.querySelectorAll('#mBody .mjStg')].map(x => x.textContent.replace(/\\s+/g,' ').trim()),
            notes: notes, mjgo: [...document.querySelectorAll('#mBody [data-mjgo]')].length,
            hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth };
        }""")
        ok('⑤ 중학부 화면 열림 · 유망주 목록 · [관심] 버튼', m1['open'] and m1['rows'] >= 3 and m1['mjgo'] >= 1, {'rows': m1['rows'], 'mjgo': m1['mjgo'], 'title': m1['title']})
        ok('⑤ "오퍼만 보내면 진학이 확정되지 않습니다 — 교류전(+30)/합동 연습(+18)으로 관심 50+" 안내',
           any('확정되지 않습니다' in n and '50' in n for n in m1['notes']), m1['notes'])
        ok('⑤ 행마다 진행 단계 칩(① 오퍼 › ② 교류전 › ③ 진학) + 관심/확정 50',
           len(m1['chips']) >= 3 and all('① 오퍼' in c and '③ 진학' in c for c in m1['chips'])
           and all(('확정 50' in c) or ('관심 0' in c) for c in m1['chips']), m1['chips'][:3])
        ok('⑤ 가로 넘침 0(중학부 화면)', m1['hOver'] == 0, m1['hOver'])
        await shot(page, 'before-offer')

        # 오퍼(관심) 실클릭
        await tapv(page, '[data-mjgo]', 800, nth=0)
        m2 = await page.evaluate("""() => {
          const mj = mjState();
          const p = mj.pool.find(x => mj.offers.some(o => o.did === x.did));
          const row = [...document.querySelectorAll('#mBody .mjRow')].find(r => (r.querySelector('.mjB2')||{}).textContent === '오퍼');
          return { toast: document.getElementById('toast').textContent, on: document.getElementById('toast').classList.contains('show'),
            offers: (mj.offers || []).length, interest: p ? mjInterest(p, mj) : -1,
            row: row ? { stg: (row.querySelector('.mjStg')||{}).textContent.replace(/\\s+/g,' ').trim(),
                         st: (row.querySelector('.it span:last-child')||{}).textContent } : null,
            signAt: MI.signAt, gainOffer: MI.gainOffer, gainGame: MI.gainGame };
        }""")
        ok('⑤ [관심] 오퍼 → 관심 38 · 상태 "오퍼 완료 · 교류전 필요(미확정)"',
           m2['offers'] == 1 and m2['interest'] >= 30 and m2['row'] and '교류전 필요' in m2['row']['st'] and '미확정' in m2['row']['st'], m2)
        ok('⑤ 오퍼 토스트에 "오퍼만으로는 미확정" 안내', '미확정' in (m2['toast'] or ''), m2['toast'])
        await shot(page, 'offer-wait')

        # 교류전 초대 → 컷 진행
        await clear_modal(page)
        await tapv(page, '[data-act="mjschool"]', 800)
        m3 = await page.evaluate("() => ({ visit: !!document.querySelector('#mBody [data-mjev]'), pend: (function(){ try { const p = mjPending(mjState()); return p ? p.name : null; } catch(e) { return null; } })() })")
        ok('⑤ 비시즌 교류전 초대 노출(구장에 찾아옴)', m3['visit'] and bool(m3['pend']), m3)
        await shot(page, 'invite')
        await tapv(page, '#mBody [data-mjev]', 1200, nth=0)
        wc = await page.evaluate("() => ({ open: !document.getElementById('wcut').classList.contains('hidden'), title: document.getElementById('wcTitle').textContent, opts: [...document.querySelectorAll('#wcOpts button')].map(b => b.textContent.replace(/\\s+/g,' ').trim()) })")
        # 비트 넘기기 → 선택지
        for _ in range(8):
            if await page.locator('#wcOpts button').count():
                break
            if await page.locator('#wcGo').count() and await page.locator('#wcGo').first.is_visible():
                await tapv(page, '#wcGo', 550)
            else:
                try:
                    await page.locator('#wcStage').click(timeout=1500, force=True)
                except Exception:
                    pass
                await page.wait_for_timeout(500)
        # 교류전(두 번째 선택지)
        opts = await page.evaluate("() => [...document.querySelectorAll('#wcOpts button')].map(b => b.textContent.replace(/\\s+/g,' ').trim())")
        picked = False
        if await page.locator('#wcOpts button').count() >= 2:
            await tapv(page, '#wcOpts button', 900, nth=1)
            picked = True
        for _ in range(6):
            if await page.locator('#wcOpts button').count():
                break
            if await page.locator('#wcGo').count() and await page.locator('#wcGo').first.is_visible():
                await tapv(page, '#wcGo', 600)
            else:
                try:
                    await page.locator('#wcStage').click(timeout=1500, force=True)
                except Exception:
                    pass
                await page.wait_for_timeout(400)
        if await page.locator('#wcOpts button').count():
            await tapv(page, '#wcOpts button', 700, nth=0)
        for _ in range(6):
            if await page.evaluate("() => document.getElementById('wcut').classList.contains('hidden')"):
                break
            if await page.locator('#wcGo').count() and await page.locator('#wcGo').first.is_visible():
                await tapv(page, '#wcGo', 600)
            else:
                try:
                    await page.locator('#wcStage').click(timeout=1500, force=True)
                except Exception:
                    pass
                await page.wait_for_timeout(400)
        m4 = await page.evaluate("""() => {
          const mj = mjState();
          const p = mj.pool.find(x => (mj.evs||[]).some(e => e.did === x.did));
          const rows = [...document.querySelectorAll('#mBody .mjRow')].map(r => ({ stg: (r.querySelector('.mjStg')||{}).textContent.replace(/\\s+/g,' ').trim(), st: (r.querySelector('.it span:last-child')||{}).textContent }));
          return { evs: (mj.evs || []).length, gain: (mj.evs[0]||{}).gain || 0, interest: p ? mjInterest(p, mj) : -1,
            wcHidden: document.getElementById('wcut').classList.contains('hidden'), rows: rows, signAt: MI.signAt };
        }""")
        conf = next((r for r in m4['rows'] if '진학 확정' in (r['stg'] or '')), None)
        ok('⑤ 교류전 진행 → 관심 50+ → 단계 칩 ③ 진학 · 상태 "진학 확정"',
           picked and m4['evs'] >= 1 and m4['interest'] >= m4['signAt'] and bool(conf), {'opts': opts, **{k: m4[k] for k in ('evs', 'gain', 'interest', 'signAt')}, 'row': conf})
        await shot(page, 'confirmed')

        # 오퍼만 한 유망주(있다면) 경고 — mjOfferNeed
        need = await page.evaluate("() => ({ n: mjOfferNeed(mjState()), sign: MI.signAt })")
        ok('⑤ 오퍼만 한 유망주 수 계산(mjOfferNeed) · 확정선 50', need['n'] >= 0 and need['sign'] == 50, need)

        # 새 시즌 시작 → 중학부 출신 입학
        await clear_modal(page)
        await tapv(page, '#hubTabs button[data-tab="season"]', 400)
        await clear_modal(page)
        started = await tapv(page, '[data-act="newseason"]', 2000)
        ent = await page.evaluate("""() => ({ open: document.getElementById('modal').classList.contains('show'), title: document.getElementById('mTitle').textContent,
          body: (document.getElementById('mBody')||{}).textContent ? document.getElementById('mBody').textContent.replace(/\\s+/g,' ').trim().slice(0, 500) : '',
          mid: (CLUB.bat||[]).concat(CLUB.pit||[]).filter(p => p.mid).map(p => p.name + '@' + p.mid + ' OVR' + p.ovr), season: seasonNo() })""")
        ok('⑤ [새 시즌 시작] → 중학부 출신 1학년 입학(진학 확정 반영)', started and len(ent['mid']) >= 1, ent)
        await shot(page, 'entrance')
        await clear_modal(page)

        # 콘솔/HTTP/넘침
        fin = await page.evaluate("""() => ({ hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          cv: JSON.parse(localStorage.getItem('kbb5_club_v1')).v, maxG: SEASON_MAX_GAMES, adm: !!ADMIN_MODE })""")
        errs = [x for x in LOG if x['t'] in ('console', 'pageerror')]
        https = [x for x in LOG if x['t'] == 'http']
        ok('⑥ 세이브 c.v 38 · 시즌 50경기 · 관리자 모드 유지', fin['cv'] == 38 and fin['maxG'] == 50 and fin['adm'], fin)
        ok('⑥ 콘솔·페이지 오류 0 · HTTP ≥ 400 0 · 가로 넘침 0', len(errs) == 0 and len(https) == 0 and fin['hOver'] == 0, {'errs': errs[:3], 'http': https[:3], 'hOver': fin['hOver']})

        npass = sum(1 for r in RES if r['ok'])
        print('=== %d/%d PASS (%s) ===' % (npass, len(RES), TAG), flush=True)
        json.dump({'vw': W, 'vh': H, 'live': LIVE, 'pass': npass, 'total': len(RES), 'res': RES, 'log': LOG[-50:]},
                  open('%s/evidence/check_v83_mj_%s.json' % (ROOT, TAG), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        await br.close()


asyncio.run(main())
