"""v4 라이브/로컬 검수 — 390×844 세로 기본 + 실제 폰 세로 가용 뷰포트 390×680(주소창·내비바 제외).

확인 항목
  · 390×844(기준) / 390×680(폰 세로): 구단 선택 10장(2열 5행) → `플레이 볼`이 뷰포트 안에 완전히 보이고 클릭 → 경기 시작
  · 세로 배치: 헤더(순위·구단·🔊·배속·일시정지) · 스코어보드 · 이닝 스코어 · 야구장 · 2열 선수카드 · 캐스터/해설 2인 · 감독 4버튼이 잘림 0
  · 중계 연출: 동적 카메라 줌 · 리플레이(REPLAY 배지+0.5×+건너뛰기) · Web Audio unlock/음소거 토글 · 관중석 연출
  · 불펜/대타 실제 교체 · 순위표 10팀 · 9이닝 완주(연장 포함) · 종료 오버레이 화면 안
  · 콘솔 오류 0 · requestfailed 0 · HTTP 4xx/5xx 0 · 깨진 이미지 0

사용법:
  LD_LIBRARY_PATH=/workspace/.libs python3 tools/live_check.py                     # 로컬 http 서버
  LD_LIBRARY_PATH=/workspace/.libs python3 tools/live_check.py https://hojin8811-dev.github.io/Dot-baseball/?v=4
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8822
TAG = "v4"
VW, VH = 390, 844            # 기준 무대(스테이지) 크기 — 세로
PHONE_W, PHONE_H = 390, 680  # 실제 폰 세로 브라우저의 가용 뷰포트(상단 주소창 + 하단 내비바 제외)

PROBE = """() => {
  const app = document.getElementById('app');
  const ar = app.getBoundingClientRect();
  const d = document.documentElement;
  const out = (el) => { const r = el.getBoundingClientRect();
    return r.width > 0 && (r.right > innerWidth + 0.6 || r.left < -0.6 || r.bottom > innerHeight + 0.6 || r.top < -0.6); };
  const over = [...document.querySelectorAll('#app *')].filter(out)
    .map(el => el.id || el.tagName + '.' + (el.className && el.className.baseVal === undefined ? el.className : '')).slice(0, 8);
  const play = document.getElementById('btnPlay');
  const pr = play.getBoundingClientRect();
  const cards = [...document.querySelectorAll('.tcard')];
  const tops = [...new Set(cards.map(c => Math.round(c.getBoundingClientRect().top)))];
  const grid = document.getElementById('teamGrid').getBoundingClientRect();
  const cv = document.getElementById('field');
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
    cards: cards.length, cardRows: tops.length,
    cardCols: cards.filter(c => Math.abs(c.getBoundingClientRect().top - tops[0]) < 2).length,
    gridW: Math.round(grid.width),
    canvas: [cv.width, cv.height],
    rec: cards.map(c => c.querySelector('.rec').textContent),
    cardLines: cards.map(c => c.querySelector('.rec').getClientRects().length)
  };
}"""

LIVE_PROBE = """() => {
  const d = document.documentElement;
  const out = (el) => { const r = el.getBoundingClientRect();
    return r.width > 0 && (r.right > innerWidth + 0.6 || r.left < -0.6 || r.bottom > innerHeight + 0.6 || r.top < -0.6); };
  const over = [...document.querySelectorAll('#app *')].filter(out)
    .map(el => el.id || el.tagName + '.' + (el.className && el.className.baseVal === undefined ? el.className : '')).slice(0, 8);
  const box = id => { const r = document.getElementById(id).getBoundingClientRect();
    return { top: Math.round(r.top), bottom: Math.round(r.bottom), h: Math.round(r.height),
             inside: r.top >= -0.6 && r.bottom <= innerHeight + 0.6 && r.left >= -0.6 && r.right <= innerWidth + 0.6 }; };
  const imgs = [...document.images];
  const s = window.__G.state;
  const cv = document.getElementById('field');
  return {
    title: document.title, scrollW: d.scrollWidth, scrollH: d.scrollHeight,
    innerW: innerWidth, innerH: innerHeight,
    scale: parseFloat(document.getElementById('app').getAttribute('data-scale')) || 1,
    overflow: over,
    field: box('fieldWrap'), cards: box('cards'), booth: box('booth'), actions: box('actions'), line: box('line'),
    canvas: [cv.width, cv.height],
    capC: document.getElementById('capC').textContent,
    capA: document.getElementById('capA').textContent,
    imgs: imgs.length, broken: imgs.filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src')),
    sprites: Object.keys(SPRITES || {}).length,
    spriteBroken: Object.keys(SPRITES || {}).filter(k => !SPRITES[k].naturalWidth),
    cam: window.__G.camGoal(), audio: window.__G.audio,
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
    """390×680 — 실제 폰 세로(주소창·내비바 제외). 선택 화면 → 경기 → 9이닝까지 잘림 0."""
    ctx, page = await new_page(browser, target, PHONE_W, PHONE_H, errs, failed, bad_resp)
    sel = await page.evaluate(PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_select.png"))
    print(f"[phone {PHONE_W}x{PHONE_H}] scale={sel['scale']} app={sel['appRect']} inside={sel['appInside']} "
          f"play={sel['play']['box']} inView={sel['play']['inView']} scroll={sel['scrollW']}x{sel['scrollH']}", flush=True)
    print(f"[phone] cards={sel['cards']} rows={sel['cardRows']} cols={sel['cardCols']} lines={sorted(set(sel['cardLines']))}", flush=True)

    await page.click("#btnPlay")
    await page.wait_for_timeout(800)
    started = await page.evaluate("() => ({my:__G.state.my, home:__G.state.home, away:__G.state.away, started:__G.state.started})")
    await page.evaluate("() => { __G.pause(false); __G.sim(26); for(let i=0;i<400 && __G.phase!=='idle';i++) __G.sim(.1); __G.pause(true); }")
    await page.wait_for_timeout(300)
    live = await page.evaluate(LIVE_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_live.png"))
    print(f"[phone] start={json.dumps(started, ensure_ascii=False)}", flush=True)
    print(f"[phone] live scale={live['scale']} overflow={live['overflow']} field={live['field']} cards={live['cards']} "
          f"booth={live['booth']} actions={live['actions']} canvas={live['canvas']}", flush=True)

    await page.evaluate("""() => { __G.pause(false); __G.auto(true);
        for (let i=0;i<16 && !__G.state.over;i++) __G.sim(400); }""")
    await page.wait_for_timeout(400)
    end = await page.evaluate(LIVE_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_end.png"))
    print(f"[phone] game {json.dumps(end['game'], ensure_ascii=False)}", flush=True)
    print(f"[phone] overlay {end['ovTitle']} / {end['ovScore']} / {end['ovText']} inside={end['ovInside']}", flush=True)
    print(f"[phone] page {json.dumps({k: end[k] for k in ('title','scrollW','scrollH','innerW','innerH','overflow','imgs','broken','spriteBroken','sprites','audio')}, ensure_ascii=False)}", flush=True)

    ok = (sel["appInside"] and sel["play"]["inView"] and started["started"]
          and sel["cards"] == 10 and sel["cardRows"] == 5 and sel["cardCols"] == 2
          and set(sel["cardLines"]) == {1}
          and not sel["overflow"] and not live["overflow"]
          and live["field"]["inside"] and live["cards"]["inside"] and live["booth"]["inside"] and live["actions"]["inside"]
          and live["field"]["h"] > 380
          and sel["scrollW"] <= PHONE_W and sel["scrollH"] <= PHONE_H
          and end["game"]["over"] and end["game"]["inning"] >= 9 and end["ovInside"]
          and end["audio"]["ok"] and not end["broken"] and not end["spriteBroken"])
    await ctx.close()
    return ok


async def main_pass(browser, target, errs, failed, bad_resp):
    """390×844 — 기준 무대. 선택 → 경기 → 불펜/대타/순위/음소거/리플레이 → 9이닝 완주."""
    ctx, page = await new_page(browser, target, VW, VH, errs, failed, bad_resp)

    # ── 1. 구단 선택 화면
    sel = await page.evaluate(PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_select.png"))
    print(f"[main] select scale={sel['scale']} app={sel['appRect']} inside={sel['appInside']} "
          f"play inView={sel['play']['inView']} scroll={sel['scrollW']}x{sel['scrollH']}", flush=True)
    print(f"[main] cards={sel['cards']} rows={sel['cardRows']} cols={sel['cardCols']} lines={sorted(set(sel['cardLines']))}", flush=True)
    cards = await page.evaluate("() => ({cards: document.querySelectorAll('.tcard').length, teams: Object.keys(window.__G.teams).length, playEnabled: !document.getElementById('btnPlay').disabled})")

    # ── 2. 경기 시작
    await page.click("#btnPlay")
    await page.wait_for_timeout(800)
    await page.evaluate("() => __G.pause(true)")
    started = await page.evaluate("() => ({my:__G.state.my, home:__G.state.home, away:__G.state.away, started:__G.state.started})")
    print(f"[main] started {json.dumps(started, ensure_ascii=False)}", flush=True)

    # ── 3. 동적 카메라 (투구 줌)
    cam_pitch = await page.evaluate("""() => {
      __G.pause(false);
      for (let i = 0; i < 400 && __G.phase !== 'idle'; i++) __G.sim(.05);
      __G.pitch('fast');
      let best = __G.camGoal();
      for (let i = 0; i < 20; i++) { __G.sim(.05); const c = __G.camGoal(); if (c.z > best.z) best = c; }
      __G.pause(true);
      return best;
    }""")
    print(f"[main] camera during pitch {json.dumps(cam_pitch)}", flush=True)
    await page.wait_for_timeout(250)
    await page.wait_for_timeout(200)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_live.png"))

    # ── 4. 불펜 모달 → 실제 교체
    await page.evaluate("() => { __G.pause(false); for(let i=0;i<600 && __G.phase!=='idle';i++) __G.sim(.2); __G.pause(true); }")
    await page.click("#mPitch")
    await page.wait_for_timeout(300)
    bull_open = await page.evaluate("() => document.getElementById('modal').classList.contains('show') ? document.getElementById('mTitle').textContent : ''")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_bullpen.png"))
    arm_before = await page.evaluate("() => __G.state.pit[__G.state.my].p.name")
    await page.evaluate("() => __G.pickArm(0)")
    arm_after = await page.evaluate("() => __G.state.pit[__G.state.my].p.name")
    print(f"[main] bullpen open='{bull_open}' change {arm_before} -> {arm_after}", flush=True)

    # ── 5. 대타 모달 → 실제 교체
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

    # ── 6. 리그 순위표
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

    # ── 7. 리플레이 UI (REPLAY 배지 · 0.5× · 건너뛰기)
    await page.evaluate("() => { __G.pause(false); __G.sim(3); __G.pause(true); }")
    await page.wait_for_function("() => !document.getElementById('toast').classList.contains('show')", timeout=5000)
    await page.evaluate("() => __G.forceReplay('test', '주요 장면')")
    await page.wait_for_timeout(900)
    rp = await page.evaluate("""() => ({
      on: __G.replay.on, n: __G.replay.n, t: __G.replay.t,
      visible: getComputedStyle(document.getElementById('replay')).display,
      badge: document.querySelector('.rpBadge').textContent.trim(),
      speed: document.querySelector('.rpSpeed').textContent.trim(),
      kind: document.getElementById('rpKind').textContent,
      bar: document.getElementById('rpBar').style.width,
      skip: document.getElementById('rpSkip').textContent,
      cam: __G.camGoal()
    })""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_replay.png"))
    await page.click("#rpSkip")
    await page.wait_for_timeout(200)
    rp_after = await page.evaluate("() => ({on: __G.replay.on, visible: getComputedStyle(document.getElementById('replay')).display})")
    print(f"[main] replay {json.dumps(rp, ensure_ascii=False)} skip -> {json.dumps(rp_after, ensure_ascii=False)}", flush=True)

    # ── 8. 음소거 토글
    a0 = await page.evaluate("() => __G.audio")
    await page.click("#btnMute")
    await page.wait_for_timeout(150)
    a1 = await page.evaluate("() => ({m: __G.audio, txt: document.getElementById('btnMute').textContent})")
    await page.click("#btnMute")
    await page.wait_for_timeout(150)
    a2 = await page.evaluate("() => ({m: __G.audio, txt: document.getElementById('btnMute').textContent})")
    print(f"[main] audio unlock={a0['ok']}/{a0['state']} mute={a1['m']['muted']}({a1['txt']}) unmute={a2['m']['muted']}({a2['txt']})", flush=True)

    # ── 9. 관중석 연출 에너지 (플레이 중 최대치)
    crowd = await page.evaluate("""() => { __G.pause(false); __G.auto(true);
        let mx = 0;
        for (let i = 0; i < 900; i++) { __G.sim(.06); mx = Math.max(mx, __G.crowd.energy); }
        return Math.round(mx * 100) / 100; }""")
    print(f"[main] crowd energy peak={crowd}", flush=True)

    # ── 10. 9이닝 끝까지
    runlog = await page.evaluate("""() => {
      __G.pause(false); __G.auto(true);
      let replays = 0, sims = 0;
      for (let i=0;i<16 && !__G.state.over;i++) { const r = __G.sim(400); replays += r.replays; sims++; }
      return { replays, sims };
    }""")
    print(f"[main] 자연 리플레이 {runlog['replays']}회 / sim {runlog['sims']}", flush=True)
    await page.wait_for_timeout(500)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_end.png"))
    end = await page.evaluate(LIVE_PROBE)
    print(f"[main] game {json.dumps(end['game'], ensure_ascii=False)}", flush=True)
    print(f"[main] overlay {end['ovTitle']} / {end['ovScore']} / {end['ovText']}", flush=True)
    print(f"[main] page {json.dumps({k: end[k] for k in ('title','scrollW','scrollH','innerW','innerH','overflow','imgs','broken','spriteBroken','sprites','cam','capC','capA')}, ensure_ascii=False)}", flush=True)

    g = end["game"]
    ok = (not end["overflow"] and not end["broken"] and not end["spriteBroken"]
          and end["scrollW"] <= VW and end["scrollH"] <= VH
          and sel["appInside"] and sel["play"]["inView"]
          and sel["cards"] == 10 and sel["cardRows"] == 5 and sel["cardCols"] == 2
          and set(sel["cardLines"]) == {1}
          and cards["cards"] == 10 and cards["playEnabled"]
          and started["started"]
          and live_all_in(end)
          and cam_pitch["z"] > 1.02
          and arm_before != arm_after and bat_before != bat_after
          and stand["rows"] == 10
          and a0["ok"] and a1["m"]["muted"] is True and a2["m"]["muted"] is False
          and rp["on"] and rp["visible"] != "none" and "REPLAY" in rp["badge"] and "0.5" in rp["speed"]
          and rp_after["on"] is False
          and crowd > 0 and runlog["replays"] >= 3
          and g["over"] and g["inning"] >= 9 and end["ovInside"]
          and TAG in end["title"])
    await ctx.close()
    return ok


def live_all_in(p):
    return all(p[k]["inside"] for k in ("field", "cards", "booth", "actions", "line"))


async def main():
    os.makedirs(OUT, exist_ok=True)
    target = sys.argv[1] if len(sys.argv) > 1 else None
    srv = None
    if not target:
        srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                               cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
        target = f"http://127.0.0.1:{PORT}/index.html?v=4"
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
