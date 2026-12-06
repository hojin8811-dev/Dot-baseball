"""v48 — 명예의 전당(시즌 3~4회 누적) 모바일 스크롤·여백·줄바꿈 점검
PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright LD_LIBRARY_PATH=/workspace/.libs:/workspace/tmp/libs/usr/lib/x86_64-linux-gnu \
python3 tools/v48_hall.py [844|680] [seasons]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PORT = 8875
PHONE = len(sys.argv) > 1 and "680" in sys.argv[1]
SEASONS = int(sys.argv[2]) if len(sys.argv) > 2 else 4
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
            for s in range(SEASONS):
                r = await page.evaluate("() => __G.v47.playSeasonToEnd()")
                print(f"season {s+1}:", r["gp"], r["phase"], r["seasonNo"], "hof", len(r["hof"]))
                await page.evaluate("() => __G.v47.newSeason()")
                await page.wait_for_timeout(300)
            await page.evaluate("() => { __G.showHub('dash'); }")
            await page.wait_for_timeout(400)
            await page.evaluate("() => { const b = document.querySelector('[data-act=hall]'); if (b) b.click(); }")
            await page.wait_for_timeout(700)
            h = await page.evaluate("() => __G.v48.hof")
            print("hof:", json.dumps(h, ensure_ascii=False))
            print("sub:", await page.evaluate("() => document.getElementById('mSub').innerText"))
            print("title:", await page.evaluate("() => document.getElementById('mTitle').innerText"))
            await page.screenshot(path=os.path.join(OUT, f"v48_probe_hall_{TAG}.png"))
            # 스크롤 아래쪽
            await page.evaluate("() => { const b = document.getElementById('mBody'); b.scrollTop = b.scrollHeight; }")
            await page.wait_for_timeout(400)
            await page.screenshot(path=os.path.join(OUT, f"v48_probe_hall_{TAG}_bottom.png"))
            print("scroll end:", await page.evaluate("() => { const b=document.getElementById('mBody'); return {st:b.scrollTop, sh:b.scrollHeight, ch:b.clientHeight}; }"))
            await b.close()
    finally:
        srv.terminate()
    print("errors:", errs)

asyncio.run(main())
