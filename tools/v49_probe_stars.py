"""v49 — 현재 scoutStars 분포 계측(수정 전 기준값).

창단 → 신입생 스카우트 풀 36명 · 교내 입부 풀 3명(여러 시드)의
pot · ovr · hiddenPot · 현재 별 분포를 찍는다.
"""
import asyncio, json, os, subprocess, sys
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PORT = 8831


async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    await asyncio.sleep(1)
    target = f"http://127.0.0.1:{PORT}/index.html?v=49probe"
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ctx = await b.new_context(viewport={"width": 390, "height": 844})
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
            try:
                await page.evaluate("() => { try { __G.v38.tutClose(true); } catch (e) {} }")
            except Exception:
                pass
            out = await page.evaluate("""() => {
              const hist = arr => { const h = {}; arr.forEach(s => h[s] = (h[s]||0)+1); return h; };
              const rows = arr => arr.map(p => ({ ovr: p.ovr, pot: p.pot, hid: p.hiddenPot, room: p.pot - p.ovr }));
              const dp = genDraftPool();
              const ad = [];
              for (let i = 0; i < 12; i++) admitPool('probe' + i).forEach(p => ad.push(p));
              const boards = genDraftPool(3);
              return {
                draft: { n: dp.length, stars: hist(dp.map(scoutStars)), rows: rows(dp) },
                draftLv3: { n: boards.length, stars: hist(boards.map(scoutStars)) },
                admit: { n: ad.length, stars: hist(ad.map(scoutStars)), rows: rows(ad) },
                roster: { stars: hist(CLUB.bat.concat(CLUB.pit).map(scoutStars)) }
              };
            }""")
            print(json.dumps(out["draft"]["stars"], ensure_ascii=False), "draft lv1")
            print(json.dumps(out["draftLv3"]["stars"], ensure_ascii=False), "draft lv3")
            print(json.dumps(out["admit"]["stars"], ensure_ascii=False), "admit")
            print(json.dumps(out["roster"]["stars"], ensure_ascii=False), "roster(창단)")
            dp = out["draft"]["rows"]
            dp.sort(key=lambda r: r["pot"])
            print("draft room/pot sample:", json.dumps(dp[:6] + dp[-6:], ensure_ascii=False))
            ad = out["admit"]["rows"]
            ad.sort(key=lambda r: r["pot"])
            print("admit room/pot sample:", json.dumps(ad[:6] + ad[-6:], ensure_ascii=False))
            await ctx.close()
            await b.close()
    finally:
        srv.terminate()


asyncio.run(main())
