# -*- coding: utf-8 -*-
"""v82b 실클릭 검수 — ① 타이틀 하단 '같은 개발자의 다른 작품' 1줄(링크 2개 · target=_blank)
② 경기 승리 결과서 [결과 공유하기] ③ 시즌 결산/전국대회 우승 · 프로 지명 결과 [결과 공유하기]
④ 공유 시트 분기(navigator.share) · 클립보드 폴백 + 토스트 · 콘솔/HTTP/넘침.

모든 버튼은 실제 포인터 탭(Playwright click)으로 누른다. 경기 결과 상태만
실경기 대신 점수를 세팅해 finishGame() 을 부른다(결과서 코드 경로는 실경기와 동일).
"""
import asyncio, json, os, time
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v82b'
W = int(os.environ.get('VW', '390'))
H = int(os.environ.get('VH', '800' if os.environ.get('VW') == '360' else ('390' if os.environ.get('VW') == '844' else '844')))
TITLE_ONLY = os.environ.get('TITLE_ONLY') == '1'
LIVE = os.environ.get('LIVE') == '1'
URL = ('https://hojin8811-dev.github.io/Dot-baseball/?v=82b' if LIVE else 'http://127.0.0.1:8788/?v=82b')
SHOTS = ROOT + '/shots'
os.makedirs(SHOTS, exist_ok=True)
RES, LOG = [], []
_n = [0]
TAG = '%dx%d%s' % (W, H, '_live' if LIVE else '')


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + json.dumps(detail, ensure_ascii=False)[:420] if detail else ''), flush=True)


def hook(page):
    page.on('console', lambda m: LOG.append({'t': 'console', 'type': m.type, 'text': m.text[:300]}) if m.type == 'error' else None)
    page.on('pageerror', lambda e: LOG.append({'t': 'pageerror', 'text': str(e)[:400]}))
    page.on('requestfailed', lambda r: LOG.append({'t': 'reqfail', 'url': r.url[-70:], 'err': str(r.failure or '')[:80]})
            if 'ERR_ABORTED' not in str(r.failure or '') else None)
    page.on('response', lambda r: LOG.append({'t': 'http', 'url': r.url[-70:], 'status': r.status}) if r.status >= 400 else None)


async def shot(page, name):
    _n[0] += 1
    p = '%s/v82b-%03d-%s-%s.png' % (SHOTS, _n[0], name, TAG)
    await page.screenshot(path=p, animations='allow')
    return p


async def tap(page, sel, wait=380, nth=0):
    loc = page.locator(sel).nth(nth)
    await loc.scroll_into_view_if_needed(timeout=7000)
    await loc.click(timeout=9000)
    await page.wait_for_timeout(wait)


async def close_tut(page):
    for _ in range(10):
        if await page.evaluate("() => { const el=document.getElementById('mgrTut'); return !el || el.classList.contains('hidden'); }"):
            return True
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(250)
    return False


async def clear_modal(page):
    for _ in range(3):
        if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
            return True
        await page.evaluate("() => { try { closeModal(); } catch(e){} }")
        await page.wait_for_timeout(220)
    return not await page.evaluate("() => document.getElementById('modal').classList.contains('show')")


async def dismiss_modals(page):
    """경기 후 매니저 보고 모달(이벤트 선택 포함)을 실제 버튼으로 닫는다."""
    for _ in range(8):
        if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
            return True
        clicked = False
        for sel in ('[data-repev="ok"]', '[data-repclose]', '#mFoot .mkGo[data-act="newseason"]', '[data-mkclose]', '#mFoot .mkGo'):
            if await page.locator(sel).count():
                try:
                    await page.locator(sel).first.click(timeout=2500)
                    await page.wait_for_timeout(400)
                    clicked = True
                    break
                except Exception:
                    pass
        if not clicked:
            await page.evaluate("() => { try { closeModal(); } catch(e){} }")
            await page.wait_for_timeout(250)
    return not await page.evaluate("() => document.getElementById('modal').classList.contains('show')")


async def start_match(page):
    """홈 [플레이 볼] → 오늘의 마운드 → [이대로 경기 시작] (실클릭)"""
    await dismiss_modals(page)
    for _ in range(6):
        n = await page.locator('[data-actic], #cutGo').count()
        if not n:
            break
        try:
            await page.locator('[data-actic]').first.click(timeout=1500)
        except Exception:
            break
        await page.wait_for_timeout(350)
    await tap(page, '[data-act="homeplay"]', 900)
    await clear_modal(page)
    await tap(page, '[data-act="homeplay"]', 900)
    if await page.locator('[data-mgo]').count():
        await tap(page, '[data-mgo]', 2400)
    for _ in range(10):
        s = await page.evaluate("() => ({ st: st.started, over: st.over })")
        if s['st'] and not s['over']:
            return True
        await page.wait_for_timeout(400)
    return False


async def end_match(page, mine, opp_):
    """점수만 세팅하고 finishGame() — 결과서 코드 경로는 실경기와 같다."""
    return await page.evaluate("""(sc) => {
      const opp = st.my === st.away ? st.home : st.away;
      st.score[st.my] = sc[0]; st.score[opp] = sc[1];
      try { finishGame('경기 종료'); } catch (e) { return { err: String(e) }; }
      return { over: st.over, my: st.my, away: st.away, home: st.home,
               score: { a: st.score[st.away] | 0, h: st.score[st.home] | 0 },
               ach: shareAch('match'), txt: __V82B.text('match') };
    }""", [mine, opp_])


async def arm_clip(page, stub_share=None, share_err=None):
    """클립보드 호출을 기록(+실제 writeText 도 수행). share 스텁을 주면 navigator.share 를 심는다."""
    return await page.evaluate("""(o) => {
      window.__clip = { text: null, n: 0 };
      try {
        const cb = navigator.clipboard, orig = cb && cb.writeText ? cb.writeText.bind(cb) : null;
        if (cb) cb.writeText = (t) => { window.__clip.text = t; window.__clip.n++; return orig ? orig(t) : Promise.resolve(); };
      } catch (e) {}
      window.__share = null; window.__shareErr = null;
      const tst = document.getElementById('toast'); if (tst) { tst.textContent = ''; tst.classList.remove('show'); }
      try { delete navigator.share; } catch (e) {}
      if (o && o.stub) {
        Object.defineProperty(navigator, 'share', { configurable: true, value: (d) => {
          window.__share = d;
          if (o.err === 'AbortError') { const e = new Error('cancel'); e.name = 'AbortError'; return Promise.reject(e); }
          if (o.err === 'NotAllowedError') { const e = new Error('nope'); e.name = 'NotAllowedError'; return Promise.reject(e); }
          if (o.err === 'Other') { const e = new Error('boom'); e.name = 'Error'; return Promise.reject(e); }
          return Promise.resolve();
        } });
      }
      return !!(navigator.share);
    }""", {'stub': bool(stub_share), 'err': share_err})


async def clip_state(page):
    return await page.evaluate("() => ({ clip: window.__clip || null, share: window.__share || null,\n"
                               " toast: (document.getElementById('toast') || {}).textContent || '',\n"
                               " toastOn: !!(document.getElementById('toast') || {}).classList && document.getElementById('toast').classList.contains('show') })")


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                   is_mobile=True, has_touch=True, locale='ko-KR')
        try:
            await ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
        except Exception as e:
            print('grant_permissions:', e)
        # 서비스워커는 차단 — 항상 네트워크의 최신 파일로 잰다
        async def _no_sw(route):
            # 서비스워커만 비워 둔다(콘솔 오류 없이 항상 네트워크 최신 파일 사용)
            await route.fulfill(status=200, content_type='application/javascript', body='/* blocked for QA */')
        await ctx.route('**/sw.js*', _no_sw)
        page = await ctx.new_page()
        hook(page)
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1300)

        # ── ① 타이틀 하단 교차 홍보 1줄 ───────────────────────────────
        v = await page.evaluate("() => ({ t: __V64.ver.title, brand: (document.querySelector('.brand i')||{}).textContent, x: __V82B.titleX, h: __V82B.ver })")
        ok('① v82b 버전 표기(문서 제목·헤더 배지)', v['h'] == 'v82b' and 'v82b' in (v['t'] or '') and v['brand'] == 'v82b', {'title': v['t'], 'brand': v['brand']})
        X = v['x']
        ok('① 타이틀 하단 [같은 개발자의 다른 작품] 1줄 존재', bool(X) and X['w'] > 120 and X['h'] > 10,
           {'box': None if not X else {k: X[k] for k in ('x', 'y', 'w', 'h', 'right', 'vw', 'vh', 'appW')}})
        links = (X or {}).get('links') or []
        want = [('https://hojin8811-dev.github.io/Dot-soccer/', '꼬마일레븐 FC'),
                ('https://hojin8811-dev.github.io/samgukji-jojo1/', '삼국지-꼬마영웅 난타전')]
        ok('① 링크 2개 · href 정확 · target=_blank · rel=noopener', len(links) == 2
           and all(l['href'] == w[0] and l['target'] == '_blank' and 'noopener' in (l['rel'] or '') and l['txt'].startswith(w[1])
                   for l, w in zip(links, want)), links)
        lay = await page.evaluate("""() => {
          const q = s => document.querySelector(s), R = e => e ? e.getBoundingClientRect() : null;
          const box = R(q('#titleScreen .tsX')), foot = R(q('#titleScreen .tsFoot')), acts = R(q('#titleScreen .tsActs'));
          const as = [...document.querySelectorAll('#titleScreen .tsX a')].map(R);
          const overlaps = (a, b) => !!(a && b && a.left < b.right - 0.5 && b.left < a.right - 0.5 && a.top < b.bottom - 0.5 && b.top < a.bottom - 0.5);
          const app = R(q('#app'));
          return { box: box && { t: Math.round(box.top), b: Math.round(box.bottom), l: Math.round(box.left), r: Math.round(box.right), h: Math.round(box.height) },
            footB: foot && Math.round(foot.bottom), actsB: acts && Math.round(acts.bottom),
            cross: overlaps(box, foot) || overlaps(box, acts),
            linkOverlap: overlaps(as[0], as[1]),
            insideApp: !!box && box.left >= app.left - 0.6 && box.right <= app.right + 0.6,
            inView: !!box && box.bottom <= window.innerHeight + 0.6 && box.right <= window.innerWidth + 0.6 && box.top >= -0.6,
            hOverflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
            wrapScroll: (function(){ const w = q('#titleScreen .tsWrap'); return w ? [w.scrollHeight, w.clientHeight] : null; })() };
        }""")
        ok('① 안내문·버튼과 겹침 0 · 링크끼리 겹침 0 · 화면 안 · 가로 넘침 0',
           (not lay['cross']) and (not lay['linkOverlap']) and lay['insideApp'] and lay['inView'] and lay['hOverflow'] == 0
           and (lay['wrapScroll'] is None or lay['wrapScroll'][0] <= lay['wrapScroll'][1] + 1), lay)
        await shot(page, 'title-cross')

        # 링크 클릭 → 새 창(target=_blank)으로 실제 이동
        for i, w in enumerate(want):
            try:
                async with ctx.expect_page(timeout=9000) as pi:
                    await page.locator('#titleScreen .tsX a').nth(i).click(timeout=5000)
                pop = await pi.value
                await pop.wait_for_timeout(700)
                u = pop.url
                ok('① 링크 %d 클릭 → 새 창으로 %s' % (i + 1, w[1]), u.startswith(w[0]) and pop != page, {'url': u})
                await pop.close()
            except Exception as e:
                ok('① 링크 %d 클릭 → 새 창' % (i + 1), False, {'err': str(e)[:200]})
            await page.wait_for_timeout(300)

        if TITLE_ONLY:
            npass = sum(1 for r in RES if r['ok'])
            print('=== %d/%d PASS (title only) ===' % (npass, len(RES)), flush=True)
            json.dump({'vw': W, 'vh': H, 'pass': npass, 'total': len(RES), 'res': RES, 'log': LOG},
                      open('%s/evidence/check_v82b_%s.json' % (ROOT, TAG), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            await br.close()
            return

        # ── 창단(실클릭) ─────────────────────────────────────────────
        await tap(page, '#tsNew', 800)
        for i in range(4):
            await tap(page, '#introNext', 420)
        for sel, w in [('[data-school="4"]', 260), ('[data-act="next"]', 300),
                       ('[data-act="d16"]', 260), ('[data-act="dp"]', 260), ('[data-act="make"]', 2400)]:
            await tap(page, sel, w)
        await close_tut(page)
        await page.wait_for_timeout(700)
        school = await page.evaluate("() => (CLUB && CLUB.name) || ''")
        cv = await page.evaluate("() => { try { return JSON.parse(localStorage.getItem('kbb5_club_v1')).v; } catch(e) { return 'ERR'; } }")

        # ── ② 경기 승리 결과서 [결과 공유하기] ──────────────────────
        ok('② 홈 [플레이 볼] → 마운드 → 경기 시작(실클릭)', await start_match(page), {})
        R = await end_match(page, 5, 2)
        ov = await page.evaluate("() => ({ open: !document.getElementById('overlay').classList.contains('hidden'),\n"
                                 " title: document.getElementById('ovTitle').textContent, score: document.getElementById('ovScore').textContent,\n"
                                 " share: __V82B.overlayShare, ach: __V82B.ach('match'), txt: __V82B.text('match'),\n"
                                 " ovr: (function(){ const b=document.getElementById('ovShareWrap').getBoundingClientRect(), c=document.querySelector('#overlay .ovbtns').getBoundingClientRect(); return { bt: Math.round(b.bottom), ct: Math.round(c.top), h: Math.round(b.height) }; })() })")
        exp = '꼬마베이스볼에서 %s 야구부를 이끌고 5:2 승리를 달성했습니다! ⚾ 도전하기: https://hojin8811-dev.github.io/Dot-baseball/' % school
        ok('② 승리 결과서(5:2) [결과 공유하기] 버튼 1개 노출', ov['open'] and ov['title'] == '승리!' and ov['share']['wrap'] and ov['share']['txt'] == '결과 공유하기' and ov['share']['h'] >= 30,
           {'ov': ov, 'ach': R.get('ach')})
        ok('② 공유 문구 = 학교명 + 5:2 승리 + 도전 링크', ov['txt'] == exp and ov['ach'] == '5:2 승리', {'txt': ov['txt'], 'exp': exp})
        ok('② 버튼이 결과서 버튼줄을 가리지 않음(위에 따로 한 줄)', ov['ovr']['bt'] <= ov['ovr']['ct'] + 0.6 and ov['ovr']['h'] >= 30, ov['ovr'])
        await shot(page, 'overlay-win-share')

        # ②-1 navigator.share 없음 → 클립보드 + 토스트
        await arm_clip(page)
        await tap(page, '#btnOvShare', 500)
        cs = await clip_state(page)
        real = await page.evaluate("() => navigator.clipboard.readText().then(t => t, e => 'ERR:' + String(e).slice(0, 60))")
        ok('② [결과 공유하기] 탭 → 클립보드 복사 + 토스트 "결과를 클립보드에 복사했어요!"',
           cs['clip'] and cs['clip']['n'] >= 1 and cs['clip']['text'] == exp and cs['toast'] == '결과를 클립보드에 복사했어요!',
           {'clip': cs['clip'], 'toast': cs['toast'], 'toastOn': cs['toastOn'], 'realClipboard': real})
        await shot(page, 'overlay-share-copied')

        # ②-2 navigator.share 지원 → 공유 시트(title·text·url), 클립보드 호출 없음
        await arm_clip(page, stub_share=True)
        await tap(page, '#btnOvShare', 450)
        cs2 = await clip_state(page)
        ok('② 공유 시트 지원 시 navigator.share(title·text·url) 호출 · 클립보드 복사 없음',
           cs2['share'] and cs2['share']['title'] == '꼬마베이스볼' and cs2['share']['text'] == exp
           and cs2['share']['url'] == 'https://hojin8811-dev.github.io/Dot-baseball/' and cs2['clip']['n'] == 0,
           {'share': cs2['share'], 'clipN': cs2['clip']['n']})

        # ②-3 공유 취소(AbortError) → 복사 안 함 / 그 밖의 오류 → 복사 + 토스트
        await arm_clip(page, stub_share=True, share_err='AbortError')
        await tap(page, '#btnOvShare', 450)
        cs3 = await clip_state(page)
        ok('② 공유 취소(AbortError) → 클립보드 복사·토스트 없음', cs3['share'] is not None and cs3['clip']['n'] == 0,
           {'clipN': cs3['clip']['n'], 'toast': cs3['toast']})
        await arm_clip(page, stub_share=True, share_err='Other')
        await tap(page, '#btnOvShare', 600)
        cs4 = await clip_state(page)
        ok('② 공유 오류(취소 외) → 클립보드 복사 + 토스트로 폴백',
           cs4['clip']['n'] >= 1 and cs4['clip']['text'] == exp and cs4['toast'] == '결과를 클립보드에 복사했어요!',
           {'clip': cs4['clip'], 'toast': cs4['toast']})

        # ②-4 패배 결과서 → 버튼 미노출
        await tap(page, '#btnTeams2', 900)
        await close_tut(page)
        await dismiss_modals(page)
        started2 = await start_match(page)
        R2 = await end_match(page, 1, 4)
        ov2 = await page.evaluate("() => ({ title: document.getElementById('ovTitle').textContent, share: __V82B.overlayShare, ach: __V82B.ach('match') })")
        ok('② 패배(1:4) 결과서 → [결과 공유하기] 미노출 · 공유 문구 없음',
           started2 and ov2['title'] == '패배' and (not ov2['share']['wrap']) and ov2['ach'] == '', ov2)
        await shot(page, 'overlay-loss-noshare')
        await tap(page, '#btnTeams2', 900)
        await dismiss_modals(page)

        # ── ③ 시즌 결산 · 전국대회 우승 + 프로 지명 ─────────────────
        await page.evaluate("""() => {
          const d = SEASON.d; d.phase = 'done'; d.champion = MY;
          d.off = { grads: [{ name: '신하준', pos: '유격수', ovr: 88, pro: true, team: '서울', round: '2라운드' },
                            { name: '문태오', pos: '투수', ovr: 84, pro: true, team: '부산', round: '4라운드' }],
                   fresh: [], mid: [], midLost: [],
                   pros: [{ name: '신하준', team: '서울', round: '2라운드' }, { name: '문태오', team: '부산', round: '4라운드' }] };
          renderHub();
        }""")
        await tap(page, '#hubTabs button[data-tab="season"]', 600)
        has_btn = await page.locator('[data-act="szresult"]').count()
        if has_btn:
            await tap(page, '[data-act="szresult"]', 900)
        fs = await page.evaluate("() => ({ open: document.getElementById('modal').classList.contains('show'),\n"
                                 " foot: __V82B.footerShare, ach: __V82B.ach('season'), txt: __V82B.text('season'),\n"
                                 " footH: (function(){ const b=document.querySelector('#mFoot [data-share]'); return b ? Math.round(b.getBoundingClientRect().height) : 0; })() })")
        exp2 = '꼬마베이스볼에서 %s 야구부를 이끌고 전국대회 우승 · 프로 지명 2명을 달성했습니다! ⚾ 도전하기: https://hojin8811-dev.github.io/Dot-baseball/' % school
        ok('③ 시즌 결산 모달 하단 [결과 공유하기] 노출(전국대회 우승 · 프로 지명 2명)', has_btn and fs['open']
           and fs['foot']['btn'] and fs['foot']['kind'] == 'season' and fs['footH'] >= 38, {'hasBtn': has_btn, 'fs': fs})
        ok('③ 성과 문구 = 전국대회 우승 · 프로 지명 2명', fs['txt'] == exp2 and fs['ach'] == '전국대회 우승 · 프로 지명 2명', {'txt': fs['txt'], 'exp': exp2})
        await shot(page, 'season-share')
        await arm_clip(page)
        await tap(page, '#mFoot [data-share]', 500)
        cs5 = await clip_state(page)
        ok('③ 시즌 결산 [결과 공유하기] 탭 → 클립보드 복사 + 토스트',
           cs5['clip']['n'] >= 1 and cs5['clip']['text'] == exp2 and cs5['toast'] == '결과를 클립보드에 복사했어요!',
           {'clip': cs5['clip'], 'toast': cs5['toast']})

        # ── ③-2 프로 드래프트 지명 결과(드래프트 TV 컷) ─────────────
        n_cine = await page.locator('#mBody [data-cine]').count()
        if n_cine:
            await tap(page, '#mBody [data-cine]', 900)
        cine = await page.evaluate("() => ({ open: !document.getElementById('cine').classList.contains('hidden'),\n"
                                   " share: __V82B.cineShare, ach: __V82B.ach('draft'), txt: __V82B.text('draft'),\n"
                                   " step: document.getElementById('cineStep').textContent })")
        ok('③ 드래프트 TV 컷에서 [결과 공유하기] 노출', n_cine and cine['open'] and (not cine['share']['hidden'])
           and cine['share']['txt'] == '결과 공유하기', {'n': n_cine, 'cine': cine})
        await shot(page, 'cine-share')
        exp3 = '꼬마베이스볼에서 %s 야구부를 이끌고 프로 지명 2명을 달성했습니다! ⚾ 도전하기: https://hojin8811-dev.github.io/Dot-baseball/' % school
        await arm_clip(page)
        await tap(page, '#cineShare', 500)
        cs6 = await clip_state(page)
        ok('③ 드래프트 컷 [결과 공유하기] 탭 → 프로 지명 2명 문구 복사 + 토스트',
           cine['txt'] == exp3 and cs6['clip']['n'] >= 1 and cs6['clip']['text'] == exp3 and cs6['toast'] == '결과를 클립보드에 복사했어요!',
           {'txt': cine['txt'], 'exp': exp3, 'clip': cs6['clip'], 'toast': cs6['toast']})
        # 마지막 슬라이드에서도 유지
        await tap(page, '#cineNext', 500)
        cine2 = await page.evaluate("() => ({ step: document.getElementById('cineStep').textContent, share: __V82B.cineShare })")
        ok('③ 드래프트 컷 2/2 슬라이드에서도 [결과 공유하기] 유지', (not cine2['share']['hidden']) and cine2['step'].startswith('2'), cine2)
        await shot(page, 'cine-share-2of2')
        await tap(page, '#cineSkip', 400)

        # ── ③-3 지명 0명 · 우승 아님 → 버튼 미노출(로직) ────────────
        z = await page.evaluate("""() => { const d = SEASON.d;
          const bak = JSON.parse(JSON.stringify({ ch: d.champion, off: d.off, ph: d.phase }));
          d.champion = 'seo'; d.off.pros = []; d.off.grads.forEach(g => g.pro = false);
          const seasonAch = __V82B.ach('season');
          const cit = (function(){ CINE.d = draftCineData(); return __V82B.ach('draft'); })();
          d.champion = bak.ch; d.off = bak.off; d.phase = bak.ph;
          return { seasonAch: seasonAch, cineAch: cit }; }""")
        ok('③ 우승·지명 성과가 없으면 시즌/드래프트 공유 문구 없음(버튼 숨김)', z['seasonAch'] == '' and z['cineAch'] == '', z)

        # ── ④ 세이브·넘침·콘솔 ───────────────────────────────────────
        ok('④ 세이브 호환 c.v 38 유지(공유 UI 는 저장 필드 없음)', cv == 38, {'c.v': cv})
        ovf = await page.evaluate("""() => ({ h: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          app: (function(){ const a=document.getElementById('app').getBoundingClientRect(); const bad=[];
            document.querySelectorAll('#titleScreen .tsX, #titleScreen .tsX *').forEach(el => { const b=el.getBoundingClientRect();
              if (b.width && (b.right > a.right + 0.6 || b.left < a.left - 0.6)) bad.push((el.className||el.tagName)+' '+Math.round(b.right-a.right)); });
            return bad.slice(0,5); })() })""")
        ok('④ 가로 넘침 0(타이틀 교차 홍보 포함)', ovf['h'] == 0 and not ovf['app'], ovf)
        ok('④ 콘솔 오류 0 · HTTP≥400 0 · 요청 실패 0', not LOG, LOG[:4])

        npass = sum(1 for r in RES if r['ok'])
        print('=== %d/%d PASS ===' % (npass, len(RES)), flush=True)
        json.dump({'vw': W, 'vh': H, 'pass': npass, 'total': len(RES), 'res': RES, 'log': LOG},
                  open('%s/evidence/check_v82b_%s.json' % (ROOT, TAG), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        await br.close()


asyncio.run(main())
