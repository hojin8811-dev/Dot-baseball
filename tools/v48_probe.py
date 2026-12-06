"""v48 — 시즌 결과 컷 · 경기 전 배너 · 토스트 대비 진단
PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright LD_LIBRARY_PATH=/workspace/.libs:/workspace/tmp/libs/usr/lib/x86_64-linux-gnu \
python3 tools/v48_probe.py [844|680]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PORT = 8872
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
            page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
            page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            await page.goto(f"http://127.0.0.1:{PORT}/index.html?v=48", wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
            await page.wait_for_timeout(600)
            try:
                if await page.locator("#intro").is_visible():
                    await page.click("#introSkip")
                    await page.wait_for_timeout(300)
            except Exception:
                pass
            await page.click('[data-school="4"]'); await page.wait_for_timeout(200)
            await page.click('[data-act="next"]'); await page.wait_for_timeout(250)
            await page.click('[data-act="d16"]'); await page.wait_for_timeout(150)
            await page.click('[data-act="dp"]'); await page.wait_for_timeout(150)
            await page.click('[data-act="make"]'); await page.wait_for_timeout(700)

            # ② 창단 직후 홈 — 배너가 제목을 덮는지
            fx1 = await page.evaluate("() => __G.v48.fx")
            print("founding fx:", json.dumps(fx1, ensure_ascii=False))
            await page.screenshot(path=os.path.join(OUT, f"v48_probe_home_{TAG}.png"))

            # 배너 규칙 단위 검사 — 홈에서는 안 뜸 / 경기 화면에서는 뜸
            print("pregame on hub:", json.dumps(await page.evaluate("() => __G.v48.pregame(false)"), ensure_ascii=False))
            await page.wait_for_timeout(260)
            print("hub after 260ms:", json.dumps(await page.evaluate("() => __G.v48.fx"), ensure_ascii=False))

            await page.evaluate("""() => { try { __G.v38.tutClose(true); } catch (e) {} try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }""")
            await page.wait_for_timeout(500)
            # 경기 시작
            await page.evaluate("""() => { const b = document.querySelector('[data-act="homeplay"]'); if (b) b.click(); }""")
            await page.wait_for_timeout(1600)
            print("pregame on match:", json.dumps(await page.evaluate("() => __G.v48.pregame(true)"), ensure_ascii=False))
            await page.wait_for_timeout(300)
            fx2 = await page.evaluate("() => __G.v48.fx")
            print("match fx:", json.dumps(fx2, ensure_ascii=False))
            await page.screenshot(path=os.path.join(OUT, f"v48_probe_match_banner_{TAG}.png"))
            await page.evaluate("() => __G.v48.hideFx()")

            # ③ 토스트
            await page.evaluate("() => __G.v47.toastProbe('구종 미니존 숨김 — 야구장을 넓게 봅니다')")
            await page.wait_for_timeout(320)
            print("toast style:", json.dumps(await page.evaluate("() => __G.v48.toastStyle()"), ensure_ascii=False))
            el = page.locator("#toast")
            await el.screenshot(path=os.path.join(OUT, f"v48_probe_toast_{TAG}.png"))
            await page.screenshot(path=os.path.join(OUT, f"v48_probe_match_{TAG}.png"))
            await page.evaluate("() => __G.v47.hideToast()")

            # ① 시즌 결과 — 일찍(200ms) / 충분히(1200ms)
            r = await page.evaluate("() => __G.v47.playSeasonToEnd()")
            print("season:", json.dumps({k: r[k] for k in ("gp", "phase", "champion")}, ensure_ascii=False))
            await page.wait_for_timeout(300)
            await page.evaluate("""() => { __G.showHub('season');
              const b = document.querySelector('[data-act=szresult]'); if (b) b.click(); }""")
            await page.wait_for_timeout(180)
            print("scn @180ms:", json.dumps(await page.evaluate("() => __G.v48.scn"), ensure_ascii=False)[:900])
            await page.screenshot(path=os.path.join(OUT, f"v48_probe_result_early_{TAG}.png"))
            await page.wait_for_timeout(1200)
            print("scn @1400ms:", json.dumps(await page.evaluate("() => __G.v48.scn"), ensure_ascii=False)[:900])
            print("plate:", json.dumps(await page.evaluate("() => __G.v48.scnPlate"), ensure_ascii=False))
            await page.screenshot(path=os.path.join(OUT, f"v48_probe_result_{TAG}.png"))
            await b.close()
    finally:
        srv.terminate()
    print("errors:", errs)

asyncio.run(main())
