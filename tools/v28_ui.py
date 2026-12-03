"""v28 UI 점검 — 다이아몬드 포메이션 · 코치 초빙 · 입부 테스트 · 운영비/명성."""
import asyncio, os, subprocess, sys
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8832
URL = f"http://127.0.0.1:{PORT}/index.html?ui=v28"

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
            await page.click('[data-school="4"]'); await page.wait_for_timeout(120)
            await page.click('[data-act="next"]'); await page.wait_for_timeout(180)
            await page.click('[data-act="d16"]'); await page.wait_for_timeout(100)
            await page.click('[data-act="dp"]'); await page.wait_for_timeout(100)
            await page.click('[data-act="make"]'); await page.wait_for_timeout(900)
            print("hub:", await page.evaluate("() => ({tab: __G.hub.tab, sub: __G.hub.sub, funds: __G.hub.funds})"))
            await page.click('[data-tab="locker"]'); await page.wait_for_timeout(400)
            await page.screenshot(path=os.path.join(OUT, "v28_ui_diamond.png"))
            print("dia cards:", await page.evaluate("() => document.querySelectorAll('.diaCard').length"))
            await page.click('[data-tab="ops"]'); await page.wait_for_timeout(400)
            await page.screenshot(path=os.path.join(OUT, "v28_ui_ops.png"))
            fund0 = await page.evaluate("() => __G.hub.funds")
            await page.click('[data-act="coach"]'); await page.wait_for_timeout(400)
            await page.screenshot(path=os.path.join(OUT, "v28_ui_coach.png"))
            # 코치 영입 (가장 싼 후보)
            hire = await page.evaluate("""() => {
              const rows = [...document.querySelectorAll('[data-hire]')];
              const b = rows.find(r => /만원/.test(r.textContent) && !r.disabled);
              if (!b) return null; const key = b.dataset.hire; b.click(); return key;
            }""")
            await page.wait_for_timeout(500)
            print("hire:", hire, "funds:", fund0, "->", await page.evaluate("() => __G.hub.funds"))
            print("coaches:", await page.evaluate("() => __G.v18.coaches"))
            await page.screenshot(path=os.path.join(OUT, "v28_ui_coach_after.png"))
            await page.evaluate("() => __G.closeModal()"); await page.wait_for_timeout(200)
            await page.click('[data-act="admit"]'); await page.wait_for_timeout(400)
            await page.screenshot(path=os.path.join(OUT, "v28_ui_admit.png"))
            ad = await page.evaluate("""() => { const b = document.querySelector('[data-admit]'); if (!b) return null; b.click(); return b.textContent; }""")
            await page.wait_for_timeout(500)
            print("admit:", ad, "total:", await page.evaluate("() => __G.clubLevel('all').length"))
            # 훈련 — 코치 특기 반영
            tr = await page.evaluate("() => { const r = __G.v18.runTraining(); return { gains: r && r.gains, left: r && r.left, ready: r && r.ready }; }")
            print("train:", tr)
            # 390x680
            await page.set_viewport_size({"width": 390, "height": 680}); await page.wait_for_timeout(400)
            await page.click('[data-tab="locker"]'); await page.wait_for_timeout(400)
            await page.screenshot(path=os.path.join(OUT, "v28_ui_diamond_680.png"))
            over = await page.evaluate("() => ({sw: document.documentElement.scrollWidth, iw: innerWidth, sh: document.documentElement.scrollHeight})")
            print("overflow:", over)
            print("ERRS", len(errs))
            for e in errs[:12]: print(" ", e)
            await browser.close()
    finally:
        srv.terminate()

asyncio.run(main())
