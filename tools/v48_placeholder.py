"""v48 — 컷 이미지를 일부러 막아 두고 모달을 열어 '컷 준비 중' 판이 보이는지 확인.
PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright LD_LIBRARY_PATH=/workspace/.libs:/workspace/tmp/libs/usr/lib/x86_64-linux-gnu \
python3 tools/v48_placeholder.py [844|680]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PORT = 8873
PHONE = len(sys.argv) > 1 and "680" in sys.argv[1]
VW, VH = 390, 680 if PHONE else 844
TAG = "680" if PHONE else "844"
OUT = os.path.join(ROOT, "preview")


async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    errs = []
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ctx = await b.new_context(viewport={"width": VW, "height": VH}, device_scale_factor=2)
            page = await ctx.new_page()
            page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            # 결과 모달 컷 3장은 응답을 3초 늦춘다(느린 회선 흉내)
            async def slow(route):
                await asyncio.sleep(3)
                await route.continue_()
            await page.route("**/assets/scenes/draft_*.webp", slow)
            await page.goto(f"http://127.0.0.1:{PORT}/index.html?v=48", wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
            await page.wait_for_timeout(500)
            try:
                if await page.locator("#intro").is_visible():
                    await page.click("#introSkip"); await page.wait_for_timeout(250)
            except Exception:
                pass
            await page.click('[data-school="4"]'); await page.wait_for_timeout(180)
            await page.click('[data-act="next"]'); await page.wait_for_timeout(220)
            await page.click('[data-act="d16"]'); await page.wait_for_timeout(120)
            await page.click('[data-act="dp"]'); await page.wait_for_timeout(120)
            await page.click('[data-act="make"]'); await page.wait_for_timeout(900)
            await page.evaluate("() => { try { __G.v38.tutClose(true); } catch (e) {} try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
            await page.wait_for_timeout(400)
            r = await page.evaluate("() => __G.v47.playSeasonToEnd()")
            print("season:", r["gp"], r["phase"])
            await page.evaluate("""() => { __G.showHub('season');
              const b = document.querySelector('[data-act=szresult]'); if (b) b.click(); }""")
            await page.wait_for_timeout(600)
            st = await page.evaluate("() => __G.v48.scn")
            print(json.dumps(st, ensure_ascii=False)[:800])
            await page.screenshot(path=os.path.join(OUT, f"v48_placeholder_{TAG}.png"))
            # 컷 카드 2번째만 따로
            el = page.locator("#modal.show .scnB").nth(1)
            await el.screenshot(path=os.path.join(OUT, f"v48_placeholder_card_{TAG}.png"))
            await page.wait_for_timeout(3200)
            print("after load:", json.dumps(await page.evaluate("() => __G.v48.scn"), ensure_ascii=False)[:400])
            await page.screenshot(path=os.path.join(OUT, f"v48_placeholder_after_{TAG}.png"))
            await b.close()
    finally:
        srv.terminate()
    print("errors:", errs)

asyncio.run(main())
