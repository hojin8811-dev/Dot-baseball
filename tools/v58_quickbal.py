import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PORT = 8833
async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    url = f"http://127.0.0.1:{PORT}/index.html?v=58"
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width":390,"height":844})
        page = await ctx.new_page()
        errs=[]
        page.on("pageerror", lambda e: errs.append(str(e)))
        await page.goto(url, wait_until="networkidle")
        await page.wait_for_function("window.__G && window.__G.wizard")
        await page.wait_for_timeout(700)
        try:
            if await page.locator("#intro").is_visible():
                await page.click("#introSkip"); await page.wait_for_timeout(250)
        except Exception: pass
        await page.click('[data-school="4"]'); await page.wait_for_timeout(150)
        await page.click('[data-act="next"]'); await page.wait_for_timeout(200)
        await page.click('[data-act="d16"]'); await page.wait_for_timeout(150)
        await page.click('[data-act="dp"]'); await page.wait_for_timeout(150)
        await page.click('[data-act="make"]'); await page.wait_for_timeout(1200)
        await page.evaluate("() => { try { __G.v38.tutClose(true); } catch(e){} }")
        await page.wait_for_timeout(300)
        r = await page.evaluate("""() => {
          if (!SEASON.d) seasonNew(MY);
          const opp = Object.keys(TEAMS).find(k => k !== MY && TEAMS[k].lineup && TEAMS[k].lineup.length);
          const run = (how, n) => {
            __G.v58.setCondAll(100);
            const L = CLUB.lineup.map(e => findP1(e.pid)).filter(Boolean);
            L.slice(0, how).forEach(p => { p.cond = 25; });
            __G.v58.setCondAll0 && 0;
            saveClub(); applyClub();
            let my = 0, opr = 0, w = 0, l = 0;
            for (let i = 0; i < n; i++) {
              const g = quickGame(opp, MY);   /* 나는 홈 */
              opr += g.aw; my += g.hm;
              if (g.hm > g.aw) w++; else if (g.hm < g.aw) l++;
            }
            return { how, n, my:+(my/n).toFixed(2), opp:+(opr/n).toFixed(2), winPct:+(w/n*100).toFixed(1), rate: teamRate52(MY) };
          };
          return { n0: run(0, 3000), n1: run(1, 3000), n3: run(3, 3000), n5: run(5, 3000), n9: run(9, 3000), oppRate: teamRate52(opp) };
        }""")
        print(json.dumps(r, ensure_ascii=False, indent=1))
        print("errs", errs[:3])
        await b.close()
    srv.terminate()
asyncio.run(main())
