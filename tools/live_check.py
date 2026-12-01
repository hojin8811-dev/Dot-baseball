"""v3 라이브/로컬 검수 — 844×390 기본 + 실제 폰 가로 가용 뷰포트 780×260(주소창·내비바 제외) 확인.

확인 항목
  · 폰 가로 780×260: 구단 선택 `플레이 볼` 버튼이 뷰포트 안에 완전히 보이고 클릭되어 9이닝 화면까지 잘림 0
  · 844×390: 구단 선택(10구단) → 플레이 볼 → 9이닝 자동 중계 · 불펜/벤치 실제 교체 · 순위표 10팀 · 종료 오버레이
  · 스테이지 자동 스케일(844×390 고정 무대 × 비율 유지 배율) · 뷰포트 밖으로 나간 요소 0 · 문서 넘침 0
  · 구단 카드 전적(`58-42`) 한 줄 유지
  · 콘솔 오류 0 · requestfailed 0 · HTTP 4xx/5xx 0 · 깨진 이미지 0

사용법:
  LD_LIBRARY_PATH=/workspace/.libs python3 tools/live_check.py                     # 로컬 http 서버
  LD_LIBRARY_PATH=/workspace/.libs python3 tools/live_check.py https://hojin8811-dev.github.io/Dot-baseball/?v=3
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8821
TAG = "v3"
VW, VH = 844, 390            # 기준 무대(스테이지) 크기
PHONE_W, PHONE_H = 780, 260  # 실제 폰 가로 브라우저의 가용 뷰포트(상단 주소창 + 하단 내비바 제외)

PROBE = """() => {
  const app = document.getElementById('app');
  const ar = app.getBoundingClientRect();
  const d = document.documentElement;
  const over = [...document.querySelectorAll('#app *')].filter(el => {
    const r = el.getBoundingClientRect();
    return r.width > 0 && (r.right > innerWidth + 0.6 || r.left < -0.6 || r.bottom > innerHeight + 0.6 || r.top < -0.6);
  }).map(el => el.id || el.tagName + '.' + (el.className && el.className.baseVal === undefined ? el.className : '')).slice(0, 8);
  const play = document.getElementById('btnPlay');
  const pr = play.getBoundingClientRect();
  const cards = [...document.querySelectorAll('.tcard')].map(c => {
    const nm = c.querySelector('.nm').getBoundingClientRect();
    const rec = c.querySelector('.rec');
    const rr = rec.getBoundingClientRect();
    return { rec: rec.textContent, lines: rec.getClientRects().length, overlap: nm.right > rr.left + 0.5,
             inside: rr.right <= c.getBoundingClientRect().right + 0.5 };
  });
  return {
    scale: parseFloat(app.getAttribute('data-scale')) || 1,
    innerW: innerWidth, innerH: innerHeight,
    appRect: [Math.round(ar.left), Math.round(ar.top), Math.round(ar.right), Math.round(ar.bottom)],
    appInside: ar.left >= -0.6 && ar.top >= -0.6 && ar.right <= innerWidth + 0.6 && ar.bottom <= innerHeight + 0.6,
    scrollW: d.scrollWidth, scrollH: d.scrollHeight,
    overflow: over,
    play: { box: [Math.round(pr.left), Math.round(pr.top), Math.round(pr.right), Math.round(pr.bottom)],
            w: Math.round(pr.width), h: Math.round(pr.height),
            inView: pr.left >= -0.6 && pr.top >= -0.6 && pr.right <= innerWidth + 0.6 && pr.bottom <= innerHeight + 0.6 },
    cardLines: cards.map(c => c.lines), cardOverlap: cards.filter(c => c.overlap).map(c => c.rec),
    cardOutside: cards.filter(c => !c.inside).map(c => c.rec),
    rec: cards.map(c => c.rec)
  };
}"""

GAME_PROBE = """() => {
  const s = window.__G.state;
  const d = document.documentElement;
  const over = [...document.querySelectorAll('#app *')].filter(el => {
    const r = el.getBoundingClientRect();
    return r.width > 0 && (r.right > innerWidth + 0.6 || r.left < -0.6 || r.bottom > innerHeight + 0.6 || r.top < -0.6);
  }).map(el => el.id || el.tagName + '.' + (el.className && el.className.baseVal === undefined ? el.className : '')).slice(0, 8);
  const act = document.getElementById('actions').getBoundingClientRect();
  const cap = document.getElementById('caption').getBoundingClientRect();
  const imgs = [...document.images];
  return {
    title: document.title, scrollW: d.scrollWidth, scrollH: d.scrollHeight,
    innerW: innerWidth, innerH: innerHeight, scale: parseFloat(document.getElementById('app').getAttribute('data-scale')) || 1,
    overflow: over,
    actions: [Math.round(act.top), Math.round(act.bottom)],
    caption: [Math.round(cap.top), Math.round(cap.bottom)],
    actionsInView: act.bottom <= innerHeight + 0.6 && act.left >= -0.6 && act.right <= innerWidth + 0.6,
    imgs: imgs.length, broken: imgs.filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src')),
    sprites: Object.keys(SPRITES || {}).length,
    spriteBroken: Object.keys(SPRITES || {}).filter(k => !SPRITES[k].naturalWidth),
    game: { over: s.over, inning: s.inning, half: s.half, score: s.score, hits: s.hits, errors: s.errors,
            line: s.line, pitches: s.delivered },
    ovTitle: document.getElementById('ovTitle').textContent,
    ovScore: document.getElementById('ovScore').textContent,
    ovText: document.getElementById('ovText').textContent,
    ovInside: (() => { const r = document.querySelector('.ovbox').getBoundingClientRect();
      return r.left >= -0.6 && r.top >= -0.6 && r.right <= innerWidth + 0.6 && r.bottom <= innerHeight + 0.6; })()
  };
}"""


async def new_page(browser, target, vw, vh, errs, failed, bad_resp):
    ctx = await browser.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=2.625)
    page = await ctx.new_page()
    page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.on("response", lambda r: bad_resp.append(f"{r.status} {r.url}") if r.status >= 400 else None)
    await page.goto(target, wait_until="networkidle")
    await page.wait_for_function(
        "window.__G && document.querySelector('#bPort') && document.querySelector('#bPort').naturalWidth > 0",
        timeout=25000)
    await page.wait_for_timeout(900)
    return ctx, page


async def phone_pass(browser, target, errs, failed, bad_resp):
    """780×260 — 실제 폰 가로. 선택 화면에서 플레이 볼이 완전히 보이고 클릭 → 9이닝까지 잘림 없이."""
    ctx, page = await new_page(browser, target, PHONE_W, PHONE_H, errs, failed, bad_resp)
    sel = await page.evaluate(PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_select.png"))
    print(f"[phone {PHONE_W}x{PHONE_H}] select scale={sel['scale']} app={sel['appRect']} inside={sel['appInside']} "
          f"play={sel['play']['box']} {sel['play']['w']}x{sel['play']['h']} inView={sel['play']['inView']} "
          f"scroll={sel['scrollW']}x{sel['scrollH']}", flush=True)
    print(f"[phone] cardLines={sorted(set(sel['cardLines']))} overlap={sel['cardOverlap']} "
          f"outside={sel['cardOutside']} rec={sel['rec'][:3]}", flush=True)

    await page.click("#btnPlay")
    await page.wait_for_timeout(900)
    started = await page.evaluate("() => ({my:__G.state.my, home:__G.state.home, away:__G.state.away, started:__G.state.started})")
    await page.evaluate("() => { __G.pause(false); __G.sim(30); for(let i=0;i<400 && __G.phase!=='idle';i++) __G.sim(.1); __G.pause(true); }")
    await page.wait_for_timeout(250)
    live = await page.evaluate(GAME_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_live.png"))
    print(f"[phone] start {json.dumps(started, ensure_ascii=False)}", flush=True)
    print(f"[phone] live scale={live['scale']} overflow={live['overflow']} actions={live['actions']} "
          f"inView={live['actionsInView']} caption={live['caption']} scroll={live['scrollW']}x{live['scrollH']}", flush=True)

    # 9이닝 완주 — 잘림 없이 종료 오버레이까지
    await page.evaluate("""() => { __G.pause(false); __G.auto(true);
        for (let i=0;i<16 && !__G.state.over;i++) __G.sim(400); }""")
    await page.wait_for_timeout(400)
    end = await page.evaluate(GAME_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_end.png"))
    print(f"[phone] game {json.dumps(end['game'], ensure_ascii=False)}", flush=True)
    print(f"[phone] overlay {end['ovTitle']} / {end['ovScore']} / {end['ovText']} inside={end['ovInside']}", flush=True)
    print(f"[phone] page {json.dumps({k: end[k] for k in ('title','scrollW','scrollH','innerW','innerH','overflow','imgs','broken','spriteBroken','sprites')}, ensure_ascii=False)}", flush=True)

    ok = (sel["appInside"] and sel["play"]["inView"] and started["started"]
          and not sel["overflow"] and not live["overflow"] and live["actionsInView"]
          and set(sel["cardLines"]) == {1} and not sel["cardOverlap"] and not sel["cardOutside"]
          and sel["scrollW"] <= PHONE_W and sel["scrollH"] <= PHONE_H
          and end["game"]["over"] and end["game"]["inning"] >= 9 and end["ovInside"]
          and not end["broken"] and not end["spriteBroken"])
    await ctx.close()
    return ok


async def main_pass(browser, target, errs, failed, bad_resp):
    """844×390 — 기준 무대. 구단 선택 → 9이닝 → 불펜/벤치/순위/종료 오버레이."""
    ctx, page = await new_page(browser, target, VW, VH, errs, failed, bad_resp)

    # ── 1. 구단 선택 화면
    sel = await page.evaluate(PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_select.png"))
    print(f"[main] select scale={sel['scale']} app={sel['appRect']} inside={sel['appInside']} "
          f"play inView={sel['play']['inView']} scroll={sel['scrollW']}x{sel['scrollH']}", flush=True)
    print(f"[main] cardLines={sorted(set(sel['cardLines']))} overlap={sel['cardOverlap']} outside={sel['cardOutside']}", flush=True)
    cards = await page.evaluate("() => ({cards: document.querySelectorAll('.tcard').length, teams: Object.keys(window.__G.teams).length, playEnabled: !document.getElementById('btnPlay').disabled})")

    # ── 2. 경기 시작
    await page.click("#btnPlay")
    await page.wait_for_timeout(800)
    await page.evaluate("() => __G.pause(true)")
    started = await page.evaluate("() => ({my:__G.state.my, home:__G.state.home, away:__G.state.away, started:__G.state.started})")

    # ── 3. 불펜 모달 → 실제 교체
    await page.evaluate("() => { for(let i=0;i<600 && __G.phase!=='idle';i++) __G.sim(.2); }")
    await page.click("#mPitch")
    await page.wait_for_timeout(300)
    bull_open = await page.evaluate("() => document.getElementById('modal').classList.contains('show') ? document.getElementById('mTitle').textContent : ''")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_bullpen.png"))
    arm_before = await page.evaluate("() => __G.state.pit[__G.state.my].p.name")
    await page.evaluate("() => __G.pickArm(0)")
    arm_after = await page.evaluate("() => __G.state.pit[__G.state.my].p.name")
    print(f"[main] bullpen open='{bull_open}' change {arm_before} -> {arm_after}", flush=True)

    # ── 4. 대타 모달 → 실제 교체
    await page.evaluate("""() => {
      __G.pause(false);
      for (let i=0;i<40;i++){ const s=__G.state; if (s.half === 'bottom' || s.over) break; __G.sim(20); }
      for (let i=0;i<600 && __G.phase!=='idle';i++) __G.sim(.2);
      __G.pause(true);
    }""")
    await page.click("#mHit")
    await page.wait_for_timeout(300)
    bench_open = await page.evaluate("() => document.getElementById('modal').classList.contains('show') ? document.getElementById('mTitle').textContent : ''")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_bench.png"))
    bat_before = await page.evaluate("() => { const s=__G.state,r=s.roster[s.my]; return r.lineup[s.batIdx[s.my]%9].name; }")
    await page.evaluate("() => __G.pickBat(0)")
    bat_after = await page.evaluate("() => { const s=__G.state,r=s.roster[s.my]; return r.lineup[s.batIdx[s.my]%9].name; }")
    print(f"[main] bench open='{bench_open}' change {bat_before} -> {bat_after}", flush=True)

    # ── 5. 리그 순위표
    await page.click("#btnStandings")
    await page.wait_for_timeout(400)
    stand = await page.evaluate("""() => ({
      rows: document.querySelectorAll('#mBody .stand tbody tr').length,
      header: document.getElementById('mTitle').textContent,
      first: (document.querySelector('#mBody .stand tbody tr') || {}).innerText || ''
    })""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_standings.png"))
    await page.evaluate("() => __G.closeModal()")
    print(f"[main] standings {json.dumps(stand, ensure_ascii=False)}", flush=True)

    # ── 6. 진행 장면
    await page.wait_for_timeout(1300)
    await page.evaluate("() => { __G.pause(false); __G.sim(38); for(let i=0;i<300 && __G.phase!=='idle';i++) __G.sim(.1); __G.pause(true); }")
    await page.wait_for_timeout(250)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_live.png"))
    live = await page.evaluate(GAME_PROBE)
    print(f"[main] live overflow={live['overflow']} actionsInView={live['actionsInView']} scale={live['scale']}", flush=True)

    # ── 7. 9이닝 끝까지
    fin = await page.evaluate("""() => {
      __G.pause(false); __G.auto(true);
      let out = null;
      for (let i=0;i<16 && !__G.state.over;i++) out = __G.sim(400);
      return out;
    }""")
    await page.wait_for_timeout(500)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_end.png"))
    end = await page.evaluate(GAME_PROBE)
    print(f"[main] game {json.dumps(end['game'], ensure_ascii=False)}", flush=True)
    print(f"[main] overlay {end['ovTitle']} / {end['ovScore']} / {end['ovText']}", flush=True)
    print(f"[main] page {json.dumps({k: end[k] for k in ('title','scrollW','scrollH','innerW','innerH','overflow','imgs','broken','spriteBroken','sprites')}, ensure_ascii=False)}", flush=True)

    g = end["game"]
    ok = (not end["overflow"] and not end["broken"] and not end["spriteBroken"]
          and end["scrollW"] <= VW and end["scrollH"] <= VH
          and sel["appInside"] and sel["play"]["inView"]
          and set(sel["cardLines"]) == {1} and not sel["cardOverlap"]
          and cards["cards"] == 10 and cards["playEnabled"]
          and started["started"] and live["actionsInView"]
          and arm_before != arm_after and bat_before != bat_after
          and stand["rows"] == 10
          and g["over"] and g["inning"] >= 9 and end["ovInside"]
          and TAG in end["title"])
    await ctx.close()
    return ok


async def main():
    os.makedirs(OUT, exist_ok=True)
    target = sys.argv[1] if len(sys.argv) > 1 else None
    srv = None
    if not target:
        srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                               cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
        target = f"http://127.0.0.1:{PORT}/index.html?v=3"
    try:
        errs, failed, bad_resp = [], [], []
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ok_phone = await phone_pass(b, target, errs, failed, bad_resp)
            ok_main = await main_pass(b, target, errs, failed, bad_resp)
            await b.close()
        print(f"[all] consoleErrors={len(errs)} {json.dumps(errs[:8], ensure_ascii=False)}", flush=True)
        print(f"[all] requestFailed={len(failed)} {json.dumps(failed[:8], ensure_ascii=False)}", flush=True)
        print(f"[all] http>=400={len(bad_resp)} {json.dumps(bad_resp[:8], ensure_ascii=False)}", flush=True)
        ok = ok_phone and ok_main and not errs and not failed and not bad_resp
        print(f"RESULT", "PASS" if ok else "FAIL", target, f"phone={ok_phone} main={ok_main}", flush=True)
        return 0 if ok else 1
    finally:
        if srv:
            srv.terminate()


sys.exit(asyncio.run(main()))
