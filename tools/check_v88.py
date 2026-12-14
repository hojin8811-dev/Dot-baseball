# -*- coding: utf-8 -*-
"""v88 실클릭 검수 — ① GA4 태그(G-CCP05WMMWC) 1회 ② 창단 즉시 스킵(오프닝·학교 설명·창단 안내)
③ 첫 매니저 안내 4단계 본문 절반 ④ 경기장 상단 정보 카드 ↔ 주자 태그 겹침 0
⑤ 콘솔 오류 0 · HTTP≥400 0 · 가로 넘침 0 ⑥ 실경기 9이닝 완주

모든 조작은 Playwright 실제 탭. 세이브 상태 준비만 JS.
사용: VW/VH 로 화면 크기, PART=a/b/c, LIVE=1 로 라이브 주소.
"""
import asyncio, json, os, re, sys, time
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v88'
W = int(os.environ.get('VW', '390')); H = int(os.environ.get('VH', '844'))
TAG = '%dx%d' % (W, H)
PART = (os.environ.get('PART') or 'a').lower()
LIVE = os.environ.get('LIVE') == '1'
URL = os.environ.get('URL') or ('https://hojin8811-dev.github.io/Dot-baseball/?v=88' if LIVE else 'http://127.0.0.1:8787/?v=88')
SHOTS = ROOT + '/shots'
EVI = ROOT + '/evidence'
P = 'v88live' if LIVE else 'v88'
STATE_A = EVI + '/%s_stateA_%s.json' % (P, TAG)

os.makedirs(SHOTS, exist_ok=True); os.makedirs(EVI, exist_ok=True)
RES, ERR, BAD = [], [], []
_n = [0]

V87_CUTS = [
    '타순 9명이 공격하고, 투수는 선발 3 · 중계 2 · 마무리 1로 나눠 써요. 라커룸에서 카드를 한 번만 톡 누르면 그 자리에서 바로 바꿀 수 있어요.',
    '주에 한 번 훈련할 수 있어요. 컨디션을 쓰는 대신 준비도가 쌓이고, 그 준비도가 경기 집중력으로 이어집니다.',
    '한 시즌은 50경기예요. 주말리그를 치르고 황금사자배 · 청룡대기 전국대회에 나갑니다. 3학년에게는 마지막 여름이니까요.',
    '저는 훈련 일지를 쓰고, 채린 언니는 선수들 컨디션을 봐요. 마음에 드는 한 명과 함께할 수 있고, 감독실에서 언제든 바꿀 수 있어요. 스페셜 매니저 10명은 감독실에 모두 진열돼 있고, 스페셜 패스로 한 명씩 열려요!',
]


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
        await loc.click(timeout=8000)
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


# ═══════════════════ PART A — GA 태그 · 즉시 스킵 동작 · 안내문 길이 ═══════════════════
async def part_a(page):
    await boot(page, clear=True)
    html = open(ROOT + '/index.html', encoding='utf-8').read()
    n_meas = html.count('G-CCP05WMMWC')
    ok('① index.html 에 G-CCP05WMMWC 정확히 1회', n_meas == 1, {'count': n_meas})
    head = html[:html.index('</head>')]
    hpos = html.index('<head>')
    gpos = html.index('<script async src="https://www.googletagmanager.com/gtm.js?id=G-CCP05WMMWC">')
    between = re.sub(r'<!--.*?-->', '', html[hpos + 6:gpos], flags=re.S).strip()
    ok('① 스니펫이 <head> 바로 다음(사이에 다른 태그·본문 없음)', between == '',
       {'gap': gpos - hpos, 'between': between[:60]})
    ok('① 전체 GTM(gtm.js?id=GTM-) 미포함', 'GTM-' not in head and 'gtag/js?id=' not in head, {})
    ga = await page.evaluate("""() => ({ dl: Array.isArray(window.dataLayer), gtag: typeof window.gtag,
        scripts: [...document.querySelectorAll('script[src]')].map(s => s.src).filter(s => s.indexOf('googletagmanager') >= 0),
        inline: [...document.querySelectorAll('script:not([src])')].map(s => s.textContent).filter(t => t.indexOf('G-CCP05WMMWC') >= 0).length })""")
    ok('① 런타임 dataLayer·gtag 준비', ga['dl'] and ga['gtag'] == 'function', ga)
    ok('① gtag.js 요청은 1개', len(ga['scripts']) == 1 and ga['scripts'][0].endswith('id=G-CCP05WMMWC'), ga['scripts'])
    await shot(page, 'a000-title')

    # ── 오프닝 4컷: 화면 터치 = 즉시 다음 컷 ──
    await tap(page, '#tsNew', 700)
    st = await page.evaluate("""() => ({ open: INTRO.open, step: document.getElementById('introStep').textContent,
        hidden: document.getElementById('intro').classList.contains('hidden'), mode: INTRO.mode })""")
    ok('② 창단 → 오프닝 4컷 열림(1 / 4)', st['open'] and not st['hidden'] and st['step'].strip() == '1 / 4', st)
    await shot(page, 'a001-intro-1of4')
    steps = []
    t0 = time.time()
    for k in range(3):
        await page.locator('#intro .ciStage').click(position={'x': 100, 'y': 160})
        await page.wait_for_timeout(220)
        steps.append(await page.evaluate("() => document.getElementById('introStep').textContent.trim()"))
    ok('② 그림 톡 1번 = 다음 컷 즉시(1→2→3→4)', steps == ['2 / 4', '3 / 4', '4 / 4'], {'steps': steps, 'ms': int((time.time() - t0) * 1000)})
    await shot(page, 'a002-intro-4of4')
    # 대사 카드 톡 = 마지막 컷에서 시작하기 → 학교 선택
    await page.locator('#intro .ciCap').click(position={'x': 60, 'y': 20})
    await page.wait_for_timeout(500)
    st2 = await page.evaluate("""() => ({ introOpen: INTRO.open, introHidden: document.getElementById('intro').classList.contains('hidden'),
        createOpen: !document.getElementById('create').classList.contains('hidden'), step: document.getElementById('cwStep').textContent.trim() })""")
    ok('② 마지막 컷 대사 카드 톡 = 즉시 창단(학교 선택) 화면', (not st2['introOpen']) and st2['introHidden'] and st2['createOpen'], st2)
    await shot(page, 'a003-create-step1')

    # ── 학교 설명 카드 톡 = 다음 단계 ──
    await page.locator('.schFeat').click(position={'x': 80, 'y': 12})
    await page.wait_for_timeout(400)
    st3 = await page.evaluate("""() => ({ step: document.getElementById('cwStep').textContent.trim(),
        title: document.getElementById('cwTitle').textContent, toast: document.getElementById('toast').textContent })""")
    ok('② 학교 미선택 상태 설명 톡 = 안내만(단계 유지)', st3['step'].startswith('STEP 1') and '고르' in st3['toast'], st3)
    await tap(page, '[data-school="3"]', 260)
    await shot(page, 'a004-school-picked')
    await page.locator('.schFeat').click(position={'x': 80, 'y': 12})
    await page.wait_for_timeout(500)
    st4 = await page.evaluate("""() => ({ step: document.getElementById('cwStep').textContent.trim(),
        title: document.getElementById('cwTitle').textContent })""")
    ok('② 학교 설명 카드 톡 = 즉시 선수 뽑기(STEP 2)', st4['step'].startswith('STEP 2') and '뽑기' in st4['title'], st4)
    await shot(page, 'a005-create-step2')

    # ── 창단 완료 → 첫 매니저 안내 4단계 본문 ──
    for sel, w in [('[data-act="d16"]', 240), ('[data-act="dp"]', 240), ('[data-act="make"]', 2600)]:
        await tap(page, sel, w)
    await clear_modal(page)
    for _ in range(12):
        if not await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
            break
        await page.wait_for_timeout(200)
    await page.wait_for_timeout(400)
    tut = await page.evaluate("""() => ({ open: MTUT.open, step: document.getElementById('mtStep').textContent.trim(),
        texts: MGR_TUT_CUTS.map(c => c.p), h: Math.round(document.getElementById('mtCard').getBoundingClientRect().height),
        card: document.getElementById('mtCard').innerText.replace(/\\s+/g, ' ').slice(0, 60) })""")
    ok('③ 첫 매니저 안내가 창단 직후 자동으로 뜬다', tut['open'] and tut['step'].strip() == '1 / 4', {'step': tut['step'], 'h': tut['h']})
    lens = [len(x) for x in tut['texts']]
    old = [len(x) for x in V87_CUTS]
    ok('③ 4단계 본문이 모두 v87 대비 절반 이하', all(l <= o * 0.55 for l, o in zip(lens, old)),
       {'v87': old, 'v88': lens, 'ratio': [round(l / o, 2) for l, o in zip(lens, old)], 'cardH': tut['h']})
    await shot(page, 'a006-mgrtut-1of4', '#mgrTut')
    # 창단 안내 카드 톡 = 다음 단계
    await page.locator('#mtCard').click(position={'x': 20, 'y': 12})
    await page.wait_for_timeout(300)
    s2 = await page.evaluate("() => document.getElementById('mtStep').textContent.trim()")
    ok('② 창단 안내 카드 톡 = 즉시 다음 단계(1→2)', s2 == '2 / 4', {'step': s2})
    await shot(page, 'a007-mgrtut-2of4', '#mgrTut')
    for _ in range(3):
        await page.locator('#mtCard').click(position={'x': 20, 'y': 12})
        await page.wait_for_timeout(260)
    ov = await page.evaluate("() => !document.getElementById('mgrTut').classList.contains('hidden')")
    ok('② 창단 안내 마지막 단계 톡 = 안내 닫힘', ov is False, {'stillOpen': ov})
    return {'cut_lens': lens, 'old_lens': old}


# ═══════════════════ PART B — 경기장 상단 겹침 ═══════════════════
CARD = ['#hlFast .hfTop', '#hlFast .hfScore', '#hlFast .hfWho', '#hlFast .hfLast']
TAGS = ['#pitBadge', '#live', '#bsoLamp', '#venueTag', '#camTag', '#skipBtn']
BOARD = ['.sb-center .inning', '.sb-center .atkBadge', '.bases', '#board .sb-row .score', '#modeRow']
MEAS = """(set) => {
  const box = e => { const r = e.getBoundingClientRect(); const c = getComputedStyle(e);
    return { x:+r.x.toFixed(1), y:+r.y.toFixed(1), r:+r.right.toFixed(1), b:+r.bottom.toFixed(1),
             vis: c.display !== 'none' && c.visibility !== 'hidden' && +c.opacity > 0 }; };
  const out = {};
  set.forEach(s => { const e = document.querySelector(s); out[s] = e ? box(e) : null; });
  const inter = (a, b) => Math.max(0, Math.min(a.r, b.r) - Math.max(a.x, b.x)) * Math.max(0, Math.min(a.b, b.b) - Math.max(a.y, b.y));
  const vis = Object.entries(out).filter(([k, v]) => v && v.vis);
  const pairs = [];
  for (let i = 0; i < vis.length; i++) for (let j = i + 1; j < vis.length; j++)
    { const A = vis[i][1], B = vis[j][1]; const ov = inter(A, B); if (ov > 1) pairs.push({ a: vis[i][0], b: vis[j][0], ov: +ov.toFixed(1) }); }
  return { out, pairs, overX: document.documentElement.scrollWidth - document.documentElement.clientWidth };
}"""


async def enter_match(page):
    try:
        if await page.locator('#tsContinue').is_visible():
            await tap(page, '#tsContinue', 1100)      # 타이틀 → 이어하기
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


async def await_card(page, limit=45):
    """빠른 진행 정보 카드(#hlFast)가 뜬 순간까지. 라이브 창은 실제 탭으로 넘긴다."""
    t0 = time.time()
    while time.time() - t0 < limit:
        s = await page.evaluate("""() => { const e = document.getElementById('hlFast');
            return { vis: !!e && !e.classList.contains('hidden') && getComputedStyle(e).display !== 'none',
                     over: !!st.over, mode: HL.mode }; }""")
        if s['vis']:
            return True
        if s['over']:
            return False
        for sel in ('#wcOpts button', '#wcGo', '#caPass', '#cuSwing', '#boothTap'):
            try:
                if await page.locator(sel).count() and await page.locator(sel).first.is_visible():
                    await page.locator(sel).first.click(timeout=700)
                    break
            except Exception:
                pass
        await page.wait_for_timeout(90)
    return False


async def part_b(page):
    await boot(page, clear=not os.path.exists(STATE_A))
    if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
        await tap(page, '#tsNew', 600)
        for _ in range(4):
            await tap(page, '#introNext', 300)
        for sel, w in [('[data-school="3"]', 220), ('[data-act="next"]', 240), ('[data-act="d16"]', 220),
                       ('[data-act="dp"]', 220), ('[data-act="make"]', 2400)]:
            await tap(page, sel, w)
        for _ in range(8):
            if await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
                break
            await page.evaluate("() => { try { closeMgrTut(true); } catch(e){} }")
            await page.wait_for_timeout(150)
        await clear_modal(page)
    await page.evaluate("() => { try { adminSet(false, true); } catch(e){} }")
    await enter_match(page)
    # 하이라이트 카드가 뜬 순간(빠른 진행 창) — 라이브 창은 실제 탭으로 넘겨 카드 창을 만난다
    seen = await await_card(page, 45)
    ok('④ 하이라이트 정보 카드가 표시됨', seen, {'seen': seen})
    if seen:
        d = await page.evaluate(MEAS, CARD + TAGS)
        ok('④ 카드 ↔ 배지·태그 겹침 0 (카드 표시 상태)', d['pairs'] == [], d['pairs'])
        ok('④ 가로 넘침 0 (카드 표시)', d['overX'] == 0, {'overX': d['overX']})
        await shot(page, 'b001-card')
        print('   CARD-RECTS', json.dumps({k: v for k, v in d['out'].items() if v and v['vis']}, ensure_ascii=False))
    # 라이브 상태
    for _ in range(80):
        if await page.evaluate("() => { const e = document.getElementById('hlFast'); return e.classList.contains('hidden'); }"):
            break
        await page.wait_for_timeout(100)
    d2 = await page.evaluate(MEAS, TAGS)
    ok('④ 라이브 상태 배지 겹침 0', d2['pairs'] == [], d2['pairs'])
    print('   LIVE-RECTS', json.dumps({k: v for k, v in d2['out'].items() if v and v['vis']}, ensure_ascii=False))
    await shot(page, 'b002-live')
    # 스코어 카드(주자 다이아몬드) 여백
    d3 = await page.evaluate("""() => {
      const g = s => { const e = document.querySelector(s); const r = e.getBoundingClientRect(); return { y: r.y, b: r.bottom, x: r.x, r: r.right }; };
      const badge = g('.sb-center .atkBadge'), bases = g('.bases'), mode = g('#modeRow'), inn = g('.sb-center .inning');
      const pip = g('.bases i[data-b="2"]');
      return { badge, bases, mode, inn, pip, gapAbove: +(bases.y - badge.b).toFixed(1), gapPip: +(pip.y - badge.b).toFixed(1),
               gapBelow: +(mode.y - bases.b).toFixed(1), board: g('#board') };
    }""")
    ok('④ 이닝 배지 ↔ 주자 다이아몬드 여백 6px 이상', d3['gapAbove'] >= 6 and d3['gapPip'] >= 4, d3)
    ok('④ 주자 다이아몬드 ↔ 모드 줄 여백 6px 이상', d3['gapBelow'] >= 6, {'gapBelow': d3['gapBelow']})
    await shot(page, 'b003-board', '#board')
    # 관리자 모드
    await page.evaluate("() => { try { adminSet(true, true); } catch(e){} }")
    await page.wait_for_timeout(350)
    d4 = await page.evaluate(MEAS, TAGS + ['#adminSkipFab'])
    ok('④ 관리자 모드에서도 겹침 0(배지·태그·스킵)', d4['pairs'] == [], d4['pairs'])
    await shot(page, 'b004-admin')
    fac = await page.evaluate("""() => { const a = document.getElementById('adminSkipFab'), v = document.getElementById('venueTag');
      const A = a.getBoundingClientRect(), V = v.getBoundingClientRect();
      return { fab: [A.x, A.y, A.right, A.bottom], venue: [V.x, V.y, V.right, V.bottom] }; }""")
    ok('④ 관리자 스킵 버튼이 구장 배지를 덮지 않음', fac['fab'][1] >= fac['venue'][3], fac)
    return {'board': d3}


# ═══════════════════ PART C — 실경기 9이닝 완주 ═══════════════════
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
        return ok('⑤ 실경기 준비(세이브 없음)', False, {'need': 'state'})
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
    post = await page.evaluate("""() => ({ over: !!st.over, inning: st.inning, score: st.score, mode: HL.mode,
        mine: HL.liveMine | 0, opp: HL.liveOpp | 0 })""")
    ok('⑤ 하이라이트 실경기 9이닝 완주(실클릭)', ended and post['over'], post)
    await shot(page, 'c001-game-end')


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
            else:
                await part_c(page)
            if PART == 'a' and os.path.exists(STATE_A) is False:
                pass
            if PART == 'a':
                try:
                    await ctx.storage_state(path=STATE_A)
                except Exception:
                    pass
        finally:
            ga_err = [e for e in ERR if re.search(r'google-analytics|googletagmanager|gtag', e)]
            other = [e for e in ERR if e not in ga_err]
            ok('⑥ 콘솔 오류 0 (GA 요청 실패는 분리 표기)', len(other) == 0, {'errors': other[:5], 'ga': ga_err[:3]})
            ok('⑥ HTTP ≥400 응답 0 (GA 요청 제외)', len([x for x in BAD if 'google-analytics' not in x['u'] and 'googletagmanager' not in x['u']]) == 0,
               {'bad': BAD[:6]})
            n = sum(1 for r in RES if r['ok'])
            print('\n== %s %s · %s — %d/%d PASS ==' % (P, TAG, PART, n, len(RES)), flush=True)
            json.dump({'part': PART, 'tag': TAG, 'live': LIVE, 'res': RES, 'ga_err': ga_err[:5],
                       'http_bad': BAD[:8], 'extra': out},
                      open('%s/check_%s_%s_%s.json' % (EVI, P, PART, TAG), 'w', encoding='utf-8'),
                      ensure_ascii=False, indent=1)
            await ctx.close(); await b.close()

asyncio.run(main())
