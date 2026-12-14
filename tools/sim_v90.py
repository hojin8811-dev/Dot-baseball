# -*- coding: utf-8 -*-
"""v90 시뮬 — 실제 시즌 코드 경로(seasonQuickMy → clubIncome · condQuickSim · 대회 포상 · 주간 운영비)로
5시즌을 돌려 자금 흐름을 잰다. 경기 결과(승/패)만 quickGame 을 감싸 목표 승률로 고정한다.

사용:
  TIER=top  PY=... python3 tools/sim_v83.py     # 상위권 시즌 (목표 승률 .70)
  TIER=low  python3 tools/sim_v83.py            # 하위권 시즌 (목표 승률 .20)
  SEASONS=5 그대로. OUT=evidence/sim_v83_top.json

주의: 관리자/콘솔 직접 호출이 아니라 **게임의 실제 함수 경로**를 그대로 탄다
(렌더 없이 빠르게 돌리기 위해 클릭 대신 seasonQuickMy 를 부르는 것뿐).
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v90'
VER = os.environ.get('VER', '90')
URL = os.environ.get('URL', 'http://127.0.0.1:8790/?v=%s' % VER)
TIER = os.environ.get('TIER', 'top')
WINP = float(os.environ.get('WINP', '0.70' if TIER == 'top' else '0.20'))
SEASONS = int(os.environ.get('SEASONS', '5'))
OUT = os.environ.get('OUT', '%s/evidence/sim_v90_%s.json' % (ROOT, TIER))
SPEND = os.environ.get('SPEND', '0') == '1'      # 시설 강화·전지훈련 등 '플레이어 지출'을 흉내낸다
PLAY = os.environ.get('PLAY', '0') == '1'        # 동문회 후원 요청 + 주간 미션 보상(기여형 플레이)

FORCE = r"""
(p) => {
  window.__winP = p; window.__forced = { w: 0, l: 0 };
  if (!window.__qgOrig) window.__qgOrig = quickGame;
  window.quickGame = function (a, h) {
    const r = window.__qgOrig(a, h);
    if (a === MY || h === MY) {
      const win = Math.random() < window.__winP;
      const me = win ? 4 + ((Math.random() * 4) | 0) : (Math.random() * 4) | 0;
      const op = win ? (Math.random() * 3) | 0 : me + 1 + ((Math.random() * 3) | 0);
      window.__forced[win ? 'w' : 'l']++;
      return { aw: op, hm: me };      /* seasonQuickMy 는 quickGame(상대, MY) — MY 가 home */
    }
    return r;
  };
  return true;
}
"""

SEASON_JS = r"""
(args) => {
  const d = SEASON.d, rows = [], notes = [];
  const PLAY = !!args.play;
  const start = { season: seasonNo(), funds: CLUB.funds, fame: CLUB.fame | 0, gp: d.gp | 0, rec: Object.assign({}, CLUB.rec),
                  gate: null, upkeep: clubUpkeep(), wkOps: weekOpsInfo().total, facSum: facSum(), n: clubTotal() };
  const act = { fund: 0, mis: 0, fundN: 0, train: 0, xp: 0 };
  /* 실제 플레이 루프 흉내 — 빠른 시뮬 뒤에 **경기 경험치(gameXpGrowth)** 와 **주간 훈련(runTraining)** 을 태운다.
     v89 시뮬은 이 둘을 빼고 돌려 성장이 0 이었다(그래서 로스터가 매 시즌 C 로 내려앉았다). */
  if (!window.__qboxWrap) {
    window.__qboxWrap = 1;
    window.__sbOrig = window.statApplyBox;
    window.statApplyBox = function (bb, pb) { window.__qbox = { bb: bb, pb: pb }; return window.__sbOrig(bb, pb); };
  }
  let guard = 0, b0 = seasonBlock(d) ? seasonBlock(d).id : '';
  while (d.phase !== 'done' && guard++ < 120) {
    const before = CLUB.funds;
    const r = seasonQuickMy();
    if (!r) { notes.push('break:no-match gp=' + d.gp + ' phase=' + d.phase); break; }
    let wk = null; try { wk = weekOpsTick(); } catch (e) { notes.push('wkErr:' + e); }
    /* ① 경기 경험치 — 방금 경기의 박스스코어로 성장 판정 */
    try {
      if (window.__qbox) {
        const kB = st.bbox, kP = st.pbox;
        st.bbox = {}; st.bbox[MY] = JSON.parse(JSON.stringify(window.__qbox.bb || {}));
        st.pbox = {}; st.pbox[MY] = JSON.parse(JSON.stringify(window.__qbox.pb || []));
        gameXpGrowth({});
        st.bbox = kB; st.pbox = kP;
        window.__qbox = null; act.xp++;
      }
    } catch (e) { notes.push('xpErr:' + e); }
    /* ② 주간 훈련(남은 횟수가 있으면 1회) */
    try { if (CLUB.train && CLUB.train.left > 0) { const tr = runTraining(); if (tr) act.train++; } } catch (e) { notes.push('trErr:' + e); }
    /* 기여형 플레이(선택): 동문회 후원 요청 + 주간 미션 보상 받기 */
    if (PLAY) {
      const f0 = CLUB.funds;
      try { const o = opsFund(); if (o && o.ok) act.fundN++; } catch (e) {}
      try { const got = misClaimAll(); if (got && got.length) act.mis += got.length; } catch (e) {}
      act.fund += (CLUB.funds - f0);
    }
    rows.push({ gp: d.gp | 0, type: r.type, block: r.block, opp: TEAMS[r.opp] ? TEAMS[r.opp].name : r.opp,
      ms: r.ms, os: r.os, w: r.ms > r.os,
      dF: +(CLUB.funds - before).toFixed(1), funds: +CLUB.funds.toFixed(1), fame: CLUB.fame | 0,
      prize: r.prize ? r.prize.name : null, pfund: r.prize ? r.prize.fund : 0,
      wkOps: wk ? wk.total : 0 });
    const nb = seasonBlock(d) ? seasonBlock(d).id : '';
    if (nb !== b0) { b0 = nb; }
  }
  /* 시즌 동안의 지출 내역(ledger 은 새 시즌에 비워진다) */
  const led = (CLUB.ledger || []).slice(-60);
  const end = { season: seasonNo(), funds: CLUB.funds, fame: CLUB.fame | 0, gp: d.gp | 0, phase: d.phase,
                rec: { w: d.rec[MY].w, l: d.rec[MY].l }, tourHist: (d.tourHist || []).map(x => x.name + ':' + (x.stage || x.out || '')),
                prizes: (d.prizes || []).map(x => x.name + '+' + x.fund), champion: d.champion === MY };
  return { start: start, end: end, rows: rows, notes: notes, ledger: led, act: act };
}
"""


async def tap(page, sel, wait=400):
    loc = page.locator(sel).first
    await loc.scroll_into_view_if_needed(timeout=7000)
    await loc.click(timeout=9000)
    await page.wait_for_timeout(wait)


async def close_tut(page):
    for _ in range(10):
        if await page.evaluate("() => { const el=document.getElementById('mgrTut'); return !el || el.classList.contains('hidden'); }"):
            return True
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(200)
    return False


async def clear_modal(page):
    for _ in range(6):
        if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
            return True
        for sel in ('[data-repev="ok"]', '[data-repclose]', '[data-mkclose]', '#mFoot .mkGo'):
            if await page.locator(sel).count():
                try:
                    await page.locator(sel).first.click(timeout=2000)
                    await page.wait_for_timeout(220)
                    break
                except Exception:
                    pass
        else:
            await page.evaluate("() => { try { closeModal(); } catch(e){} }")
            await page.wait_for_timeout(200)
    return True


async def main():
    LOG = []
    out = {'tier': TIER, 'winp': WINP, 'seasons': SEASONS, 'spend': SPEND, 'runs': []}
    async with async_playwright() as pw:
        br = await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR')
        await ctx.route('**/sw.js*', lambda route: route.fulfill(status=200, content_type='application/javascript', body='/*qa*/'))
        page = await ctx.new_page()
        page.on('pageerror', lambda e: LOG.append('pageerror:' + str(e)[:300]))
        page.on('console', lambda m: LOG.append('console:' + m.text[:200]) if m.type == 'error' else None)
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.evaluate("() => { try { localStorage.clear(); localStorage.setItem('kbb5_intro_v1','1'); } catch(e){} }")
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1200)
        await tap(page, '#tsNew', 700)
        for _ in range(4):
            await tap(page, '#introNext', 380)
        for sel, w in [('[data-school="4"]', 240), ('[data-act="next"]', 280), ('[data-act="d16"]', 240),
                       ('[data-act="dp"]', 240), ('[data-act="make"]', 2200)]:
            await tap(page, sel, w)
        await close_tut(page)
        await clear_modal(page)
        await page.wait_for_timeout(500)
        base = await page.evaluate("""() => ({ school: CLUB.name, funds: CLUB.funds, fame: CLUB.fame,
          upkeep: clubUpkeep(), wk: weekOpsInfo(), gate: clubIncome === undefined ? null : null,
          facs: facSum(), n: clubTotal(), season: seasonNo() })""")
        out['club'] = base
        print('club', json.dumps(base, ensure_ascii=False), flush=True)
        await page.evaluate(FORCE, WINP)

        await page.evaluate(r'''() => {
          window.__dist90 = () => {
            const all = CLUB.bat.concat(CLUB.pit);
            const ovr = all.map(p => p.ovr).sort((a, b) => b - a);
            const band = o => o >= 80 ? 'S' : o >= 73 ? 'A' : o >= 65 ? 'B' : 'C';
            const cnt = { S: 0, A: 0, B: 0, C: 0 };
            all.forEach(p => { cnt[band(p.ovr)]++; });
            const line = (CLUB.lineup || []).map(e => (findP1(e.pid) || {}).ovr | 0).filter(Boolean);
            const sp = (findP1(CLUB.starter) || {}).ovr | 0;
            const aw = all.map(p => p.awaken | 0);
            return { n: all.length, cnt: cnt, top: ovr.slice(0, 6), median: ovr[Math.floor(ovr.length / 2)] | 0,
              lineAvg: line.length ? Math.round(line.reduce((a, b) => a + b, 0) / line.length * 10) / 10 : 0,
              starter: sp, awaken2: aw.filter(x => x >= 2).length, awaken1: aw.filter(x => x === 1).length,
              grade: all.map(p => gradeNum(p)) };
          };
          return true;
        }''')
        for sn in range(SEASONS):
            await clear_modal(page)
            # 비시즌: 중학부·스카우트는 건드리지 않는다(자금 영향 없음) — 바로 새 시즌/시즌 진행
            st = await page.evaluate("() => ({ phase: SEASON.d.phase, gp: SEASON.d.gp, season: seasonNo(), funds: CLUB.funds })")
            if sn > 0:
                st = await page.evaluate("() => ({ phase: SEASON.d.phase, gp: SEASON.d.gp, season: seasonNo(), funds: CLUB.funds })")
            if st['phase'] == 'done':
                await page.evaluate("() => { try { startNewSeason(); } catch(e) { return String(e); } }")
                await page.wait_for_timeout(400)
                await clear_modal(page)
            if sn > 0 and SPEND:
                # 플레이어 지출 흉내: 시설 1칸 강화(가능한 것 중 가장 싼) + 동계 전지훈련(가능하면)
                spent = await page.evaluate("""() => {
                  const out = [];
                  const f0 = CLUB.funds;
                  const f = FACS.map(x => x.k).filter(k => facLv(k) < 5 && UP_COST[facLv(k)] <= (CLUB.funds || 0))
                    .sort((a, b) => UP_COST[facLv(a)] - UP_COST[facLv(b)])[0];
                  try { if (f) { upgradeFac(f); out.push('fac:' + f + '-' + UP_COST[facLv(f)]); } } catch (e) { out.push('facErr:' + e); }
                  return { spent: +(f0 - CLUB.funds).toFixed(1), out: out, funds: CLUB.funds };
                }""")
                out.setdefault('spend', []).append(spent) if isinstance(out.get('spend'), list) else out.__setitem__('spend', [spent])
            r = await page.evaluate(SEASON_JS, {'play': PLAY})
            r['dist'] = await page.evaluate("() => window.__dist90()")
            out['runs'].append(r)
            print('=== season %s gp=%s rec=%s funds %.0f→%.0f fame %s→%s champion=%s' % (
                r['end']['season'], r['end']['gp'], r['end']['rec'], r['start']['funds'], r['end']['funds'],
                r['start']['fame'], r['end']['fame'], r['end']['champion']), flush=True)
            for x in r['rows']:
                if x['type'] != 'reg' or x['prize']:
                    print('   %3d %-4s %-10s %d:%d %s dF=%+.0f prize=%s' % (x['gp'], x['type'], x['block'], x['ms'], x['os'],
                          'W' if x['w'] else 'L', x['dF'], x['prize']), flush=True)
            print('   dist %s' % json.dumps(r.get('dist'), ensure_ascii=False), flush=True)
            print('   sum dF=%+.0f  act=%s  notes=%s' % (
                sum(x['dF'] for x in r['rows']), r.get('act'), r['notes']), flush=True)
        out['log'] = LOG[-40:]
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('saved', OUT, flush=True)
        await br.close()


asyncio.run(main())
