"""v33 화면 검수용 스크린샷 — 홈 · 라커룸(다이아몬드) · 운영실 · 훈련 결과 패널.

사용법:
  PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright \
  LD_LIBRARY_PATH=/workspace/.libs:/workspace/tmp/libs/usr/lib/x86_64-linux-gnu \
  python3 tools/v33_shots.py
"""
import asyncio, functools, http.server, json, os, socket, threading
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")


def serve():
    with socket.socket() as sk:
        sk.bind(("127.0.0.1", 0))
        port = sk.getsockname()[1]
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{port}/index.html"


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        ctx = await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2.625)
        page = await ctx.new_page()
        errs = []
        page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
        await page.goto(serve(), wait_until="networkidle")
        await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
        await page.wait_for_timeout(600)
        try:
            if await page.locator("#intro").is_visible():
                await page.click("#introSkip")
                await page.wait_for_timeout(200)
        except Exception:
            pass
        await page.click('[data-school="4"]')
        await page.wait_for_timeout(150)
        await page.click('[data-act="next"]')
        await page.wait_for_timeout(200)
        await page.click('[data-act="d16"]')
        await page.wait_for_timeout(150)
        await page.click('[data-act="dp"]')
        await page.wait_for_timeout(150)
        await page.click('[data-act="make"]')
        await page.wait_for_timeout(1000)

        # 홈
        await page.evaluate("() => __G.showHub('dash')")
        await page.wait_for_timeout(700)
        await page.screenshot(path=os.path.join(OUT, "v33_home.png"))
        home = await page.evaluate("""() => {
          const g = document.querySelector('.vhStats');
          if (!g) return null;
          const r = g.getBoundingClientRect();
          const cols = getComputedStyle(g).gridTemplateColumns.split(' ').length;
          const tiles = [...g.children].map(c => { const b = c.getBoundingClientRect(); return { w: Math.round(b.w || b.width), h: Math.round(b.height) }; });
          return { rows: getComputedStyle(g).gridTemplateRows, cols, gap: getComputedStyle(g).gap,
            box: { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height) }, tiles };
        }""")
        print("HOME", json.dumps(home, ensure_ascii=False))

        # 라커룸 — 다이아몬드
        await page.evaluate("() => __G.showHub('locker')")
        await page.wait_for_timeout(500)
        await page.screenshot(path=os.path.join(OUT, "v33_locker.png"))
        dia = await page.evaluate("""() => {
          const cards = [...document.querySelectorAll('.diaCard')].map(c => ({
            pos: c.querySelector('.diaPos') ? c.querySelector('.diaPos').textContent : '',
            name: c.querySelector('.diaNm') ? c.querySelector('.diaNm').textContent : '',
            ov: c.querySelector('.diaOv') ? c.querySelector('.diaOv').textContent : '',
            h: Math.round(c.getBoundingClientRect().height) }));
          const bn = [...document.querySelectorAll('.diaBn')].map(c => ({
            nm: c.querySelector('b') ? c.querySelector('b').textContent : '',
            i: c.querySelector('i') ? c.querySelector('i').textContent : '',
            h: Math.round(c.getBoundingClientRect().height), w: Math.round(c.getBoundingClientRect().width),
            over: c.scrollWidth > c.clientWidth + 1 }));
          return { cards, bench: bn };
        }""")
        print("Locker", json.dumps(dia, ensure_ascii=False)[:1200])

        # 운영실
        await page.evaluate("() => __G.showHub('ops')")
        await page.wait_for_timeout(600)
        await page.screenshot(path=os.path.join(OUT, "v33_ops.png"))
        fac = await page.evaluate("""() => [...document.querySelectorAll('.fac')].map(f => ({
          ic: f.querySelector('.fic') ? f.querySelector('.fic').textContent : '',
          name: f.querySelector('.fmb b') ? f.querySelector('.fmb b').textContent : '',
          eff: f.querySelector('.eff') ? f.querySelector('.eff').textContent : '',
          now: f.querySelector('.now') ? f.querySelector('.now').textContent : '',
          up: f.querySelector('.up') ? f.querySelector('.up').textContent : '',
          h: Math.round(f.getBoundingClientRect().height) }))""")
        print("FAC", json.dumps(fac, ensure_ascii=False, indent=1))

        # 훈련 — 코치 등급별 가중치 시뮬 + 실제 훈련 결과 패널
        print("W-DEFAULT", json.dumps(await page.evaluate("() => __G.v33.trainWeights"), ensure_ascii=False))
        print("SIM-DEFAULT", json.dumps(await page.evaluate("() => __G.v33.trainSim(4000)"), ensure_ascii=False))
        await page.evaluate("() => __G.v33.setCoach('pit', 'S')")
        await page.evaluate("() => __G.v33.setCoach('bat', 'A')")
        print("W-S", json.dumps(await page.evaluate("() => __G.v33.trainWeights"), ensure_ascii=False))
        print("SIM-S", json.dumps(await page.evaluate("() => __G.v33.trainSim(4000)"), ensure_ascii=False))
        await page.evaluate("() => __G.openTrain()")
        await page.wait_for_timeout(900)
        await page.evaluate("() => __G.v18.runTraining()")
        await page.wait_for_timeout(1400)
        await page.screenshot(path=os.path.join(OUT, "v33_train.png"))
        _t = await page.evaluate("() => __G.v29.train")
        print("CHIPS", json.dumps(_t.get("chipTxt"), ensure_ascii=False))
        print("TRAINMAX", _t.get("gainMax"), json.dumps(_t.get("caps"), ensure_ascii=False))
        print("TRAIN", json.dumps(_t, ensure_ascii=False)[:400])
        print("ERRORS", errs[:6])
        await b.close()

asyncio.run(main())
