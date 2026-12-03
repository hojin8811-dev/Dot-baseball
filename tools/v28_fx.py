"""v28 연출 프레임 — 타격·타구 비행·포구·송구·주루·배너."""
import asyncio, os, subprocess, sys
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8833
URL = f"http://127.0.0.1:{PORT}/index.html?fx=v28"

async def shoot(page, name):
    await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, f"v28_fx_{name}.png"))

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
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            await page.goto(URL, wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
            await page.wait_for_timeout(500)
            try:
                if await page.locator("#intro").is_visible():
                    await page.click("#introSkip"); await page.wait_for_timeout(200)
            except Exception:
                pass
            await page.click('[data-school="4"]'); await page.wait_for_timeout(120)
            await page.click('[data-act="next"]'); await page.wait_for_timeout(180)
            await page.click('[data-act="d16"]'); await page.wait_for_timeout(100)
            await page.click('[data-act="dp"]'); await page.wait_for_timeout(100)
            await page.click('[data-act="make"]'); await page.wait_for_timeout(900)
            await page.evaluate("() => __G.v28.startVenue('stadium')")
            await page.wait_for_timeout(1600)
            shot = {}
            # 1회 초 이닝 배너
            await page.wait_for_timeout(120)
            await shoot(page, "inning")
            await page.evaluate("() => __G.auto(true)")
            got = set()
            for i in range(260):
                await page.wait_for_timeout(120)
                stt = await page.evaluate("""() => ({stage: __G.state.stage, call: __G.v28.callBanner,
                  inn: __G.v28.inningBanner, base: __G.state.bases.map(b => b ? b.name : 0),
                  ball: __G.anim && __G.anim.ball ? 1 : 0})""")
                c, n = stt["call"], stt["inn"]
                if n["on"] and 0.32 < n["t"] < 0.6 and "inn2" not in got:
                    got.add("inn2"); await shoot(page, "inning2")
                if c["on"] and 0.22 < c["t"] < 0.7:
                    key = "call_" + c["text"].replace(" ", "_").replace("!", "")
                    if key not in got and len([g for g in got if g.startswith("call_")]) < 5:
                        got.add(key); await shoot(page, key)
                if stt["stage"] == "flight" and "flight" not in got:
                    got.add("flight"); await shoot(page, "flight")
                if stt["stage"] == "run" and "run" not in got:
                    got.add("run"); await shoot(page, "run")
                if stt["stage"] == "throw" and "throw" not in got:
                    got.add("throw"); await shoot(page, "throw")
                if any(stt["base"]) and "base" not in got:
                    got.add("base"); await shoot(page, "base")
                if len(got) >= 9:
                    break
            print("shots:", sorted(got))
            print("ERRS", len(errs), errs[:3])
            await browser.close()
    finally:
        srv.terminate()

asyncio.run(main())
