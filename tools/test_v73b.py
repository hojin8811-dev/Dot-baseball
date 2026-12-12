"""v73b 검수 — ① 경기 중 '경기 종료 · 0 : 0' 잔상 0  ② 오늘의 마운드 마지막 카드가 하단 바에 가리지 않음

①  결과서(#overlay)는 숨김일 때 display:none — 어떤 상태에서도 '경기 종료 · 0 : 0' 영역이 그려지지 않는다
    · 새 경기 세팅 시 결과서 내용까지 비운다(clearResultOverlay)
    · 상대 학교 화면을 열었다 닫으면: 경기 중이면 경기로, 홈에서 왔으면 홈으로 (빈 결과서가 되살아나지 않는다)
②  마운드 시트는 #mBody.mndBody > .mndScroll(목록 스크롤) + .mndFoot(버튼 바) flex 분리
    · 스크롤 최하단·중간 어디서도 .mndFoot 이 어떤 .mndRow 도 덮지 않는다(겹침 0px)
    · 마지막 카드의 버튼이 elementFromPoint 로 자기 자신을 잡는다(가려지지 않음)
usage: python3 tools/test_v73b.py
"""
import asyncio, functools, http.server, json, os, socketserver, sys, threading
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v73b'
BASE = ['']
VER = '73b'
SHOTS = f'{ROOT}/preview'
PASS, FAIL = [], []


def ck(name, ok, detail=''):
    (PASS if ok else FAIL).append((name, detail))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  << ' + str(detail)[:400]))


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    handler = functools.partial(Q, directory=ROOT)
    httpd = socketserver.ThreadingTCPServer(('127.0.0.1', 0), handler)
    httpd.daemon_threads = True
    BASE[0] = 'http://127.0.0.1:%d/' % httpd.server_address[1]
    httpd.serve_forever()


async def make_club(page):
    await page.evaluate("() => { try { document.getElementById('introSkip').click(); } catch(e){} }")
    await page.wait_for_timeout(400)
    await page.evaluate("() => openCreate()")
    await page.wait_for_timeout(500)
    await page.click('[data-school="4"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="next"]'); await page.wait_for_timeout(250)
    await page.click('[data-act="d16"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="dp"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="make"]'); await page.wait_for_timeout(1800)
    t = await page.evaluate("() => __G.v38 ? __G.v38.tut : null")
    if t and t.get('visible'):
        await page.evaluate("() => __G.v38.tutClose(true)"); await page.wait_for_timeout(300)


GHOST_SCAN = """() => {
  const vis = el => { let o = 1; for (let p = el; p; p = p.parentElement) { const c = getComputedStyle(p);
      if (c.display === 'none' || c.visibility === 'hidden') return 0; o = Math.min(o, +c.opacity); } return o; };
  const hits = [];
  for (const el of document.querySelectorAll('body *')) {
    if (el.querySelector('*')) continue;
    const t = (el.textContent || '').trim(); if (!t) continue;
    /* 잔상 = 제목 '경기 종료' 자체 또는 '0 : 0' 점수 — 캐스터 대사('경기 종료! …')는 제외 */
    if (!(/^경기 종료$/.test(t) || /0 *: *0/.test(t))) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) continue;
    if (vis(el) <= .02) continue;
    hits.push({ id: el.id || null, text: t, rect: [Math.round(r.left), Math.round(r.top)] });
  }
  const ov = document.getElementById('overlay');
  return { hits, ovHidden: ov.classList.contains('hidden'), ovDisplay: getComputedStyle(ov).display,
           ovTitle: document.getElementById('ovTitle').textContent, ovScore: document.getElementById('ovScore').textContent,
           inning: document.getElementById('inningTxt').textContent };
}"""

MOUND = """() => {
  openMound('season');
  const body = document.getElementById('mBody');
  const sc = body.querySelector('.mndScroll');
  const rows = [...body.querySelectorAll('.mndRow')];
  const foot = body.querySelector('.mndFoot');
  const res = { cls: body.className, scroll: !!sc, rows: rows.length, foot: !!foot };
  res.steps = {};
  const last = rows[rows.length - 1];
  const btns = [...last.querySelectorAll('button')];
  const probe = (label) => {
    const fr = foot.getBoundingClientRect(), sr = sc.getBoundingClientRect(), br = body.getBoundingClientRect();
    let worst = 0;
    /* 스크롤 영역 밖으로 잘려 나간(그려지지 않는) 부분은 겹침으로 세지 않는다 */
    for (const r of rows) {
      const rr = r.getBoundingClientRect();
      const top = Math.max(rr.top, sr.top), bot = Math.min(rr.bottom, sr.bottom);
      if (bot - top <= 0) continue;
      const ov = Math.min(bot, fr.bottom) - Math.max(top, fr.top);
      if (ov > worst) worst = ov;
    }
    const lr = last.getBoundingClientRect();
    const inView = lr.top >= sr.top - .5 && lr.bottom <= sr.bottom + .5 && lr.height > 1;
    const covered = [];
    if (inView) for (const b of btns) {
      const r = b.getBoundingClientRect();
      if (r.width < 1) { covered.push('zero'); continue; }
      const el = document.elementFromPoint(Math.round(r.left + r.width / 2), Math.round(r.top + r.height / 2));
      if (!el || !(el === b || b.contains(el))) covered.push((el && (el.className || el.id || el.tagName)) || 'none');
    }
    res.steps[label] = { scrollTop: Math.round(sc.scrollTop), bodyScrolls: body.scrollHeight > body.clientHeight + 1,
      lastInView: inView, lastBottom: Math.round(lr.bottom), footTop: Math.round(fr.top), footBottom: Math.round(fr.bottom),
      scrollBottom: Math.round(sr.bottom), overlapMax: Math.round(worst), covered,
      lastVisibleAboveBar: sr.bottom <= fr.top + .5 && (!inView || lr.bottom <= fr.top + .5),
      footInsideBody: fr.bottom <= br.bottom + .5 };
  };
  sc.scrollTop = 0; probe('top');
  sc.scrollTop = Math.round((sc.scrollHeight - sc.clientHeight) / 2); probe('mid');
  sc.scrollTop = sc.scrollHeight; probe('bottom');
  return res;
}"""


async def run(w, h):
    suf = f'{w}x{h} · '
    errs, bad = [], []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True)
        page = await ctx.new_page()
        page.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        page.on('pageerror', lambda e: errs.append('PAGEERROR ' + str(e)))
        page.on('response', lambda r: bad.append(f'{r.status} {r.url[-50:]}') if r.status >= 400 else None)
        await page.goto(BASE[0] + f'?v={VER}', wait_until='load'); await page.wait_for_timeout(1300)
        await make_club(page)
        await page.wait_for_timeout(700)
        await page.evaluate("() => showHub('dash')")
        await page.wait_for_timeout(400)

        # ══ ② 마운드 시트 — 마지막 카드 가림 ══════════════════════════════
        md = await page.evaluate(MOUND)
        await page.wait_for_timeout(250)
        await page.screenshot(path=f'{SHOTS}/{w}x{h}_v73b_mound_bottom.png')
        ck(suf + 'v73b · 마운드 시트 = .mndScroll(목록) + .mndFoot(바) 분리', md['scroll'] and md['foot'] and md['rows'] == 10,
           json.dumps({k: md[k] for k in ('cls', 'scroll', 'rows', 'foot')}, ensure_ascii=False))
        for label in ('top', 'mid', 'bottom'):
            st = md['steps'][label]
            ck(suf + f'v73b · 마운드 {label} — 바가 카드를 덮지 않음(겹침 {st["overlapMax"]}px)', st['overlapMax'] <= 0,
               json.dumps(st, ensure_ascii=False))
            ck(suf + f'v73b · 마운드 {label} — 마지막 카드 버튼 가림 0', st['covered'] == [],
               json.dumps(st['covered'], ensure_ascii=False))
        sb = md['steps']['bottom']
        ck(suf + f'v73b · 마운드 최하단 — 마지막 카드 전체가 바 위({sb["lastBottom"]} ≤ {sb["footTop"]}) · 바가 모달 안',
           sb['lastVisibleAboveBar'] and sb['footInsideBody'] and not sb['bodyScrolls'],
           json.dumps(sb, ensure_ascii=False))
        await page.evaluate("() => { const s = document.querySelector('#mBody .mndScroll'); if (s) s.scrollTop = s.scrollHeight; }")
        await page.wait_for_timeout(200)
        await page.screenshot(path=f'{SHOTS}/{w}x{h}_v73b_mound_scrolled.png')

        # 시작 버튼이 실제로 눌리는지(바가 살아 있는지)
        await page.evaluate("() => { const b = document.querySelector('#mBody [data-mgo]'); if (b) b.click(); }")
        await page.wait_for_timeout(1500)
        g = await page.evaluate("() => ({started: st.started, over: st.over, stage: st.stage, modal: document.getElementById('modal').classList.contains('show'), mode: MOUND.mode, season: !!SEASON.d, err: (window.__lastErr||'')})")
        ck(suf + 'v73b · 마운드 [이대로 경기 시작] → 경기 시작', g['started'] and not g['modal'], json.dumps(g, ensure_ascii=False) + ' errs=' + json.dumps(errs[:3], ensure_ascii=False))

        # ══ ① 새 경기 진행 중 '경기 종료 · 0 : 0' 잔상 ═════════════════════
        await page.wait_for_timeout(1500)
        ghost = await page.evaluate(GHOST_SCAN)
        await page.screenshot(path=f'{SHOTS}/{w}x{h}_v73b_game_running.png')
        ck(suf + 'v73b · 새 경기 진행 중 결과서 잔상 0', ghost['hits'] == [] and ghost['ovHidden'], json.dumps(ghost, ensure_ascii=False))
        ck(suf + 'v73b · 결과서 숨김 = display:none (영역 자체가 안 그려짐)', ghost['ovDisplay'] == 'none', ghost['ovDisplay'])

        # 경기 중 상대 학교 화면 열었다 닫기 → 경기로 복귀(결과서 안 뜸)
        await page.evaluate("() => { st.paused = false; showSelect(); }")
        await page.wait_for_timeout(500)
        await page.evaluate("() => backToGame()")
        await page.wait_for_timeout(600)
        back = await page.evaluate(GHOST_SCAN)
        sel_hidden = await page.evaluate("() => document.getElementById('select').classList.contains('hidden')")
        ck(suf + 'v73b · 경기 중 학교 화면 → 뒤로: 잔상 0 · 선택 화면 닫힘', back['hits'] == [] and sel_hidden,
           json.dumps({'hits': back['hits'], 'sel_hidden': sel_hidden}, ensure_ascii=False))

        # ══ 경기 종료 → 결과서 정상 표시 → 홈 → 학교 화면 ← 뒤로 (예전 잔상 경로) ══
        for i in range(8):
            await page.evaluate("() => { try { adminSkipGame(); } catch(e){} }")
            await page.wait_for_timeout(1100)
            if await page.evaluate("() => st.over"):
                break
        await page.wait_for_timeout(2200)
        fin = await page.evaluate(GHOST_SCAN)
        ck(suf + 'v73b · 경기 종료 → 결과서 정상 표시(승패·점수 채워짐)',
           (not fin['ovHidden']) and fin['ovTitle'] in ('승리!', '패배', '무승부') and ':' in fin['ovScore'],
           json.dumps({k: fin[k] for k in ('ovHidden', 'ovTitle', 'ovScore')}, ensure_ascii=False))
        await page.screenshot(path=f'{SHOTS}/{w}x{h}_v73b_result.png')
        await page.evaluate("() => { const b = document.getElementById('btnTeams2'); if (b) b.click(); }")
        await page.wait_for_timeout(1500)
        # 홈에서 학교 화면 열었다 닫기 — 빈 결과서가 되살아나면 안 된다
        await page.evaluate("() => { try { closeModal(); } catch(e){} showSelect(); }")
        await page.wait_for_timeout(600)
        await page.evaluate("() => backToGame()")
        await page.wait_for_timeout(800)
        hub_state = await page.evaluate("""() => ({ hits: (() => { const out = [];
            for (const el of document.querySelectorAll('body *')) { if (el.querySelector('*')) continue;
              const t = (el.textContent || '').trim(); if (!t || !(/^경기 종료$/.test(t) || /0 *: *0/.test(t))) continue;
              const r = el.getBoundingClientRect(); if (r.width < 1) continue;
              const cs = getComputedStyle(el); let o = 1; for (let p = el; p; p = p.parentElement) {
                const c = getComputedStyle(p); if (c.display === 'none' || c.visibility === 'hidden') o = 0; o = Math.min(o, +c.opacity); }
              if (o > .02) out.push(t); } return out; })(),
            hub: !document.getElementById('hub').classList.contains('hidden'),
            ov: !document.getElementById('overlay').classList.contains('hidden') })""")
        await page.screenshot(path=f'{SHOTS}/{w}x{h}_v73b_hub_after_back.png')
        ck(suf + 'v73b · 홈 → 학교 화면 ← 뒤로: 홈 유지 · 빈 결과서 0',
           hub_state['hub'] and (not hub_state['ov']) and hub_state['hits'] == [], json.dumps(hub_state, ensure_ascii=False))

        ck(suf + '콘솔 오류 0', errs == [], errs[:4])
        ck(suf + 'HTTP≥400 0', bad == [], bad[:4])
        await b.close()


async def main():
    os.makedirs(SHOTS, exist_ok=True)
    t = threading.Thread(target=serve, daemon=True); t.start()
    await asyncio.sleep(0.4)
    for (w, h) in [(390, 844), (390, 680), (360, 800)]:
        await run(w, h)
    print(f'\n=== {len(PASS)} PASS / {len(FAIL)} FAIL ===')
    if FAIL:
        for n, d in FAIL:
            print('FAIL', n, d[:200])
        sys.exit(1)


asyncio.run(main())
