"""v28 빠른 화면 점검 — 구장 4종 · 콜 배너 · 이닝 배너 · 주자 태그 스크린샷."""
import asyncio, os, subprocess, sys
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8831
URL = f"http://127.0.0.1:{PORT}/index.html?shot=v28"

async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    import time; time.sleep(1.0)
    errs = []
    try:
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            ctx = await browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
            page = await ctx.new_page()
            page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
            page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            await page.goto(URL, wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
            await page.wait_for_timeout(600)
            try:
                if await page.locator("#intro").is_visible():
                    await page.click("#introSkip"); await page.wait_for_timeout(200)
            except Exception:
                pass
            # 창단
            await page.click('[data-school="4"]'); await page.wait_for_timeout(150)
            await page.click('[data-act="next"]'); await page.wait_for_timeout(200)
            await page.click('[data-act="d16"]'); await page.wait_for_timeout(120)
            await page.click('[data-act="dp"]'); await page.wait_for_timeout(120)
            await page.click('[data-act="make"]'); await page.wait_for_timeout(900)
            print("club:", await page.evaluate("() => ({n: __G.clubLevel('all').length, hub: __G.screen})"))
            for mode in ["school", "local", "sunset", "stadium"]:
                info = await page.evaluate("m => { const r = __G.v24.startVenue(m); return r; }", mode)
                await page.wait_for_timeout(900)
                geo = await page.evaluate("() => ({mode: __G.v28.venue.mode, geo: __G.v28.geom, cw: __G.v28.geom.canvas})")
                print(mode, info, geo)
                await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, f"v28_shot_{mode}.png"))
            # 자동 중계 몇 초
            await page.evaluate("() => { __G.v28.setVenue('stadium'); }")
            await page.evaluate("() => __G.auto(true)")
            for i in range(14):
                await page.wait_for_timeout(900)
                st = await page.evaluate("() => ({stage: __G.state.stage, inn: __G.state.inning, half: __G.state.half, call: __G.v28.callBanner, inn2: __G.v28.inningBanner, bases: __G.state.bases.map(b=>!!b)})")
                print(i, st)
                if st.get("call") or st.get("inn2"):
                    await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, f"v28_shot_live_{i}.png"))
            await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, "v28_shot_live.png"))
            print("ERRS", len(errs))
            for e in errs[:10]: print(" ", e)
            await browser.close()
    finally:
        srv.terminate()

asyncio.run(main())
