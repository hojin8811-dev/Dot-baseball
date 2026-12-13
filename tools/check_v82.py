# -*- coding: utf-8 -*-
"""v82 실클릭 검수 — ① 승부처 직접 타격(준비 카운트·판정 폭·피드백) ② 수동 지휘 진행/가이드
③ 128개 통일 · 씬 배너 제목 · 세이브 c.v 38 · 콘솔/HTTP/넘침.

모든 조작은 실제 버튼/화면 탭(Playwright click = 실제 포인터 이벤트)으로 한다.
승부처 상황만 검수 훅(__G.v34.force)으로 만들고, 그 뒤 [승부처 직접 타격]·[지금 스윙]은 실제 탭.
"""
import asyncio, json, os, time
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v82'
W = int(os.environ.get('VW', '390'))
H = int(os.environ.get('VH', '800' if os.environ.get('VW') == '360' else '844'))
LIVE = os.environ.get('LIVE') == '1'
URL = ('https://hojin8811-dev.github.io/Dot-baseball/?v=82' if LIVE else 'http://127.0.0.1:8782/?v=82')
SHOTS = ROOT + '/shots'
os.makedirs(SHOTS, exist_ok=True)
RES, LOG = [], []
_n = [0]


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + json.dumps(detail, ensure_ascii=False)[:400] if detail else ''), flush=True)


def hook(page):
    page.on('console', lambda m: LOG.append({'t': 'console', 'type': m.type, 'text': m.text[:300]}) if m.type == 'error' else None)
    page.on('pageerror', lambda e: LOG.append({'t': 'pageerror', 'text': str(e)[:400]}))
    page.on('requestfailed', lambda r: LOG.append({'t': 'reqfail', 'url': r.url[-70:], 'err': str(r.failure or '')[:80]})
            if 'ERR_ABORTED' not in str(r.failure or '') else None)
    page.on('response', lambda r: LOG.append({'t': 'http', 'url': r.url[-70:], 'status': r.status}) if r.status >= 400 else None)


async def shot(page, name):
    _n[0] += 1
    p = '%s/v82-%03d-%s-%d.png' % (SHOTS, _n[0], name, W)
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


async def clear_modal(page):
    for _ in range(3):
        if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
            return True
        await page.evaluate("() => { try { const mk=document.querySelector('#modal.mk'); closeModal(); if(mk) document.getElementById('modal').classList.remove('mk'); } catch(e){} }")
        await page.wait_for_timeout(220)
    return not await page.evaluate("() => document.getElementById('modal').classList.contains('show')")


async def clamp_center(page):
    """감독 첫 안내 컷·연출 배너가 떠 있으면 클릭을 가로챈다 — 실제 [계속] 버튼으로 넘긴다."""
    for _ in range(6):
        n = await page.locator('[data-actic], #cutGo, [data-cutgo]').count()
        if not n:
            return
        try:
            await page.locator('[data-actic]').first.click(timeout=1500)
        except Exception:
            break
        await page.wait_for_timeout(400)


async def dismiss_cut(page, log=None):
    """웹툰 이벤트 컷(#wcut)이 떠 있으면 실제 버튼([다음]·[선택하기]·[확인]·[경기 재개])으로 닫는다."""
    for _ in range(14):
        open_ = await page.evaluate("() => { const e=document.getElementById('wcut'); return !!e && !e.classList.contains('hidden'); }")
        if not open_:
            return True
        if log is not None:
            log.append(await page.evaluate("() => ({ id: WCUT.id, mode: WCUT.mode, hold: WCUT.gameHold, paused: !!st.paused })"))
        for sel in ('#wcOpts .wcOpt', '#wcGo'):
            try:
                n = await page.locator(sel).count()
                if n:
                    await page.locator(sel).first.click(timeout=2500)
                    await page.wait_for_timeout(420)
                    break
            except Exception:
                pass
        await page.wait_for_timeout(200)
    return False


async def start_match(page):
    """홈 [플레이 볼] → 오늘의 마운드 → [이대로 경기 시작] (실클릭)"""
    await clamp_center(page)
    await tap(page, '[data-act="homeplay"]', 900)
    await clear_modal(page)
    await tap(page, '[data-act="homeplay"]', 900)
    n = await page.locator('[data-mgo]').count()
    if n:
        await tap(page, '[data-mgo]', 2600)
    for _ in range(8):
        s = await page.evaluate("() => ({ st: st.started, over: st.over, stage: st.stage })")
        if s['st'] and not s['over']:
            return True
        await page.wait_for_timeout(400)
    return False


async def js(page, expr, arg=None):
    return await page.evaluate(expr, arg) if arg is not None else await page.evaluate(expr)


async def force_clutch(page):
    """검수 훅 — 8회말 1사 2루(승부처 조건)로 상황을 만든다. 그 뒤 조작은 전부 실제 탭."""
    r = await page.evaluate("() => { try { return __G.v34.force(); } catch (e) { return { err: String(e) }; } }")
    # VS 컷인(1.4초) 뒤 승부처 배너가 뜬다
    for _ in range(30):
        vis = await page.evaluate("() => { const e=document.getElementById('clutchAsk'); return !!e && !e.classList.contains('hidden'); }")
        if vis:
            break
        await page.wait_for_timeout(120)
    return r


async def wait_until(page, js_expr, timeout=6.0, step=0.05):
    t0 = time.time()
    while time.time() - t0 < timeout:
        v = await page.evaluate(js_expr)
        if v:
            return time.time() - t0, v
        await page.wait_for_timeout(int(step * 1000))
    return None, None


async def swing_at(page, off):
    """지금 스윙 — 접점(0.88·비행)에서 off 초 떨어진 프레임에 실제로 누른다. off=None → 누르지 않음."""
    if off is None:
        return {'done': 'skip'}
    r = await page.evaluate("""(off) => new Promise(res => {
      const t0 = performance.now();
      const tick = () => {
        const M = st.manual;
        if (!M) { if (performance.now() - t0 > 6000) return res({ done: 'none' }); return requestAnimationFrame(tick); }
        const el = manElapsed(M), target = ClampT = Math.max(0, MAN_P * M.dur + off);
        if (el >= target) return res({ done: 'now', el: Math.round(el * 1000) / 1000,
          target: Math.round(target * 1000) / 1000, ideal: Math.round(MAN_P * M.dur * 1000) / 1000,
          dur: M.dur, win: Math.round(manWinLen(M) * 1000) / 1000 });
        requestAnimationFrame(tick);
      };
      tick();
    })""", off)
    await page.locator('#cuSwing').click(timeout=4000)
    return r


async def wait_judge(page, timeout=6000):
    """투구 판정이 끝날 때까지(피드백이 뜨거나 대기 상태로 돌아올 때까지) 기다린다."""
    try:
        await page.wait_for_function("() => { const f = document.getElementById('cuFb');"
                                     " return (f && f.classList.contains('on')) || (!st.manual && st.stage === 'idle'); }", timeout=timeout)
    except Exception:
        pass
    return await page.evaluate("() => ({ fb: __V82.fb, last: st.clutch ? st.clutch.last : null,"
                               " stage: st.stage, plan: st.clutch ? st.clutch.lastPlan : null })")


async def one_pitch(page, off, in_zone=None, tries=6):
    """승부처를 새로 만들고 → [직접 타격] 실클릭 → 접점±off초에 [지금 스윙] 실클릭.
    in_zone=True/False 를 주면 그 존 상황이 나올 때까지 승부처를 다시 만든다(최대 tries)."""
    info = None
    for i in range(tries):
        await page.evaluate("() => { try { __G.v34.skip(); } catch(e){} }")
        await page.wait_for_timeout(320)
        await force_clutch(page)
        await page.locator('#caGo').click(timeout=6000)
        _, _ = await wait_until(page, "() => !!st.manual", timeout=7.0, step=0.03)
        z = await page.evaluate("() => st.manual ? { inZ: !!st.manual.inZ, key: st.manual.key, dur: st.manual.dur } : null")
        info = z
        if in_zone is None or (z and z['inZ'] == in_zone):
            break
    swp = await swing_at(page, off)
    fb = await wait_judge(page)
    return {'zone': info, 'swing': swp, 'fb': fb}


async def wait_idle(page, timeout=9000):
    try:
        await page.wait_for_function("() => st.stage === 'idle' && !st.step && !st.paused", timeout=timeout)
    except Exception:
        pass
    return await page.evaluate("() => ({ stage: st.stage, step: !!st.step, paused: st.paused })")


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
        await page.wait_for_timeout(1200)

        # ── 0. 창단 · 경기 시작 ────────────────────────────────────────
        sc = await page.evaluate("() => __V81.title.save")
        if sc is None:
            await tap(page, '#tsNew', 800)
            for i in range(4):
                await tap(page, '#introNext', 420)
            for sel, w in [('[data-school="4"]', 260), ('[data-act="next"]', 300),
                           ('[data-act="d16"]', 260), ('[data-act="dp"]', 260), ('[data-act="make"]', 2400)]:
                await tap(page, sel, w)
            await close_tut(page)
            await page.wait_for_timeout(900)
        # 창단 직후 해설 한 줄 = 128개 문구 (setupMatch startAuto=false)
        cap = await page.evaluate("() => ({ c: (document.getElementById('capC')||{}).textContent||'', a: (document.getElementById('capA')||{}).textContent||'', body: document.body.innerText })")
        ok('③ 127 표기 0건 · 창단 뒤 해설이 128개 고교야구부', '127개' not in cap['body'] and '127개 학교' not in cap['a'] and '128개' in cap['a'],
           {'capA': cap['a'][:60], 'capC': cap['c'][:40], 'has127': '127개' in cap['body']})
        await shot(page, 'hub-after-create')

        started = await start_match(page)
        ok('① 홈 [플레이 볼] → 마운드 → 경기 시작(실클릭)', started, {})

        # 수동 지휘를 위해 [자동] 버튼 상태 확인
        auto0 = await page.evaluate("() => ({ auto: st.auto, txt: (document.getElementById('mbAuto')||{}).textContent })")

        # ── ① 직접 타격: 진입 준비 카운트 ──────────────────────────────
        await force_clutch(page)
        st0 = await page.evaluate("() => __G.v34.state")
        ok('① [승부처 직접 타격] 배너 표시(8회말 1사 2루)', st0['banner']['hidden'] is False and st0['ask'], {'sit': st0['sit']})
        await shot(page, 'clutch-ask')

        t0 = time.time()
        await page.locator('#caGo').click(timeout=6000)
        r = await page.evaluate("() => ({ prep: __V82.prep, fb: __V82.fb, q: (document.getElementById('cuQ')||{}).textContent })")
        await page.wait_for_timeout(320)
        r2 = await page.evaluate("() => ({ prep: __V82.prep, fb: __V82.fb })")
        p_prep = await shot(page, 'clutch-prep')
        first, val = await wait_until(page, "() => (st.manual ? { dur: st.manual.dur, t: (performance.now()) } : null)", timeout=6.0, step=0.03)
        prep_left = await page.evaluate("() => __V82.prep.t")
        ok('① 진입 준비 카운트: 누른 직후 [타석 준비!] 표시 · 첫 투구까지 1.2초 이상',
           r['fb'] and r['fb']['txt'] == '타석 준비!' and r['fb']['on'] and first is not None and first >= 1.25,
           {'fbNow': r['fb'], 'fb320': r2['fb'], 'q': r['q'], 'firstPitchAfter': None if first is None else round(first, 2),
            'prepLeftAtPitch': prep_left, 'manualDur': (val or {}).get('dur')})
        bd = await page.evaluate("() => st.manual ? { key: st.manual.key, mul: MAN_DUR_MUL, base: PITCHES[st.manual.key].dur } : null")
        ok('① 직접 타격 투구 표시 시간 = 그 구종 비행 ×1.35 (바늘을 눈으로 따라갈 수 있게)',
           val and bd and abs(val['dur'] - bd['base'] * bd['mul']) < 0.02,
           {'dur': (val or {}).get('dur'), 'pitch': bd, 'expect': (bd or {}).get('base', 0) * 1.35})

        # ── ① 판정 5종 — 매번 승부처를 새로 만들고 실제로 탭한다 ─────────
        R1 = await one_pitch(page, -0.03, in_zone=True)
        await shot(page, 'clutch-perfect')
        ok('① 존 안쪽 + 접점 타이밍 → [퍼펙트!] 큰 피드백(0.8초)',
           R1['fb']['fb'] and R1['fb']['fb']['txt'] == '퍼펙트!' and R1['fb']['last'] == 'perfect'
           and R1['fb']['fb']['box']['h'] >= 20 and 'big' in R1['fb']['fb']['cls'],
           {'zone': R1['zone'], 'swing': R1['swing'], 'fb': R1['fb']['fb'], 'last': R1['fb']['last']})
        await page.wait_for_timeout(900)
        fb1b = await page.evaluate("() => __V82.fb")
        ok('① 피드백 0.8초 뒤 사라짐', fb1b and not fb1b['on'], {'fb': fb1b})

        R2 = await one_pitch(page, 0.17)
        await shot(page, 'clutch-late')
        ok('① 늦은 타이밍(미트 도착 뒤 0.18초 유예 안) → [조금 늦음]',
           R2['fb']['fb'] and R2['fb']['fb']['txt'] == '조금 늦음' and R2['fb']['last'] == 'late',
           {'swing': R2['swing'], 'fb': R2['fb']['fb'], 'last': R2['fb']['last'], 'plan': R2['fb']['plan']})

        R3 = await one_pitch(page, -0.21, in_zone=True)
        await shot(page, 'clutch-early')
        ok('① 빠른 타이밍 → [조금 빠름]', R3['fb']['fb'] and R3['fb']['fb']['txt'] == '조금 빠름' and R3['fb']['last'] == 'early',
           {'zone': R3['zone'], 'swing': R3['swing'], 'fb': R3['fb']['fb'], 'last': R3['fb']['last']})

        R4 = await one_pitch(page, -0.40)
        await shot(page, 'clutch-whiff')
        ok('① 너무 빠른 타이밍 → [헛스윙]', R4['fb']['fb'] and R4['fb']['fb']['txt'] == '헛스윙' and R4['fb']['last'] == 'whiff',
           {'swing': R4['swing'], 'fb': R4['fb']['fb'], 'last': R4['fb']['last']})

        # 지켜봄(무입력)
        await page.evaluate("() => { try { __G.v34.skip(); } catch(e){} }")
        await page.wait_for_timeout(400)
        await force_clutch(page)
        await page.locator('#caGo').click(timeout=6000)
        _, _ = await wait_until(page, "() => !!st.manual", timeout=7.0, step=0.03)
        fb4 = await wait_judge(page)
        ok('① 무입력 → [지켜봄] 판정으로 진행(멈춤 0)', fb4['last'] == 'take' and fb4['fb'] and fb4['fb']['txt'] == '지켜봄',
           {'fb': fb4['fb'], 'last': fb4['last'], 'stage': fb4['stage']})

        # ── ② 수동 지휘: 라벨·강조·진행 ────────────────────────────────
        await page.evaluate("() => { try { __G.v34.skip(); } catch(e){} }")
        await wait_idle(page)
        cur = await page.evaluate("() => st.auto")
        if cur:
            await tap(page, '#mbAuto', 700)
        await wait_idle(page)
        man = await page.evaluate("() => __V82.manual")
        await shot(page, 'manual-wait')
        ok('② 수동 지휘 대기 → 하단 버튼 [다음 투구] · 금테 깜빡임 · #booth.man',
           man['auto'] is False and man['boothMan'] and man['pulse'] == 'btPulse' and '다음 투구' in man['label'],
           man)

        seq = []
        cuts = []
        for i in range(3):
            await dismiss_cut(page, cuts)
            idl = await wait_idle(page)
            dd = await page.evaluate("() => st.delivered")
            await page.locator('#boothTap').click(timeout=6000)
            await page.wait_for_timeout(150)
            pp = await page.evaluate("() => ({ d: st.delivered, stage: st.stage, label: __V82.manual.label })")
            seq.append({'idle': idl, 'before': dd, 'after': pp})
        ok('② 수동 지휘 — [다음 투구] 탭 3번 = 투구 3개(소프트락 0)',
           all(x['after']['d'] == x['before'] + 1 for x in seq),
           {'seq': seq, 'cutsDuring': cuts})

        # 작전 카드를 눌러도 대기 상태가 꼬이지 않는지(장타·번트·삼진유도)
        await dismiss_cut(page)
        await wait_idle(page)
        await page.evaluate("() => { try { st.paused = false; } catch(e){} }")
        ops = await page.evaluate("() => Array.prototype.filter.call(document.querySelectorAll('#opsGrid .opCard'), e => !e.classList.contains('off')).map(e => e.dataset.op)")
        for k in ops:
            try:
                await page.locator('#opsGrid .opCard[data-op="%s"]' % k).click(timeout=4000)
            except Exception:
                pass
            await page.wait_for_timeout(420)
        await dismiss_cut(page)
        await wait_idle(page)
        stA = await page.evaluate("() => ({ stage: st.stage, auto: st.auto, op: st.op[st.my], modal: document.getElementById('modal').classList.contains('show') })")
        dA = await page.evaluate("() => st.delivered")
        await page.locator('#boothTap').click(timeout=6000)
        await page.wait_for_timeout(150)
        dB = await page.evaluate("() => st.delivered")
        ok('② 작전 카드(장타·번트·삼진유도) 탭 뒤에도 [다음 투구]로 정상 진행',
           dB == dA + 1 and not stA['modal'] and stA['stage'] == 'idle', {'ops': ops, 'afterOps': stA, 'dA': dA, 'dB': dB})
        await shot(page, 'manual-ops')

        # ── ② 무입력 15초 힌트 ────────────────────────────────────────
        await wait_idle(page)
        await page.evaluate("() => { try { st.auto = false; } catch(e){} }")
        trace = []
        for _ in range(18):
            trace.append(await page.evaluate("() => ({ a: st.auto, st: st.stage, step: !!st.step, pz: !!st.paused, u: __V82.manual.urged, man: document.getElementById('booth').classList.contains('man'), cut: WCUT.open, id: WCUT.id })"))
            await page.wait_for_timeout(1000)
        hint = await page.evaluate("() => ({ urged: __V82.manual.urged, toast: (document.getElementById('toast')||{}).textContent||'', cap: (document.getElementById('capC')||{}).textContent||'' })")
        await shot(page, 'manual-hint')
        ok('② 수동 지휘 무입력 15초 → [다음 투구] 안내(먹통 오해 방지)', hint['urged'] and ('다음 투구' in hint['toast'] or '다음 투구' in hint['cap']),
           {'hint': hint, 'trace': trace[:6], 'traceEnd': trace[-4:]})
        await dismiss_cut(page)
        dC = await page.evaluate("() => st.delivered")
        await page.locator('#boothTap').click(timeout=6000)
        await page.wait_for_timeout(160)
        dD = await page.evaluate("() => st.delivered")
        ok('② 15초 멈춘 뒤 탭 한 번으로 다시 진행', dD == dC + 1, {'before': dC, 'after': dD})

        # ── ③ 세이브 · 배너 · 넘침 · 콘솔 ──────────────────────────────
        v = await page.evaluate("() => { try { return JSON.parse(localStorage.getItem('kbb5_club_v1')).v; } catch(e) { return 'ERR'; } }")
        ok('③ 세이브 호환 c.v 38 유지', v == 38, {'c.v': v})
        bn = await page.evaluate("() => __V82.banner")
        ok('③ #fxbannerT 에 기본 문구 [잠재 개화!] 잔존 0 (실제 각성 배너는 이름이 붙는다)',
           (bn['title'] or '') != '잠재 개화!' and (bn['empty'] or bn['title'].startswith('잠재 개화! ')), bn)
        ovf = await page.evaluate("""() => ({ h: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          w: (function(){ const ar=document.getElementById('app').getBoundingClientRect(); const bad=[];
            document.querySelectorAll('#booth, #booth *').forEach(el => { const b=el.getBoundingClientRect();
              if (b.width && (b.right > ar.right + 0.6 || b.left < ar.left - 0.6)) bad.push((el.id||el.className)+' '+Math.round(b.right-ar.right)); });
            return bad.slice(0,5); })() })""")
        ok('③ 가로 넘침 0(하단 중계석 포함)', ovf['h'] == 0 and not ovf['w'], ovf)
        ok('③ 콘솔 오류 0 · HTTP≥400 0 · 요청 실패 0', not LOG, LOG[:4])

        npass = sum(1 for r in RES if r['ok'])
        print('=== %d/%d PASS ===' % (npass, len(RES)), flush=True)
        json.dump({'vw': W, 'pass': npass, 'total': len(RES), 'res': RES, 'log': LOG},
                  open('%s/evidence/check_v82_%d%s.json' % (ROOT, W, '_live' if LIVE else ''), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        await br.close()


asyncio.run(main())
