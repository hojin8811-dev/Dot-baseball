# -*- coding: utf-8 -*-
"""v84 금남고 검수 — `python3 tools/check_v84.py`(로컬 8790 서버 / `LIVE=1` 라이브 · VW/VH 화면 크기 · ROOT 증거 폴더)

v84 금남고 검수 — ① 버전 ② 데이터 정합(128개교 · 16조×8교 · 엠블럼 1:1 · 금남고 항목)
③ 창단 화면에서 금남고가 실제로 검색·선택되는지(실클릭) ④ 창단 후 홈·조·세이브
⑤ 실경기 1회 완주 ⑥ 콘솔·HTTP·가로 넘침
"""
import asyncio, json, os, re, sys
from playwright.async_api import async_playwright

ROOT = os.environ.get('ROOT', '/workspace/work-kbb-v84')
W = int(os.environ.get('VW', '390'))
H = int(os.environ.get('VH', '844'))
LIVE = os.environ.get('LIVE') == '1'
PORT = os.environ.get('PORT', '8790')
URL = ('https://hojin8811-dev.github.io/Dot-baseball/?v=84' if LIVE else 'http://127.0.0.1:%s/?v=84' % PORT)
SHOTS = ROOT + '/shots'
os.makedirs(SHOTS, exist_ok=True)
RES, LOG = [], []
_n = [0]
TAG = '%dx%d%s' % (W, H, '_live' if LIVE else '')


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + json.dumps(detail, ensure_ascii=False)[:700], flush=True)


async def shot(page, name):
    _n[0] += 1
    p = '%s/v84-%03d-%s-%s.png' % (SHOTS, _n[0], name, TAG)
    await page.screenshot(path=p, animations='allow')
    return p


async def tap(page, sel, wait=400, nth=0):
    loc = page.locator(sel).nth(nth)
    await loc.scroll_into_view_if_needed(timeout=8000)
    await loc.click(timeout=12000)
    await page.wait_for_timeout(wait)


async def clear_modal(page):
    for _ in range(6):
        try:
            if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
                return True
            await page.evaluate("() => { try { closeModal(); } catch(e){} }")
        except Exception:
            pass
        await page.wait_for_timeout(200)
    return True


async def close_tut(page):
    for _ in range(8):
        try:
            if await page.evaluate("() => { const el=document.getElementById('mgrTut'); return !el || el.classList.contains('hidden'); }"):
                return True
            await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        except Exception:
            pass
        await page.wait_for_timeout(180)
    return False


async def end_wait(page, limit=520):
    """실경기 완주 — 웹툰 컷·승부처·일시정지에서 실제 버튼을 누른다."""
    for _ in range(int(limit / 2)):
        try:
            s = await page.evaluate("() => ({ over: !!st.over, started: !!st.started, inn: st.inning, paused: !!st.paused })")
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
                        except Exception:
                            pass
                    await page.wait_for_timeout(420)
                    continue
            except Exception:
                pass
            if s['paused']:
                try:
                    await page.locator('#btnPause2').click(timeout=1500)
                except Exception:
                    pass
            try:
                if await page.locator('#caPass').count() and await page.locator('#caPass').is_visible():
                    await page.locator('#caPass').click(timeout=1500)
                    await page.wait_for_timeout(260)
                    continue
            except Exception:
                pass
        except Exception:
            pass
        await page.wait_for_timeout(900)
    try:
        return False, await page.evaluate("() => ({ over: !!st.over, started: !!st.started, inn: st.inning })")
    except Exception:
        return False, {}


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                   is_mobile=True, has_touch=True, locale='ko-KR')
        await ctx.route('**/sw.js*', lambda r: r.fulfill(status=200, content_type='application/javascript', body='/*qa*/'))
        page = await ctx.new_page()
        page.on('console', lambda m: LOG.append({'t': 'console', 'text': m.text[:300]}) if m.type == 'error' else None)
        page.on('pageerror', lambda e: LOG.append({'t': 'pageerror', 'text': str(e)[:400]}))
        page.on('response', lambda r: LOG.append({'t': 'http', 'url': r.url[-80:], 'status': r.status}) if r.status >= 400 else None)
        await page.goto(URL, wait_until='load', timeout=90000)
        await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1500)

        # ── ⓪ 버전 ─────────────────────────────────────────────
        v = await page.evaluate("""() => ({ t: document.title, brand: (document.querySelector('.brand i')||{}).textContent,
            kick: (document.querySelector('.tsKick i')||{}).textContent,
            hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
        ok('⓪ v84 표기(문서 제목·헤더 배지·타이틀) · 가로 넘침 0',
           'v84' in (v['t'] or '') and v['brand'] == 'v84' and v['kick'] == 'v84' and v['hOver'] == 0, v)
        await shot(page, 'title')

        # ── ① 데이터 정합 ───────────────────────────────────────
        d = await page.evaluate("""() => {
          const S = HS_SCHOOLS;
          const ids = S.map(s => s.i), embs = S.map(s => s.e);
          const gsz = HS_GROUPS.map(g => g.length);
          const mine = S.find(s => s.n === '금남고');
          const home = S.find(s => s.n === '전남고');
          const txt = document.body.innerText;
          return {
            n: S.length, uniqI: new Set(ids).size, minI: Math.min(...ids), maxI: Math.max(...ids),
            uniqE: new Set(embs).size, eBad: embs.filter(x => !(x >= 1 && x <= 128)).length,
            groups: HS_GROUPS.length, gsz: gsz, groupName16: GROUP_NAMES[15],
            mine: mine || null, homeStill: !!home,
            fieldsOk: S.every(s => s.i && s.n && s.r && s.c && s.c2 && s.m && s.e && s.k && s.g &&
              s.st > 0 && s.st < 1 && s.d && s.d.length >= 30 && Array.isArray(s.sy) && s.sy.length),
            descLens: [Math.min(...S.map(s=>s.d.length)), Math.max(...S.map(s=>s.d.length))],
            descDup: S.length - new Set(S.map(s => s.d)).size,
            regionHasGyeongnam: HS_REGIONS.indexOf('경남') >= 0,
            cntText: (txt.match(/128개교/g) || []).length,
            has129: /12[9]개교|129개/.test(txt),
            teamAI: (TEAMS['h127'] || null) ? { name: TEAMS['h127'].name, mascot: TEAMS['h127'].mascot,
              city: TEAMS['h127'].city, group: TEAMS['h127'].group, n: TEAMS['h127'].lineup.length + TEAMS['h127'].bench.length + TEAMS['h127'].rotation.length + TEAMS['h127'].bullpen.length,
              str: TEAMS['h127'].str, color: TEAMS['h127'].color } : null,
            emblemUrl: hsLogoUrl(127), styleLine: teamColorLine(127), desc: schoolDesc(127),
            keys: seasonKeys().length
          };
        }""")
        ok('① HS_SCHOOLS 128개교 · 번호 1~128 중복 0', d['n'] == 128 and d['uniqI'] == 128 and d['minI'] == 1 and d['maxI'] == 128,
           {'n': d['n'], 'uniqI': d['uniqI'], 'min': d['minI'], 'max': d['maxI']})
        ok('① 16개 조 × 8개교 = 128 (조 크기 전부 8)', d['groups'] == 16 and d['gsz'] == [8] * 16, d['gsz'])
        ok('① 16조 이름 = 전국 와일드카드조', d['groupName16'] == '전국 와일드카드조', d['groupName16'])
        ok('① 엠블럼 128장 1:1 (중복 0 · 1~128)', d['uniqE'] == 128 and d['eBad'] == 0, {'uniqE': d['uniqE'], 'bad': d['eBad']})
        ok('① 모든 학교 항목 필수 필드(i·n·r·c·c2·m·e·k·g·st·d·sy) 채움', bool(d['fieldsOk']), d['fieldsOk'])
        ok('① 설명 길이 30~70자 · 서로 중복 0', d['descLens'][0] >= 30 and d['descLens'][1] <= 70 and d['descDup'] == 0,
           {'len': d['descLens'], 'dup': d['descDup']})
        mine = d['mine'] or {}
        ok('① 금남고 = 경남 · 지리산표범 · 현역 · 16조(전국 와일드카드조) · 엠블럼 hs_117',
           mine.get('r') == '경남' and mine.get('m') == '지리산표범' and mine.get('k') == '현역'
           and mine.get('g') == 16 and mine.get('e') == 117 and mine.get('i') == 127
           and mine.get('sy') == ['smallball', 'grounder'],
           {k: mine.get(k) for k in ('i', 'n', 'r', 'm', 'e', 'k', 'g', 'gn', 'st', 'sy')})
        ok('① 옛 자리(전남고)는 목록에서 빠짐', d['homeStill'] is False, d['homeStill'])
        ok('① 경남 권역 칩 유지', d['regionHasGyeongnam'], d['regionHasGyeongnam'])
        ok('① 화면 문구 128개교 유지 · 129 표기 0', d['cntText'] >= 1 and d['has129'] is False, {'cnt': d['cntText'], '129': d['has129']})
        ok('① AI 구단 h127 = 금남고(선수 18명 = 128개교 공통 구성 · 전력 .44 · 16조)', bool(d['teamAI']) and d['teamAI']['name'] == '금남고'
           and d['teamAI']['n'] == 18 and abs(d['teamAI']['str'] - 0.44) < 1e-9 and d['teamAI']['group'] == 16, d['teamAI'])
        ok('① 금남고 엠블럼 URL = assets/hs/hs_117.webp', d['emblemUrl'].endswith('hs/hs_117.webp'), d['emblemUrl'])
        ok('① 리그 참가 키 128개 유지', d['keys'] == 128, d['keys'])
        ok('① 금남고 팀 컬러 한 줄 · 설명 노출', '작전' in (d['styleLine'] or '') and '지리산' in (d['desc'] or ''),
           {'line': d['styleLine'], 'desc': d['desc']})

        # ── ② 창단 화면 — 검색 후 실클릭 ─────────────────────────
        await tap(page, '#tsNew', 900)
        for _ in range(5):
            try:
                await tap(page, '#introNext', 400)
            except Exception:
                break
        await page.wait_for_timeout(500)
        await page.fill('#schQ', '금남')
        await page.wait_for_timeout(500)
        rows = await page.evaluate("""() => ({ n: document.querySelectorAll('#cwBody .schRow').length,
            txt: [...document.querySelectorAll('#cwBody .schRow')].map(b => b.innerText.replace(/\\s+/g, ' ').trim()),
            cnt: (document.querySelector('#cwBody .schSearch .cnt') || {}).textContent })""")
        ok('② "금남" 검색 → 금남고 1행 노출 · 개교 수 128개교',
           rows['n'] == 1 and '금남고' in rows['txt'][0] and '경남' in rows['txt'][0] and '128개교' in (rows['cnt'] or ''),
           rows)
        await shot(page, 'search-geumnam')
        await tap(page, '[data-school="127"]', 500)
        sel = await page.evaluate("""() => ({ txt: document.getElementById('cwBody').innerText.replace(/\\s+/g, ' ').trim(),
            foot: document.getElementById('cwFoot').innerText.replace(/\\s+/g, ' ').trim(), school: wz.school,
            emblem: (document.querySelector('#cwBody .tbadge.big img') || {}).src || '',
            hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
        ok('② 선택 카드에 금남고 · 경남 · 지리산표범 · 조(기타 1조) · 설명',
           all(k in sel['txt'] for k in ('금남고', '경남', '지리산표범', '기타 1조', '섬진강'))
           and sel['school'] == 127 and '금남고' in sel['foot'], {'txt': sel['txt'][:300], 'school': sel['school']})
        ok('② 선택 카드 엠블럼 = hs_117 · 가로 넘침 0', sel['emblem'].endswith('hs/hs_117.webp') and sel['hOver'] == 0,
           {'emblem': sel['emblem'], 'hOver': sel['hOver']})
        await shot(page, 'selected-geumnam')

        # ── ③ 창단(금남고로 실제 창단) ───────────────────────────
        for s_, w_ in [('[data-act="next"]', 400), ('[data-act="d16"]', 320), ('[data-act="dp"]', 320), ('[data-act="make"]', 2600)]:
            await tap(page, s_, w_)
        await close_tut(page)
        await clear_modal(page)
        await page.wait_for_timeout(600)
        club = await page.evaluate("""() => ({ school: CLUB.school, name: CLUB.name, abbr: CLUB.abbr,
            grp: myGroupName(), gidx: myGroupIdx(), roster: CLUB.bat.length + CLUB.pit.length,
            head: (document.querySelector('.vhTeam') || document.querySelector('.vhSub') || {}).innerText || '',
            keys: seasonKeys().length, myKeys: groupKeys(15).length, hasMe: groupKeys(15).indexOf(MY) >= 0,
            logo: (document.getElementById('brandLogo') || {}).src || '' })""")
        ok('③ 창단 후 CLUB.school = 127 · 구단명 금남고 · 전국 와일드카드조',
           club['school'] == 127 and '금남고' in (club['name'] or '') and club['grp'] == '전국 와일드카드조'
           and club['gidx'] == 15, {k: club[k] for k in ('school', 'name', 'abbr', 'grp', 'gidx', 'roster')})
        ok('③ 창단 후에도 참가 학교 128 · 내 조 8개교(내 구단 포함)', club['keys'] == 128 and club['myKeys'] == 8 and club['hasMe'],
           {'keys': club['keys'], 'myKeys': club['myKeys'], 'hasMe': club['hasMe']})
        ok('③ 정원 25명(야수 15 + 투수 10)', club['roster'] == 25, club['roster'])
        await shot(page, 'home-after-create')

        # ── ④ 실경기 1회 완주 ────────────────────────────────────
        await clear_modal(page)
        await tap(page, '#hubTabs button[data-tab="dash"]', 600)
        await clear_modal(page)
        await page.evaluate("() => { try { showSelect(); } catch(e) { window.__selErr = String(e); } }")
        await page.wait_for_timeout(800)
        await tap(page, '#teamGrid .tcard', 500)
        if await page.locator('#btnPlay').count():
            await tap(page, '#btnPlay', 2200)
            await page.evaluate("() => { try { st.rate = 4; document.querySelectorAll('[data-rate]').forEach(b => b.classList.toggle('on', Number(b.dataset.rate) === 4)); } catch(e){} }")
            done, stt = await end_wait(page)
            res = await page.evaluate("""() => ({ over: !!st.over, inn: st.inning, score: st.score || {},
                away: (TEAMS[st.away] || {}).name || '', home: (TEAMS[st.home] || {}).name || '',
                myName: (TEAMS[MY] || {}).name || '', rate: st.rate,
                hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
            ok('④ 실경기 1회 완주(9이닝 · 콘솔 오류 없이 종료)', done and res['over'], {**res, 'state': stt})
            ok('④ 경기 상대·내 구단 이름 정상(내 구단 = 금남고 · 상대 학교 실명)',
               res['myName'] == '금남고' and (res['home'] == '금남고' or res['away'] == '금남고')
               and bool(res['away'] and res['home']), {'away': res['away'], 'home': res['home'], 'score': res['score']})
            ok('④ 경기 화면 가로 넘침 0', res['hOver'] == 0, res['hOver'])
            await shot(page, 'match-end')
            await clear_modal(page)
        else:
            ok('④ 실경기 시작 버튼(#btnPlay) 존재', False, 'btnPlay 없음')

        # ── ⑤ 세이브 → 새로고침 → 이어하기 ──────────────────────
        await page.evaluate("() => { try { saveClub(); } catch(e){} }")
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1600)
        cont = await page.evaluate("() => { const b = document.getElementById('tsContinue'); return !!b && !b.hidden; }")
        if cont:
            await tap(page, '#tsContinue', 1400)
            await close_tut(page)
            await clear_modal(page)
        back = await page.evaluate("""() => ({ school: CLUB.school, name: CLUB.name, grp: myGroupName(),
            cv: JSON.parse(localStorage.getItem('kbb5_club_v1')).v })""")
        ok('⑤ 새로고침 후 [이어하기] — 금남고 · 전국 와일드카드조 유지 · 세이브 v38',
           cont and back['school'] == 127 and '금남고' in (back['name'] or '') and back['grp'] == '전국 와일드카드조'
           and back['cv'] == 38, {'cont': cont, **back})
        await shot(page, 'reload-continue')

        # ── ⑥ 마무리 점검 ───────────────────────────────────────
        fin = await page.evaluate("""() => ({ hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth,
            maxG: SEASON_MAX_GAMES, groups: HS_GROUPS.length, n: HS_SCHOOLS.length })""")
        errs = [x for x in LOG if x['t'] in ('console', 'pageerror')]
        https = [x for x in LOG if x['t'] == 'http']
        ok('⑥ 시즌 50경기 · 16조 · 128개교 구조 유지', fin['maxG'] == 50 and fin['groups'] == 16 and fin['n'] == 128, fin)
        ok('⑥ 콘솔 오류 0 · 페이지 오류 0', len(errs) == 0, errs[:3])
        ok('⑥ HTTP ≥ 400 응답 0', len(https) == 0, https[:4])
        ok('⑥ 문서 가로 넘침 0', fin['hOver'] == 0, fin['hOver'])

        npass = sum(1 for r in RES if r['ok'])
        print('=== %d/%d PASS (%s) ===' % (npass, len(RES), TAG), flush=True)
        json.dump({'vw': W, 'vh': H, 'live': LIVE, 'pass': npass, 'total': len(RES), 'res': RES, 'log': LOG[-40:]},
                  open('%s/evidence/check_v84_%s.json' % (ROOT, TAG), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        await br.close()

asyncio.run(main())
