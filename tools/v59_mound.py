"""v59 마운드/카드/타순 수정 확인 — 휴식 선발 표시와 실제 시작 선발 일치."""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview"); PORT = 8859

async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    url = f"http://127.0.0.1:{PORT}/index.html?v=58"
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for (w, h) in ((390, 844), (360, 800)):
            ctx = await b.new_context(viewport={"width": w, "height": h}, device_scale_factor=2)
            page = await ctx.new_page()
            errs = []
            page.on("pageerror", lambda e: errs.append(str(e)))
            await page.goto(url, wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
            await page.wait_for_timeout(600)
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
            # 오늘 선발에게 휴식 2경기를 붙여 둔 상태(경기 직후 흔한 상황)
            r = await page.evaluate("""() => {
              if (!SEASON.d) seasonNew(MY);
              const d = SEASON.d;
              const sp = findP1(CLUB.starter);
              d.rest[sp.name] = 2;
              seasonSave();
              const before = sp.name;
              renderHub();
              const cardStarter = (document.querySelector('.szRow .tg.r .t') || {}).innerText || '';
              openMound('season');
              const sum = document.getElementById('mndSum').innerText.replace(/\\n/g, ' | ');
              const rows = [...document.querySelectorAll('#mBody .mndRow')].map(e => e.innerText.replace(/\\n/g,' | ').slice(0, 60));
              const btns = [...document.querySelectorAll('#mBody .mndRow')].map(e => [...e.querySelectorAll('button')].map(b => (b.disabled ? '[off]' : '') + b.textContent).join(','));
              return { before, after: (findP1(CLUB.starter) || {}).name, sum, rows, btns,
                       cardStarter: cardStarter.replace(/\\n/g, ' ') };
            }""")
            print(w, json.dumps(r, ensure_ascii=False, indent=1))
            await page.screenshot(path=os.path.join(OUT, f"v59_fix_mound_{w}.png"))
            # 실제 시작 → 선발 일치
            r2 = await page.evaluate("""() => { moundStart(); return { started: !!st.started, sp: st.pit[st.my].p.name, clubStarter: (findP1(CLUB.starter) || {}).name }; }""")
            print(w, "start", json.dumps(r2, ensure_ascii=False))
            await page.wait_for_timeout(2000)
            r3 = await page.evaluate("""() => { st.paused = true; return { card: document.getElementById('pName2').textContent, role: document.getElementById('pRole').textContent,
              tr: [...document.querySelectorAll('#pTr .tchip')].map(e => (getComputedStyle(e).display === 'none' ? '(숨김)' : '') + e.textContent),
              btr: [...document.querySelectorAll('#bTr .tchip')].map(e => (getComputedStyle(e).display === 'none' ? '(숨김)' : '') + e.textContent) }; }""")
            print(w, "hud", json.dumps(r3, ensure_ascii=False))
            el = await page.query_selector('#cards')
            await el.screenshot(path=os.path.join(OUT, f"v59_fix_cards2_{w}.png"))
            print(w, "errs", errs[:4])
            await ctx.close()
        await b.close()
    srv.terminate()
asyncio.run(main())
