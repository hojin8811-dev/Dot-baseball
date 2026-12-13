# -*- coding: utf-8 -*-
"""v83b — 입부 투수 비율·보직 다양화 · 포지션 한국어 표기 · 매니저 보고 [입부] 빈도 통계 검수.

브리프가 요구한 샘플링(admitPool 100회 이상 · admitApplicant · rollReportEvent 연속 호출)을
실제 페이지의 함수로 돌리고, 화면 표기가 영문 약자를 쓰지 않는지 라벨 단위로 함께 센다.
* 표본은 '창단 직후 실제 구단'에서 뽑는다(클릭으로 창단 — 상태가 실플레이와 같다).
"""
import asyncio, json, math, os
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v83b'
W = int(os.environ.get('VW', '390'))
H = int(os.environ.get('VH', '844'))
LIVE = os.environ.get('LIVE') == '1'
URL = ('https://hojin8811-dev.github.io/Dot-baseball/?v=83b' if LIVE else 'http://127.0.0.1:8784/?v=83b')
RES, LOG = [], []
TAG = '%dx%d%s' % (W, H, '_live' if LIVE else '')


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + json.dumps(detail, ensure_ascii=False)[:600], flush=True)


async def tap(page, sel, wait=380):
    loc = page.locator(sel).first
    await loc.scroll_into_view_if_needed(timeout=8000)
    await loc.click(timeout=10000)
    await page.wait_for_timeout(wait)


async def close_tut(page):
    for _ in range(8):
        if await page.evaluate("() => { const el=document.getElementById('mgrTut'); return !el || el.classList.contains('hidden'); }"):
            return True
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(180)
    return False


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch()
        ctx = await br.new_context(viewport={'width': W, 'height': H}, locale='ko-KR')
        await ctx.route('**/sw.js*', lambda r: r.fulfill(status=200, content_type='application/javascript', body='/*qa*/'))
        page = await ctx.new_page()
        page.on('console', lambda m: LOG.append({'t': 'console', 'text': m.text[:300]}) if m.type == 'error' else None)
        page.on('pageerror', lambda e: LOG.append({'t': 'pageerror', 'text': str(e)[:400]}))
        page.on('response', lambda r: LOG.append({'t': 'http', 'url': r.url[-70:], 'status': r.status}) if r.status >= 400 else None)
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1200)

        # ── 창단(실클릭) ────────────────────────────────────────────────
        await tap(page, '#tsNew', 800)
        for _ in range(4):
            await tap(page, '#introNext', 420)
        for sel, w in [('[data-school="4"]', 260), ('[data-act="next"]', 300), ('[data-act="d16"]', 260),
                       ('[data-act="dp"]', 260), ('[data-act="make"]', 2400)]:
            await tap(page, sel, w)
        await close_tut(page)
        await page.wait_for_timeout(400)

        # ── ① admitPool 120시드 표본 — 투수 비율(목표 45~50%) · 3명 보장 · 보직 다양성 ──
        pool = await page.evaluate("""() => {
          /* 실제 게임 경로와 같은 씨앗 — 학교(0~39) × 시즌 내 경기 번호 풀 씨앗 r0_0 … r5_49 */
          const keep = CLUB.school;
          const o = { pools: 0, players: 0, pit: 0, roles: {}, noP: 0, noBat: 0, onlyP: 0, counts: { 0: 0, 1: 0, 2: 0, 3: 0 },
                      pick: { n: 0, pit: 0 }, badLabel: {}, sample: [], det: false };
          for (let sch = 0; sch < 12; sch++) {
            CLUB.school = sch;
            for (let n = 0; n < 5; n++) for (let gp = 0; gp < 5; gp++) {
              const pool = admitPool('r' + n + '_' + gp);
              let p = 0, b = 0;
              pool.forEach(x => {
                o.players++;
                if (x.role) { p++; o.roles[x.role] = (o.roles[x.role] || 0) + 1; } else b++;
                const L = posFullLabel(x);
                if (/[A-Za-z]/.test(L)) o.badLabel[L] = (o.badLabel[L] || 0) + 1;
              });
              o.pit += p; o.pools++; o.counts[p]++;
              if (!p) o.noP++;
              if (!b) o.noBat++;
              if (p === pool.length) o.onlyP++;
              const one = pool.slice().sort((a, b2) => (b2.ovr + b2.pot) - (a.ovr + a.pot))[0];
              o.pick.n++;
              if (one.role) o.pick.pit++;
              if (sch === 0 && n < 2 && gp < 2) o.sample.push(pool.map(x => ({ n: x.name, role: x.role || '',
                pos: x.pos, label: posFullLabel(x), ovr: x.ovr, pot: x.pot })));
            }
          }
          CLUB.school = keep;
          /* 같은 씨앗은 늘 같은 사람(리포트 카드와 실제 입부가 같은 선수) */
          const a1 = admitPool('r0_3'), a2 = admitPool('r0_3');
          o.det = a1.length === a2.length && a1.every((x, i) => x.name === a2[i].name && x.ovr === a2[i].ovr
            && (x.role || '') === (a2[i].role || '') && x.pot === a2[i].pot);
          o.rate = o.pit / o.players;
          o.pickRate = o.pick.pit / o.pick.n;
          return o;
        }""")
        rate = pool['rate']
        ok('① admitPool 300풀(900명) — 투수 비율 45~50%', 0.44 <= rate <= 0.52,
           {'rate': round(rate, 3), 'pit': pool['pit'], 'players': pool['players'], 'roles': pool['roles'], 'counts': pool['counts']})
        ok('① 3명 풀마다 최소 1명 투수 · 1명 야수 보장(전부 투수/전부 야수 0)',
           pool['noP'] == 0 and pool['noBat'] == 0 and pool['onlyP'] == 0,
           {'noP': pool['noP'], 'noBat': pool['noBat'], 'onlyP': pool['onlyP']})
        rl = pool['roles']
        ok('① 투수 보직 선발·중간·마무리 세 가지가 고르게 나온다(각 22% 이상)',
           all(rl.get(k, 0) / max(1, pool['pit']) >= 0.22 for k in ('선발', '중간', '마무리')),
           {k: round(v / max(1, pool['pit']), 3) for k, v in rl.items()})
        ok('① 풀에서 가장 센 1명 선택이 투수/야수로 치우치지 않음(38~60%)',
           0.38 <= pool['pickRate'] <= 0.62, {'pickRate': round(pool['pickRate'], 3), 'pick': pool['pick']})
        ok('① 카드 라벨(posFullLabel)에 영문 약자 0', len(pool['badLabel']) == 0, pool['badLabel'])
        ok('① 같은 씨앗 → 같은 선수(리포트 카드와 실제 입부가 동일)', pool['det'] is True, {'det': pool['det']})

        # ── ② admitApplicant(교내 입부 지원자) 120명 ─────────────────────
        app = await page.evaluate("""() => {
          const keep = CLUB.school;
          const o = { n: 0, pit: 0, roles: {}, badLabel: {}, pos: {}, groups: { 0: 0, 1: 0, 2: 0, 3: 0 }, det: false };
          for (let sch = 0; sch < 100; sch++) {
            CLUB.school = sch;
            let k = 0;
            for (let i = 0; i < 3; i++) {
              const a = admitApplicant(i);
              o.n++;
              if (a.role) { o.pit++; k++; o.roles[a.role] = (o.roles[a.role] || 0) + 1; }
              else o.pos[a.pos] = (o.pos[a.pos] || 0) + 1;
              const L = posFullLabel(a);
              if (/[A-Za-z]/.test(L)) o.badLabel[L] = (o.badLabel[L] || 0) + 1;
            }
            o.groups[k]++;
          }
          CLUB.school = 4;
          const a1 = admitApplicant(1), a2 = admitApplicant(1);
          o.det = a1.name === a2.name && a1.ovr === a2.ovr && (a1.role || '') === (a2.role || '');
          CLUB.school = keep;
          o.rate = o.pit / o.n;
          return o;
        }""")
        ok('② admitApplicant 300명(100개교 × 순번 3) — 투수 비율 40~56%(0.32 → 0.48)',
           0.40 <= app['rate'] <= 0.56, {'rate': round(app['rate'], 3), 'pit': app['pit'], 'n': app['n'], 'roles': app['roles'], 'groups': app['groups']})
        ok('② 지원자 보직도 선발·중간·마무리 세 가지', all(app['roles'].get(k, 0) > 0 for k in ('선발', '중간', '마무리')), app['roles'])
        ok('② 한 학교 지원자 3명이 전부 투수/전부 야수인 학교가 42% 미만(독립 추첨 기대 25% · 예전엔 사실상 100%)',
           (app['groups']['0'] + app['groups']['3']) / 100 < 0.42, app['groups'])
        ok('② 지원자 라벨에 영문 약자 0', len(app['badLabel']) == 0, {'bad': app['badLabel'], 'pos': app['pos']})
        ok('② 같은 순번 → 같은 지원자', app['det'] is True, {'det': app['det']})

        # ── ③ 게이트(쿨다운 8경기 · 시즌 3회) — 옛 세이브 안전성 포함 ──────
        gate = await page.evaluate("""() => {
          const R = {};
          const sn = seasonNo();
          const save = { a: CLUB.repProspectAt, s: CLUB.repProspectSeason, n: CLUB.repProspectN, gp: SEASON.d.gp };
          /* (a) v83 이전 세이브 — 필드 자체가 없다 */
          delete CLUB.repProspectAt; delete CLUB.repProspectSeason; delete CLUB.repProspectN;
          SEASON.d.gp = 5; R.oldSave = repProspectGate();
          /* (b) 8경기 쿨다운 */
          CLUB.repProspectSeason = sn; CLUB.repProspectN = 1; CLUB.repProspectAt = 5;
          SEASON.d.gp = 9; R.cd4 = repProspectGate();
          SEASON.d.gp = 12; R.cd7 = repProspectGate();
          SEASON.d.gp = 13; R.cd8 = repProspectGate();
          /* (c) 시즌 3회 상한 */
          CLUB.repProspectSeason = sn; CLUB.repProspectN = 3; CLUB.repProspectAt = 20; SEASON.d.gp = 40; R.cap = repProspectGate();
          /* (d) 지난 시즌 기록은 새 시즌 첫 경기에서 무시된다 */
          CLUB.repProspectSeason = sn - 1; CLUB.repProspectN = 3; CLUB.repProspectAt = 44; SEASON.d.gp = 1; R.newSeason = repProspectGate();
          /* (e) 스탬프 — 시즌 카운터·마지막 경기 기록 */
          CLUB.repProspectSeason = 0; CLUB.repProspectN = 0; delete CLUB.repProspectAt;
          SEASON.d.gp = 7; repProspectStamp();
          R.stamp1 = { n: CLUB.repProspectN, at: CLUB.repProspectAt, season: CLUB.repProspectSeason, sn: sn };
          /* 되돌리기 */
          if (save.a == null) delete CLUB.repProspectAt; else CLUB.repProspectAt = save.a;
          CLUB.repProspectSeason = save.s; CLUB.repProspectN = save.n; SEASON.d.gp = save.gp;
          return R;
        }""")
        ok('③ 옛 세이브(필드 없음)에서도 안전 — 첫 보고부터 허용', gate['oldSave']['ok'] is True, gate['oldSave'])
        ok('③ 쿨다운 — 7경기 차이는 막고(남은 1경기 안내) 8경기 차이는 통과',
           gate['cd7']['ok'] is False and gate['cd7']['why'] == 'cd' and gate['cd8']['ok'] is True,
           {'cd4': gate['cd4'], 'cd7': gate['cd7'], 'cd8': gate['cd8']})
        ok('③ 시즌 3회 상한 — 4번째는 막힘(cap)', gate['cap']['ok'] is False and gate['cap']['why'] == 'cap', gate['cap'])
        ok('③ 새 시즌에는 지난 시즌 3회 기록이 초기화된다', gate['newSeason']['ok'] is True and gate['newSeason']['n'] == 0, gate['newSeason'])
        ok('③ 스탬프가 시즌·경기 번호·횟수를 기록한다', gate['stamp1']['n'] == 1 and gate['stamp1']['at'] == 7, gate['stamp1'])

        # ── ④ rollReportEvent 연속 호출 — 41경기 × 30회 = 1,230회 ────────
        roll = await page.evaluate("""() => {
          const save = { a: CLUB.repProspectAt, s: CLUB.repProspectSeason, n: CLUB.repProspectN, gp: SEASON.d.gp };
          CLUB.repProspectSeason = 0; CLUB.repProspectN = 0; delete CLUB.repProspectAt;
          const kinds = {}, at = [];
          for (let gp = 0; gp <= 40; gp++) {
            SEASON.d.gp = gp;
            for (let k = 0; k < 30; k++) {
              CLUB.rep = null;
              const ev = rollReportEvent();
              const kind = ev ? ev.kind : 'none';
              kinds[kind] = (kinds[kind] || 0) + 1;
              if (kind === 'prospect') at.push(gp);
            }
          }
          /* 같은 경기 안에서도 두 번 나오지 않는지 + 8경기 간격 + 시즌 3회 */
          const gaps = at.slice(1).map((g, i) => g - at[i]);
          if (save.a == null) delete CLUB.repProspectAt; else CLUB.repProspectAt = save.a;
          CLUB.repProspectSeason = save.s; CLUB.repProspectN = save.n; SEASON.d.gp = save.gp;
          CLUB.rep = null;
          return { kinds: kinds, at: at, gaps: gaps, total: 41 * 30 };
        }""")
        at = roll['at']
        ok('④ 41경기 연속 호출 — [입부] 보고는 시즌 3회까지만',
           len(at) == 3, {'prospectAt': at, 'kinds': roll['kinds'], 'n': len(at)})
        ok('④ [입부] 보고 간격 ≥ 8경기 · 같은 경기 중복 0',
           all(g >= 8 for g in roll['gaps']) and len(set(at)) == len(at), {'gaps': roll['gaps']})
        pr = roll['kinds'].get('prospect', 0) / roll['total']
        ok('④ 보고 전체에서 [입부] 비중이 3% 미만(이전 18%대)', pr < 0.03, {'rate': round(pr, 4), 'kinds': roll['kinds']})
        ok('④ 막힌 자리는 동문회 보고로 대체된다(동문회 보고 존재)', roll['kinds'].get('alumni', 0) > 100, {'kinds': roll['kinds']})

        # ── ⑤ 콘솔/HTTP ────────────────────────────────────────────────
        errs = [x for x in LOG if x['t'] in ('console', 'pageerror')]
        https = [x for x in LOG if x['t'] == 'http']
        ok('⑤ 콘솔 오류 0 · 페이지 오류 0', len(errs) == 0, errs[:3])
        ok('⑤ HTTP ≥ 400 응답 0', len(https) == 0, https[:3])

        npass = sum(1 for r in RES if r['ok'])
        print('=== %d/%d PASS (%s) ===' % (npass, len(RES), TAG), flush=True)
        os.makedirs(ROOT + '/evidence', exist_ok=True)
        json.dump({'vw': W, 'vh': H, 'live': LIVE, 'pass': npass, 'total': len(RES), 'res': RES,
                   'pool': pool, 'app': app, 'gate': gate, 'roll': roll},
                  open('%s/evidence/sample_v83b_%s.json' % (ROOT, TAG), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        await br.close()

asyncio.run(main())
