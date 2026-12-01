"""v2 라이브/로컬 검수 — 844×390 가로, 콘솔 오류 0 · 가로/세로 넘침 0 · 이미지 404 0 확인 후 스크린샷.

확인 항목
  · 구단 선택 화면(10구단) → 플레이 볼 → 9이닝 자동 중계
  · 투수 교체 모달(불펜) 실제 교체 · 대타 모달(벤치) 실제 교체
  · 리그 순위표 10팀 · 경기 종료 오버레이 · 이닝 스코어(R/H/E)
  · 콘솔 오류 0 · requestfailed 0 · HTTP 4xx/5xx 0 · 가로/세로 넘침 0 · 깨진 이미지 0

사용법:
  LD_LIBRARY_PATH=/workspace/.libs python3 tools/live_check.py                     # 로컬 http 서버
  LD_LIBRARY_PATH=/workspace/.libs python3 tools/live_check.py https://.../?v=2
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8821
TAG = "v2"
VW, VH = 844, 390


async def check(target, label):
    errs, failed, bad_resp = [], [], []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        page = await b.new_page(viewport={"width": VW, "height": VH}, device_scale_factor=2)
        page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.on("response", lambda r: bad_resp.append(f"{r.status} {r.url}") if r.status >= 400 else None)

        await page.goto(target, wait_until="networkidle")
        await page.wait_for_function(
            "window.__G && document.querySelector('#bPort') && document.querySelector('#bPort').naturalWidth > 0",
            timeout=25000)
        await page.wait_for_timeout(900)

        # ── 1. 구단 선택 화면
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_select.png"))
        sel = await page.evaluate("""() => ({
          title: document.title,
          cards: document.querySelectorAll('.tcard').length,
          teams: Object.keys(window.__G.teams).length,
          playEnabled: !document.getElementById('btnPlay').disabled,
          scrollW: document.documentElement.scrollWidth, scrollH: document.documentElement.scrollHeight
        })""")
        print(f"[{label}] select {json.dumps(sel, ensure_ascii=False)}", flush=True)

        # ── 2. 경기 시작 (내 팀 서울 · 상대 부산)
        await page.click("#btnPlay")
        await page.wait_for_timeout(800)
        await page.evaluate("() => __G.pause(true)")
        started = await page.evaluate("() => ({my:__G.state.my, home:__G.state.home, away:__G.state.away, started:__G.state.started})")
        print(f"[{label}] start {json.dumps(started, ensure_ascii=False)}", flush=True)

        # ── 3. 불펜 모달 → 실제 교체
        await page.evaluate("() => { for(let i=0;i<600 && __G.phase!=='idle';i++) __G.sim(.2); }")
        await page.click("#mPitch")
        await page.wait_for_timeout(300)
        bull_open = await page.evaluate("() => document.getElementById('modal').classList.contains('show') ? document.getElementById('mTitle').textContent : ''")
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_bullpen.png"))
        arm_before = await page.evaluate("() => __G.state.pit[__G.state.my].p.name")
        await page.evaluate("() => __G.pickArm(0)")
        arm_after = await page.evaluate("() => __G.state.pit[__G.state.my].p.name")
        print(f"[{label}] bullpen open='{bull_open}' change {arm_before} -> {arm_after}", flush=True)

        # ── 4. 대타 모달 → 실제 교체 (내 팀 공격 half까지)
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
        print(f"[{label}] bench open='{bench_open}' change {bat_before} -> {bat_after}", flush=True)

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
        print(f"[{label}] standings {json.dumps(stand, ensure_ascii=False)}", flush=True)

        # ── 6. 진행 장면 (다음 투구 전, 토큰 9명이 모두 보이는 순간)
        await page.wait_for_timeout(1300)
        await page.evaluate("() => { __G.pause(false); __G.sim(38); for(let i=0;i<300 && __G.phase!=='idle';i++) __G.sim(.1); __G.pause(true); }")
        await page.wait_for_timeout(250)
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_live.png"))

        # ── 7. 9이닝 끝까지
        fin = await page.evaluate("""() => {
          __G.pause(false); __G.auto(true);
          let out = null;
          for (let i=0;i<16 && !__G.state.over;i++) out = __G.sim(400);
          return out;
        }""")
        await page.wait_for_timeout(500)
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_end.png"))

        info = await page.evaluate("""() => {
          const d = document.documentElement, s = window.__G.state;
          const over = [...document.querySelectorAll('#app *')].filter(el => {
            const r = el.getBoundingClientRect();
            return r.width > 0 && (r.right > 844.6 || r.left < -0.6 || r.bottom > 390.6 || r.top < -0.6);
          }).map(el => el.id || (el.className && el.className.baseVal === undefined ? el.className : el.tagName)).slice(0, 8);
          const imgs = [...document.images];
          return {
            title: document.title,
            scrollW: d.scrollWidth, scrollH: d.scrollHeight, innerW: innerWidth, innerH: innerHeight,
            overflow: over,
            imgs: imgs.length, broken: imgs.filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src')),
            sprites: Object.keys(SPRITES || {}).map(k => [k, SPRITES[k].naturalWidth]),
            spriteBroken: Object.keys(SPRITES || {}).filter(k => !SPRITES[k].naturalWidth),
            game: { over: s.over, inning: s.inning, half: s.half, score: s.score, hits: s.hits, errors: s.errors,
                    line: s.line, pitches: s.delivered },
            ovTitle: document.getElementById('ovTitle').textContent,
            ovScore: document.getElementById('ovScore').textContent,
            ovText: document.getElementById('ovText').textContent,
            lineText: document.getElementById('line').innerText.replace(/\\n/g, ' ')
          };
        }""")
        info["sim"] = fin
        print(f"[{label}] game {json.dumps(info['game'], ensure_ascii=False)}", flush=True)
        print(f"[{label}] overlay {info['ovTitle']} / {info['ovScore']} / {info['ovText']}", flush=True)
        print(f"[{label}] line '{info['lineText']}'", flush=True)
        print(f"[{label}] page {json.dumps({k: info[k] for k in ('title','scrollW','scrollH','innerW','innerH','overflow','imgs','broken','spriteBroken')}, ensure_ascii=False)}", flush=True)
        print(f"[{label}] sprites {len(info['sprites'])} {json.dumps(info['sprites'][:4], ensure_ascii=False)}", flush=True)
        await b.close()

    print(f"[{label}] consoleErrors={len(errs)} {json.dumps(errs[:8], ensure_ascii=False)}", flush=True)
    print(f"[{label}] requestFailed={len(failed)} {json.dumps(failed[:8], ensure_ascii=False)}", flush=True)
    print(f"[{label}] http>=400={len(bad_resp)} {json.dumps(bad_resp[:8], ensure_ascii=False)}", flush=True)
    return info, errs, failed, bad_resp


async def main():
    os.makedirs(OUT, exist_ok=True)
    target = sys.argv[1] if len(sys.argv) > 1 else None
    srv = None
    if not target:
        srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                               cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
        target = f"http://127.0.0.1:{PORT}/index.html?v=2"
    try:
        info, errs, failed, bad = await check(target, "local" if srv else "live")
        g = info["game"]
        ok = (not errs and not failed and not bad and not info["overflow"] and not info["broken"] and not info["spriteBroken"]
              and info["scrollW"] <= VW and info["scrollH"] <= VH
              and g["over"] and g["inning"] >= 9
              and "v2" in info["title"])
        print("RESULT", "PASS" if ok else "FAIL", target, flush=True)
        return 0 if ok else 1
    finally:
        if srv:
            srv.terminate()


sys.exit(asyncio.run(main()))
