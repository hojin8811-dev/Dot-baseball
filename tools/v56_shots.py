"""v56 스크린샷 — 경기 화면 가장자리(파울라인 쪽) 이름표·주자 잘림 확인용.
두 뷰포트(390×844 · 390×680)에서 학교 흙운동장(1루 .940W = 가장자리에 가까운 구장) 만루 상태와
카메라 팬 상태를 찍는다.

PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright \
LD_LIBRARY_PATH=/workspace/.libs python3 tools/v56_shots.py [URL]
"""
import asyncio, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8837


async def run(browser, target, vw, vh, phone=False):
    ctx = await browser.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=2.625)
    page = await ctx.new_page()
    errs = []
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    await page.goto(target, wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
    await page.wait_for_timeout(600)
    try:
        if await page.locator("#intro").is_visible():
            await page.click("#introSkip")
    except Exception:
        pass
    await page.click('[data-school="4"]'); await page.wait_for_timeout(150)
    await page.click('[data-act="next"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="d16"]'); await page.wait_for_timeout(150)
    await page.click('[data-act="dp"]'); await page.wait_for_timeout(150)
    await page.click('[data-act="make"]'); await page.wait_for_timeout(900)
    try:
        await page.evaluate("() => __G.v38.tutClose(true)")
    except Exception:
        pass
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(250)
    await page.evaluate("() => __G.v51.openMound('season')")
    await page.wait_for_timeout(450)
    await page.evaluate("() => { const b = document.querySelector('#mBody [data-mgo]'); if (b) b.click(); }")
    await page.wait_for_timeout(1800)
    # 하이라이트 연출 끄고 정지 — 연출 오버레이 없이 필드만
    await page.evaluate("""() => { try { __G.auto(false); } catch (e) {}
      try { HL.on = false; HL.mode = 'live'; } catch (e) {}
      try { document.getElementById('fxbanner').classList.add('hidden'); } catch (e) {}
      try { document.getElementById('hlIntro').classList.add('hidden'); } catch (e) {}
      st.paused = true; if (st.stage !== 'idle') { st.seq = []; st.step = null; st.stage = 'idle'; }
      st.inning = 4; st.half = 'top'; st.outs = 1;
      setVenue('school', false);
      const bs = [CLUB.bat[6], CLUB.bat[7], CLUB.bat[8]];
      st.bases = [{ name: bs[0].name, spd: 78 }, { name: bs[1].name, spd: 66 }, { name: bs[2].name, spd: 91 }];
      camSnap(); updateHud(); render(); }""")
    await page.wait_for_timeout(700)
    suff = "_phone" if phone else ""
    await page.screenshot(path=os.path.join(OUT, f"v56_field_leads{suff}.png"))
    await page.evaluate("""() => { CAM.x = CAM.tx = W * .86; CAM.y = CAM.ty = H * .34; CAM.z = CAM.tz = 1.20; camClamp();
      updateCamTag(); render(); }""")
    await page.wait_for_timeout(300)
    await page.screenshot(path=os.path.join(OUT, f"v56_field_leads_pan{suff}.png"))
    await page.evaluate("() => { camSnap(); render(); }")
    print(phone, "errors:", errs[:4])
    await ctx.close()


async def main():
    target = next((a for a in sys.argv[1:] if a.startswith("http")), None)
    srv = None
    if not target:
        srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                               cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
        target = f"http://127.0.0.1:{PORT}/index.html?v=56"
    try:
        async with async_playwright() as pw:
            b = await pw.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
            await run(b, target, 390, 844, False)
            await run(b, target, 390, 680, True)
            await b.close()
    finally:
        if srv:
            srv.terminate()

asyncio.run(main())
