"""v49 스모크 — 로드·창단·라커룸 체력바·훈련·경기 후 소모·코치 시장·종료 모달·별 분포."""
import asyncio, json, os, subprocess, sys
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PORT = 8833


async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    await asyncio.sleep(1)
    target = f"http://127.0.0.1:{PORT}/index.html?v=49"
    errs = []
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ctx = await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
            page = await ctx.new_page()
            page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
            page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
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
            await page.evaluate("() => { try { __G.v38.tutClose(true); } catch (e) {} __G.showHub('dash'); }")
            await page.wait_for_timeout(600)

            print("v49 keys:", await page.evaluate("() => Object.keys(__G.v49)"))
            print("condModel:", json.dumps(await page.evaluate("() => __G.v49.condModel"), ensure_ascii=False))
            print("stars:", json.dumps(await page.evaluate("() => __G.v49.stars()"), ensure_ascii=False)[:600])
            print("market:", json.dumps(await page.evaluate("() => __G.v49.market"), ensure_ascii=False))

            # 라커룸 다이아몬드 체력바
            await page.evaluate("() => __G.hubTab('locker')")
            await page.wait_for_timeout(500)
            bars = await page.evaluate("() => __G.v49.bars()")
            print("locker bars:", len(bars), json.dumps(bars[:4], ensure_ascii=False))
            await page.screenshot(path=os.path.join(ROOT, "preview", "v49_smoke_locker.png"))

            # 훈련
            await page.evaluate("() => __G.openTrain()")
            await page.wait_for_timeout(1200)
            await page.evaluate("() => { const b = document.querySelector('[data-trainrun]'); if (b) b.click(); }")
            await page.wait_for_timeout(800)
            print("train:", json.dumps(await page.evaluate("() => __G.v49.trainResult"), ensure_ascii=False))
            await page.evaluate("() => { try { __G.v18.closeTrain(); } catch (e) {} }")

            # 코치 시장 — 시즌 중 교체 차단
            await page.evaluate("() => __G.v49.marketClose()")
            h1 = await page.evaluate("() => __G.v49.hire('bat','b3')")
            print("hire during season (closed):", json.dumps(h1, ensure_ascii=False)[:300])
            h2 = await page.evaluate("() => { __G.v49.marketOpen(); return __G.v49.hire('bat','b3'); }")
            print("hire with market open:", json.dumps({k: h2[k] for k in ('ok','name','spent','toast')}, ensure_ascii=False))
            print("lock after hire:", await page.evaluate("() => [__G.v49.lockOf('bat'), __G.v49.lockOf('mgr')]"))
            print("sig texts:", await page.evaluate("() => __G.v49.sigTexts"))

            # 경기 — 체력 소모
            before = await page.evaluate("() => __G.v49.conds")
            await page.evaluate("() => { try { __G.closeModal(); } catch(e){} __G.showHub('dash'); }")
            await page.wait_for_timeout(400)
            await page.evaluate("""() => { document.querySelector('[data-act="homeplay"]').click(); }""")
            await page.wait_for_timeout(2000)
            await page.evaluate("""() => { __G.auto(false); __G.pause(true);
              let g = 0; while (!__G.state.over && g++ < 90) __G.v36.fast(30); }""")
            await page.wait_for_timeout(900)
            lg = await page.evaluate("() => __G.v49.lastGame")
            print("lastGame:", json.dumps({k: (lg[k] if k != 'bats' else lg[k][:3]) for k in ('bats','pits','rested','mul','rest')}, ensure_ascii=False)[:900])
            after = await page.evaluate("() => __G.v49.conds")
            bmap = {p['pid']: p['cond'] for p in before}
            diffs = sorted([(after[i]['name'], after[i]['cond'] - bmap.get(after[i]['pid'], after[i]['cond'])) for i in range(len(after))], key=lambda x: x[1])
            print("cond diffs:", json.dumps(diffs, ensure_ascii=False))
            await page.evaluate("() => { try { __G.closeModal(); } catch(e){} }")
            await page.wait_for_timeout(300)

            # 종료 확인 모달
            await page.evaluate("() => __G.v49.openExit()")
            await page.wait_for_timeout(300)
            print("exit:", json.dumps(await page.evaluate("() => __G.v49.exit"), ensure_ascii=False))
            await page.screenshot(path=os.path.join(ROOT, "preview", "v49_smoke_exit.png"))
            print("errs:", errs[:6])
            await ctx.close()
            await b.close()
    finally:
        srv.terminate()


asyncio.run(main())
