import asyncio, os
from playwright.async_api import async_playwright
URL = "https://hojin8811-dev.github.io/Dot-baseball/?v=37"
OUT = "/workspace/work-kbb-v20/preview"

async def club(page):
    await page.click('[data-school="4"]'); await page.wait_for_timeout(150)
    await page.click('[data-act="next"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="d16"]'); await page.wait_for_timeout(150)
    await page.click('[data-act="dp"]'); await page.wait_for_timeout(150)
    await page.click('[data-act="make"]'); await page.wait_for_timeout(1200)

async def boot(browser, w, h):
    ctx = await browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=2.625)
    page = await ctx.new_page()
    await page.goto(URL, wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
    await page.wait_for_timeout(700)
    try:
        if await page.locator("#intro").is_visible(): await page.click("#introSkip")
    except Exception: pass
    await club(page)
    return ctx, page

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        # 1) 390×844 라커룸(다이아몬드) — 추천 라인업 + 탭 + 다이아몬드
        ctx, page = await boot(b, 390, 844)
        await page.evaluate("() => __G.showHub('locker')")
        await page.wait_for_timeout(5000)   # 라이벌 컷인 배너가 지나간 뒤
        scn = await page.evaluate("() => ({ cut: document.querySelector('.sceneFx, .sceneBanner') ? 'y' : 'n' })")
        await page.screenshot(path=os.path.join(OUT, "v37_phone_locker.png"))
        print("locker", scn)
        await ctx.close()
        # 2) 390×680 타순 탭 — 투수 슬롯 그룹
        ctx, page = await boot(b, 390, 680)
        await page.evaluate("() => __G.showHub('locker')")
        await page.wait_for_timeout(1200)
        await page.click('#hubBody .lkTb[data-lsub="2"]')
        await page.wait_for_timeout(600)
        await page.evaluate("""() => { const b = document.getElementById('hubBody'); const g = document.querySelector('#hubBody .armGrp');
          if (b && g) b.scrollTop += Math.round(g.getBoundingClientRect().top - b.getBoundingClientRect().top) - 40; }""")
        await page.wait_for_timeout(400)
        await page.screenshot(path=os.path.join(OUT, "v37_phone_pitchers.png"))
        await ctx.close()
        await b.close()

asyncio.run(main())
