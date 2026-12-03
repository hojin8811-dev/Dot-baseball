"""v28 보고용 스크린샷 — 구장 4종 · 다이아몬드 · 코치 · 배너 (390×844 / 390×680)."""
import asyncio, os, subprocess, sys
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8834
URL = f"http://127.0.0.1:{PORT}/index.html?pv=v28"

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

            # 허브 — 다이아몬드 / 코치
            await page.screenshot(path=os.path.join(OUT, "v28_diamond.png"))
            await page.click('[data-tab="ops"]'); await page.wait_for_timeout(350)
            await page.screenshot(path=os.path.join(OUT, "v28_ops.png"))
            await page.click('[data-act="coach"]'); await page.wait_for_timeout(400)
            await page.screenshot(path=os.path.join(OUT, "v28_coach.png"))
            await page.evaluate("() => __G.closeModal()")

            for k in ["school", "local", "sunset", "stadium"]:
                await page.evaluate("(k) => __G.v28.startVenue(k)", k)
                await page.wait_for_timeout(2100)
                await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, f"v28_{k}.png"))
            # 배너 — 일부러 띄워 촬영
            await page.evaluate("() => __G.v28.call('HOME RUN!', 'homer')")
            await page.wait_for_timeout(260)
            await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, "v28_homer.png"))
            await page.evaluate("() => __G.v28.inning('4회 말', '수비')")
            await page.wait_for_timeout(420)
            await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, "v28_inning.png"))
            # 390×680
            await page.set_viewport_size({"width": 390, "height": 680}); await page.wait_for_timeout(500)
            await page.evaluate("() => __G.v28.setVenue('local')")
            await page.wait_for_timeout(700)
            await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, "v28_phone_local.png"))
            await page.screenshot(path=os.path.join(OUT, "v28_phone_live.png"))
            over = await page.evaluate("() => ({sw: document.documentElement.scrollWidth, iw: innerWidth, fh: document.getElementById('field').getBoundingClientRect().height})")
            print("phone:", over)
            print("ERRS", len(errs), errs[:3])
            await browser.close()
    finally:
        srv.terminate()

asyncio.run(main())
