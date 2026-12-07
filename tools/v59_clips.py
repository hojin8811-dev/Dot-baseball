"""v59 잘림 전수 — 각 화면에서 overflow:hidden 인데 내용이 넘치는 텍스트 요소를 모은다 (360·390)."""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PORT = 8849

SCAN = """() => {
  const out = [];
  const seen = new Set();
  document.querySelectorAll('body *').forEach(e => {
    if (!e.firstChild) return;
    const cs = getComputedStyle(e);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (!/hidden|clip/.test(cs.overflowX) && !/hidden|clip/.test(cs.overflow)) return;
    const txt = (e.innerText || '').trim();
    if (!txt) return;
    if (e.scrollWidth <= e.clientWidth + 1) return;
    /* 부모도 잘리는 경우 중복 제거 — 자식 잎만 */
    const key = (e.className || e.tagName) + '|' + txt.slice(0, 40);
    if (seen.has(key)) return;
    seen.add(key);
    out.push({ c: (typeof e.className === 'string' ? e.className : e.tagName) || e.tagName,
      t: txt.replace(/\\n/g, ' / ').slice(0, 60),
      w: Math.round(e.clientWidth), sw: Math.round(e.scrollWidth),
      vis: e.getBoundingClientRect().width > 0 });
  });
  return out;
}"""

async def mkclub(page, url):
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
    await page.wait_for_timeout(300)

async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    url = f"http://127.0.0.1:{PORT}/index.html?v=58"
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for (w, h, tag) in ((360, 800, "360"), (390, 680, "390x680")):
            ctx = await b.new_context(viewport={"width": w, "height": h}, device_scale_factor=2)
            page = await ctx.new_page()
            await mkclub(page, url)
            print("====", tag)
            for tab in ("dash", "season", "office"):
                await page.evaluate("(t) => { __G.showHub(t); renderHub(); }", tab)
                await page.wait_for_timeout(250)
                print(tab, json.dumps(await page.evaluate(SCAN), ensure_ascii=False))
            for sub in (1, 2, 3):
                await page.evaluate("(s) => { __G.showHub('locker'); HUB.sub = s; renderHub(); }", sub)
                await page.wait_for_timeout(250)
                print("locker%d" % sub, json.dumps(await page.evaluate(SCAN), ensure_ascii=False))
            await page.evaluate("() => { __G.showHub('locker'); HUB.sub = 1; HUB.filter='all'; HUB.sort='cond'; renderHub(); }")
            await page.wait_for_timeout(250)
            print("roster_cond", json.dumps(await page.evaluate(SCAN), ensure_ascii=False))
            await page.evaluate("() => openTrain()")
            await page.wait_for_timeout(900)
            print("train", json.dumps(await page.evaluate(SCAN), ensure_ascii=False))
            await page.evaluate("() => { try { closeTrain(); } catch(e){} }")
            await page.evaluate("() => __G.playSeason()")
            await page.wait_for_timeout(2500)
            print("game", json.dumps(await page.evaluate(SCAN), ensure_ascii=False))
            await ctx.close()
        await b.close()
    srv.terminate()
asyncio.run(main())
