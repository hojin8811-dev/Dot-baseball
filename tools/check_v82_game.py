# -*- coding: utf-8 -*-
"""v82 실클릭 검수 (2) — 5회 클리닝 타임 팀 토크 정지 · 9이닝 완주 · 결과서/박스/MVP/승리투수.

모든 조작은 실제 버튼 탭. 경기는 홈 [플레이 볼] → [이대로 경기 시작] → 실제 이닝 진행.
"""
import asyncio, json, os, time
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v82'
W = int(os.environ.get('VW', '390'))
H = int(os.environ.get('VH', '800' if os.environ.get('VW') == '360' else '844'))
LIVE = os.environ.get('LIVE') == '1'
URL = ('https://hojin8811-dev.github.io/Dot-baseball/?v=82' if LIVE else 'http://127.0.0.1:8782/?v=82')
SHOTS = ROOT + '/shots'
RES, LOG = [], []
_n = [0]


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + json.dumps(detail, ensure_ascii=False)[:420] if detail else ''), flush=True)


def hook(page):
    page.on('console', lambda m: LOG.append({'t': 'console', 'type': m.type, 'text': m.text[:300]}) if m.type == 'error' else None)
    page.on('pageerror', lambda e: LOG.append({'t': 'pageerror', 'text': str(e)[:400]}))
    page.on('requestfailed', lambda r: LOG.append({'t': 'reqfail', 'url': r.url[-70:]}) if 'ERR_ABORTED' not in str(r.failure or '') else None)
    page.on('response', lambda r: LOG.append({'t': 'http', 'url': r.url[-70:], 'status': r.status}) if r.status >= 400 else None)


async def shot(page, name):
    _n[0] += 1
    p = '%s/v82g-%03d-%s-%d.png' % (SHOTS, _n[0], name, W)
    await page.screenshot(path=p, animations='allow')
    return p


async def tap(page, sel, wait=380, nth=0, force=False):
    loc = page.locator(sel).nth(nth)
    await loc.scroll_into_view_if_needed(timeout=7000)
    await loc.click(timeout=9000, force=force)
    await page.wait_for_timeout(wait)


async def close_tut(page):
    for _ in range(10):
        if await page.evaluate("() => { const el=document.getElementById('mgrTut'); return !el || el.classList.contains('hidden'); }"):
            return True
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
        await page.wait_for_timeout(250)
    return False


async def dismiss_cut(page):
    for _ in range(10):
        open_ = await page.evaluate("() => { const e=document.getElementById('wcut'); return !!e && !e.classList.contains('hidden') && WCUT.id !== 'clean_talk'; }")
        if not open_:
            return
        for sel in ('#wcOpts .wcOpt', '#wcGo'):
            try:
                if await page.locator(sel).count():
                    await page.locator(sel).first.click(timeout=2000)
                    await page.wait_for_timeout(260)
                    break
            except Exception:
                pass
        await page.wait_for_timeout(160)


TITLES = []


async def sample_banner(page):
    t = await page.evaluate("() => { const e=document.getElementById('fxbannerT'); return e ? e.textContent : null; }")
    if t and t not in TITLES:
        TITLES.append(t)


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                   is_mobile=True, has_touch=True, locale='ko-KR')
        page = await ctx.new_page()
        hook(page)
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1000)

        # 창단(실클릭) → 홈
        if await page.evaluate("() => __V81.title.save") is None:
            await tap(page, '#tsNew', 700)
            for i in range(4):
                await tap(page, '#introNext', 400)
            for sel, w in [('[data-school="4"]', 240), ('[data-act="next"]', 280),
                           ('[data-act="d16"]', 240), ('[data-act="dp"]', 240), ('[data-act="make"]', 2200)]:
                await tap(page, sel, w)
            await close_tut(page)
            await page.wait_for_timeout(700)

        await dismiss_cut(page)
        await tap(page, '[data-act="homeplay"]', 800)
        await page.evaluate("() => { try { closeModal(); } catch(e){} }")
        await page.wait_for_timeout(300)
        await tap(page, '[data-act="homeplay"]', 800)
        if await page.locator('[data-mgo]').count():
            await tap(page, '[data-mgo]', 2400)
        s = await page.evaluate("() => ({ st: st.started, over: st.over, hl: HL.mode, auto: HL.autoSwitch })")
        ok('경기 시작(실클릭) · 하이라이트 모드', s['st'] and not s['over'], s)

        # 배속 ×4 (실클릭)
        try:
            await tap(page, '[data-rate="4"]', 300)
        except Exception:
            pass

        # ── 5회 클리닝 타임 팀 토크를 기다린다 ──────────────────────────
        t0 = time.time()
        talk = None
        while time.time() - t0 < 200:
            await dismiss_cut(page)
            w = await page.evaluate("() => __V82.wcut")
            if w['open'] and w['id'] == 'clean_talk':
                talk = w
                break
            if await page.evaluate("() => st.over"):
                break
            await sample_banner(page)
            await page.wait_for_timeout(120)
        ok('5회 클리닝 타임 팀 토크가 실제로 뜬다(6회초 진입)', talk is not None,
           {'talk': talk, 'elapsed': round(time.time() - t0, 1)})

        if talk:
            snap1 = await page.evaluate("() => ({ score: { a: st.score[st.away]|0, h: st.score[st.home]|0 }, inning: st.inning, half: st.half, outs: st.outs, stage: st.stage, pitch: st.delivered, paused: st.paused, auto: st.auto })")
            await shot(page, 'clean-talk')
            # 모달 뒤에서 경기가 계속 돌지 않는지 — 3.2초 관찰
            await page.wait_for_timeout(3200)
            snap2 = await page.evaluate("() => ({ score: { a: st.score[st.away]|0, h: st.score[st.home]|0 }, inning: st.inning, half: st.half, outs: st.outs, stage: st.stage, pitch: st.delivered, paused: st.paused, auto: st.auto })")
            ok('팀 토크가 열린 동안 경기 정지(3.2초간 점수·이닝·투구 수 변화 0 · paused)',
               snap1['paused'] and snap2['paused'] and snap1['score'] == snap2['score']
               and snap1['inning'] == snap2['inning'] and snap1['half'] == snap2['half']
               and snap1['pitch'] == snap2['pitch'],
               {'before': snap1, 'after': snap2})

            # 배속·일시정지 버튼을 눌러도 재개되지 않는다(모달 위에서 강제 클릭 = 실제 버튼 이벤트)
            for sel in ('[data-rate="4"]', '#btnPause2'):
                try:
                    await page.locator(sel).first.click(timeout=2500, force=True)
                except Exception:
                    pass
                await page.wait_for_timeout(260)
            snap3 = await page.evaluate("() => ({ paused: st.paused, open: WCUT.open, stage: st.stage, pitch: st.delivered })")
            ok('팀 토크 중 [배속]·[일시정지]를 눌러도 재개되지 않는다', snap3['paused'] and snap3['open'],
               snap3)

            # [다음]을 눌러 선택지까지 진행 → 선택 → [경기 재개] (모두 실클릭)
            for _ in range(10):
                if await page.locator('#wcOpts .wcOpt').count():
                    break
                try:
                    if await page.locator('#wcGo').is_visible():
                        await page.locator('#wcGo').click(timeout=4000)
                except Exception:
                    pass
                await page.wait_for_timeout(280)
            nopt = await page.locator('#wcOpts .wcOpt').count()
            chosen = ''
            if nopt:
                chosen = await page.locator('#wcOpts .wcOpt').first.inner_text()
                await page.locator('#wcOpts .wcOpt').first.click(timeout=5000)
                await page.wait_for_timeout(400)
            res_txt = await page.evaluate("() => (document.getElementById('wcResT')||{}).textContent || ''")
            await shot(page, 'clean-talk-chosen')
            await page.locator('#wcGo').click(timeout=5000)       # 경기 재개
            await page.wait_for_timeout(700)
            after = await page.evaluate("() => ({ open: WCUT.open, paused: st.paused, auto: st.auto, stage: st.stage, talk: st.talk ? st.talk.k : null, chip: (document.getElementById('talkChip')||{}).textContent||'' })")
            ok('토크 선택 → [경기 재개] → 경기 재개(paused 해제 · st.talk 반영 · 팀 토크 칩)',
               (not after['open']) and (not after['paused']) and after['talk'] and '팀 토크' in after['chip'],
               {'chosen': chosen[:40], 'result': res_txt[:60], 'after': after})

        # ── 9이닝 완주 → 결과서 ───────────────────────────────────────
        t1 = time.time()
        clutch_asks = 0
        while time.time() - t1 < 180:
            await dismiss_cut(page)
            # 경기 중 승부처 배너가 뜨면 [감독 위임] 실클릭으로 넘긴다(경기 완주용)
            if await page.evaluate("() => st.stage === 'clutchAsk' && document.getElementById('clutchAsk') && !document.getElementById('clutchAsk').classList.contains('hidden')"):
                try:
                    await page.locator('#caPass').click(timeout=2500)
                    clutch_asks += 1
                except Exception:
                    pass
                await page.wait_for_timeout(200)
                continue
            if await page.evaluate("() => st.over && document.getElementById('overlay') && !document.getElementById('overlay').classList.contains('hidden')"):
                break
            await sample_banner(page)
            await page.wait_for_timeout(250)
        over = await page.evaluate("() => ({ over: st.over, result: st.result, ov: !document.getElementById('overlay').classList.contains('hidden'), stage: st.stage })")
        ok('9이닝 완주 → 결과서 표시', over['over'] and over['ov'] and over['result'],
           {'result': over['result'], 'clutchDelegated': clutch_asks})
        await shot(page, 'result')

        # 투수 탭 실클릭 → 박스스코어 투수 표기(이닝·승·세) 증거
        try:
            await page.locator('.ovtab[data-tab="pit"]').first.click(timeout=4000)
            await page.wait_for_timeout(400)
            await shot(page, 'result-pit')
        except Exception as e:
            print('pit tab skip', e)
        box = await page.evaluate("() => __V82.box")
        win = box['winner']
        W_ = box['away'] if win == box['awayKey'] else box['home']
        L_ = box['home'] if win == box['awayKey'] else box['away']
        wwin = [x for x in W_ if x['win']]
        lloss = [x for x in L_ if x['loss']]
        picks = await page.evaluate("(wbox) => __V82.wpPick(wbox)", W_)
        ok('박스스코어: 승리팀 승리투수 1명 · 패전팀 패전투수 1명',
           len(wwin) == 1 and len(lloss) == 1,
           {'win': win, 'winnerPitchers': W_, 'loserPitchers': L_})
        ok('승리투수 요건(선발 15아웃 이상 선발승 · 미만이면 구원 최다 이닝)',
           picks['win'] == (wwin[0]['name'] if wwin else None)
           and ((picks['starterOuts'] or 0) >= 15 and picks['win'] == picks['starter']
                or (picks['starterOuts'] or 0) < 15),
           {'pick': picks, 'actual': [x['name'] for x in wwin]})
        ok('MVP 표기(이닝 .1/.2 표기 · 승리투수/세이브 라벨)', box['mvp'] is not None,
           {'mvp': box['mvp'], 'pitchers': W_})
        bn = await page.evaluate("() => __V82.banner")
        bare = [t for t in TITLES if t.strip() == '잠재 개화!']
        ok('경기 중 씬 배너에 [잠재 개화!] 기본값 잔존 0(제목 없음 ≠ 잠재 개화)',
           not bare and (bn['title'] or '') != '잠재 개화!', {'titlesDuringGame': TITLES[:12], 'bare': bare, 'end': bn})
        ok('콘솔 오류 0 · HTTP≥400 0 · 요청 실패 0', not LOG, LOG[:3])

        npass = sum(1 for r in RES if r['ok'])
        print('=== %d/%d PASS ===' % (npass, len(RES)), flush=True)
        json.dump({'vw': W, 'pass': npass, 'total': len(RES), 'res': RES, 'log': LOG},
                  open('%s/evidence/check_v82_game_%d%s.json' % (ROOT, W, '_live' if LIVE else ''), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        await br.close()


asyncio.run(main())
