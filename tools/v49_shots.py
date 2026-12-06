"""v49 대표 스크린샷 — 체력바(지친 주전/싱싱한 2군), 스카우트 별 분포, 감독실 계약·가산점."""
import asyncio, json, os, subprocess, sys
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PORT = 8834


async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    await asyncio.sleep(1)
    target = f"http://127.0.0.1:{PORT}/index.html?v=49"
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ctx = await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2.625)
            page = await ctx.new_page()
            await page.goto(target, wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
            try:
                if await page.locator("#intro").is_visible():
                    await page.click("#introSkip")
            except Exception:
                pass
            await page.wait_for_timeout(400)
            await page.click('[data-school="4"]')
            await page.click('[data-act="next"]')
            await page.wait_for_timeout(200)
            await page.click('[data-act="d16"]')
            await page.click('[data-act="dp"]')
            await page.click('[data-act="make"]')
            await page.wait_for_timeout(1200)
            await page.evaluate("() => { try { __G.v38.tutClose(true); } catch (e) {} }")
            # 3경기 연속 → 주전 지침
            await page.evaluate("() => __G.v43.setAllCond(100)")
            for _ in range(3):
                await page.evaluate("() => __G.v49.quickSim()")
            await page.wait_for_timeout(200)
            await page.evaluate("() => __G.showHub('locker')")
            await page.wait_for_timeout(700)
            await page.screenshot(path=os.path.join(ROOT, "preview", "v49_tired_diamond.png"))
            await page.evaluate("() => __G.hubTab('locker')")
            await page.evaluate("() => document.querySelector('[data-lsub=\"1\"]').click()")
            await page.wait_for_timeout(600)
            await page.screenshot(path=os.path.join(ROOT, "preview", "v49_tired_roster.png"))
            # 스카우트 보드
            await page.evaluate("() => { CLUB.funds = 5000; CLUB.fame = 60; saveClub(); }")
            await page.evaluate("() => __G.showHub('ops')")
            await page.wait_for_timeout(500)
            await page.evaluate("() => { const b = document.querySelector('[data-act=\"draft\"]'); if (b) b.click(); }")
            await page.wait_for_timeout(900)
            await page.screenshot(path=os.path.join(ROOT, "preview", "v49_scout_intro.png"))
            await page.evaluate("() => { const b = document.querySelector('[data-drstart]'); if (b) b.click(); }")
            await page.wait_for_timeout(1200)
            await page.screenshot(path=os.path.join(ROOT, "preview", "v49_scout_board.png"))
            print("stars on board:", json.dumps(await page.evaluate("""() => {
              const d = draftState();
              const rows = [...document.querySelectorAll('#mkList .mkRow')].slice(0, 6).map(r => r.innerText.replace(/\\s+/g, ' ').trim().slice(0, 46));
              const h = {1:0,2:0,3:0,4:0,5:0};
              (d.pool||[]).forEach(p => { h[scoutStars(p)]++; });
              return { rows, dist: h, n: (d.pool||[]).length };
            }"""), ensure_ascii=False))
            await ctx.close()
            await b.close()
    finally:
        srv.terminate()


asyncio.run(main())
