"""v58 스모크 — 홈 경고줄·마운드 경고·체력순 정렬·추천 라인업 체력 반영을 두 뷰포트에서 눈으로 확인."""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8831

async def main():
    os.makedirs(OUT, exist_ok=True)
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    url = f"http://127.0.0.1:{PORT}/index.html?v=58"
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for (w, h, tag) in ((390, 844, "844"), (390, 680, "680")):
            page = await b.new_page(viewport={"width": w, "height": h})
            page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: errs.append(str(e)))
            await page.goto(url, wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
            await page.wait_for_timeout(700)
            try:
                if await page.locator("#intro").is_visible():
                    await page.click("#introSkip"); await page.wait_for_timeout(250)
            except Exception:
                pass
            await page.click('[data-school="4"]'); await page.wait_for_timeout(150)
            await page.click('[data-act="next"]'); await page.wait_for_timeout(200)
            await page.click('[data-act="d16"]'); await page.wait_for_timeout(150)
            await page.click('[data-act="dp"]'); await page.wait_for_timeout(150)
            await page.click('[data-act="make"]'); await page.wait_for_timeout(1200)
            await page.evaluate("() => { try { __G.v38.tutClose(true); } catch(e){} }")
            await page.wait_for_timeout(300)
            # 세이브 확인
            await page.evaluate("() => { SEASON.d = null; __G.showHub('dash'); }")
            await page.wait_for_timeout(200)
            # 지친 주전 만들기
            info = await page.evaluate("""() => {
              const L = __G.v58.lineup;
              const names = L.map(e => e.name);
              __G.v58.setCond(names[0], 22); __G.v58.setCond(names[1], 38); __G.v58.setCond(names[2], 47);
              const sp = (findP1(CLUB.starter)||{}).name; if (sp) __G.v58.setCond(sp, 30);
              renderHub();
              return { names, sp, tired: __G.v58.tired };
            }""")
            await page.wait_for_timeout(400)
            print(tag, "tired", json.dumps(info["tired"], ensure_ascii=False))
            print(tag, "bar", json.dumps(await page.evaluate("() => __G.v58.bar"), ensure_ascii=False))
            await page.screenshot(path=os.path.join(OUT, f"v58_home_{tag}.png"))
            # 로스터 체력순
            await page.evaluate("() => { __G.showHub('locker'); HUB.sub = 1; HUB.sort = 'cond'; renderHub(); }")
            await page.wait_for_timeout(400)
            print(tag, "chips", await page.evaluate("() => __G.v58.sortChips"))
            print(tag, "roster", json.dumps(await page.evaluate("() => __G.v58.roster('cond').slice(0,5)"), ensure_ascii=False))
            print(tag, "overflow", await page.evaluate("() => { const b=document.getElementById('hubBody'); return [b.scrollWidth-b.clientWidth, document.documentElement.scrollWidth-document.documentElement.clientWidth]; }"))
            await page.screenshot(path=os.path.join(OUT, f"v58_roster_{tag}.png"))
            # 마운드
            await page.evaluate("() => { __G.showHub('dash'); }")
            await page.wait_for_timeout(200)
            await page.evaluate("() => { __G.v58.openMound('free'); }")
            await page.wait_for_timeout(400)
            print(tag, "mound", json.dumps(await page.evaluate("() => __G.v58.moundWarn"), ensure_ascii=False))
            await page.screenshot(path=os.path.join(OUT, f"v58_mound_{tag}.png"))
            await page.evaluate("() => { __G.closeModal(); }")
            # 추천 라인업
            rec = await page.evaluate("() => __G.v58.applyReco()")
            print(tag, "reco", json.dumps(rec["lineup"], ensure_ascii=False))
            await page.evaluate("() => { __G.showHub('locker'); HUB.sub = 3; renderHub(); }")
            await page.wait_for_timeout(400)
            await page.screenshot(path=os.path.join(OUT, f"v58_diamond_{tag}.png"))
            await page.close()
        await b.close()
    srv.terminate()
    print("ERRORS", json.dumps(errs[:6], ensure_ascii=False))

asyncio.run(main())
