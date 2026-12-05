"""v46 — 훈련장 성장 팝업 실좌표 측정 + 경기 종료/매니저 보고 뒤로가기 실측(390×844·680).
PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright LD_LIBRARY_PATH=/workspace/.libs \
python3 tools/v46_measure.py [844|680]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8877
PHONE = len(sys.argv) > 1 and "680" in sys.argv[1]
VW, VH = 390, 680 if PHONE else 844
PRE = "v46_phone" if PHONE else "v46"

TRAIN = r"""() => {
  const P = TRN.proj, s = TRN.s, H = TRN.H, W = TRN.W;
  const out = { W: Math.round(W), H: Math.round(H), s: Math.round(s * 100) / 100,
    proj: P ? { ox: Math.round(P.ox), oy: Math.round(P.oy), dw: Math.round(P.dw), dh: Math.round(P.dh) } : null };
  out.lab = Object.keys(TZ).map(k => ({ k, y: Math.round(trPY(TZ[k].ly, P)), y0: Math.round(trPY(TZ[k].y0, P)) }));
  out.ents = TRN.ents.filter(e => e.vis).map(e => ({
    x: Math.round(e.x * 1000) / 1000, y: Math.round(e.y * 1000) / 1000, sc: e.sc || 1,
    feet: Math.round(trPY(e.y, P)), head: Math.round(trPY(e.y, P) - TR_H.player * (e.sc || 1) * s) }));
  out.pops = TRN.pops.map(p => ({ txt: p.txt, dr: p.dr, y: p.y,
    feet: Math.round(trPY(p.y, P)), head: Math.round(trPY(p.y, P) - (TR_H.player + 8 + (p.dr || 0)) * s) }));
  return out;
}"""


async def state(page):
    return await page.evaluate("""() => {
      const vis = id => { const e = document.getElementById(id); return !!e && !e.classList.contains('hidden') && !!e.getClientRects().length; };
      return { hub: vis('hub'), overlay: vis('overlay'), modal: document.getElementById('modal').classList.contains('show'),
        game: __G.state && __G.state.started && !__G.state.over, nav: (__G.v24 && __G.v24.nav) ? __G.v24.nav : null,
        hist: history.length, title: (document.getElementById('mTitle') || {}).textContent || '',
        report: !!document.querySelector('#mBody .repGrid') };
    }""")


async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    errs, rep = [], {}
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
            ctx = await b.new_context(viewport={"width": VW, "height": VH}, device_scale_factor=2)
            page = await ctx.new_page()
            page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
            page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            await page.goto(f"http://127.0.0.1:{PORT}/index.html?v=46", wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
            await page.wait_for_timeout(700)
            try:
                if await page.locator("#intro").is_visible():
                    await page.click("#introSkip"); await page.wait_for_timeout(250)
            except Exception:
                pass
            await page.click('[data-school="4"]'); await page.wait_for_timeout(200)
            await page.click('[data-act="next"]'); await page.wait_for_timeout(250)
            await page.click('[data-act="d16"]'); await page.wait_for_timeout(150)
            await page.click('[data-act="dp"]'); await page.wait_for_timeout(150)
            await page.click('[data-act="make"]'); await page.wait_for_timeout(1400)
            await page.evaluate("() => { try { __G.v38.tutClose(true); } catch (e) {} try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
            await page.wait_for_timeout(700)
            # 훈련장 — 팝업 좌표
            await page.evaluate("() => __G.openTrain()")
            await page.wait_for_timeout(1500)
            await page.evaluate("""() => { const b = document.querySelector('[data-trainrun]'); if (b) b.click(); }""")
            await page.wait_for_timeout(700)
            rep["train"] = await page.evaluate(TRAIN)
            await page.screenshot(path=os.path.join(OUT, f"{PRE}_train_pops.png"))
            await page.wait_for_timeout(500)
            await page.screenshot(path=os.path.join(OUT, f"{PRE}_train_pops2.png"))
            await page.evaluate("() => { try { __G.v18.closeTrain(); } catch (e) {} }")
            await page.wait_for_timeout(600)

            # 경기 → 끝까지 완주
            await page.evaluate("""() => { document.querySelector('[data-act="homeplay"]').click(); }""")
            await page.wait_for_timeout(2200)
            rep["matchState"] = await state(page)
            fin = await page.evaluate("""() => { __G.auto(false); __G.pause(true);
              let g = 0; while (!__G.state.over && g++ < 90) __G.v36.fast(30);
              return { over: __G.state.over, inn: __G.state.inning }; }""")
            await page.wait_for_timeout(900)
            rep["fin"] = fin
            rep["overlayState"] = await state(page)
            await page.screenshot(path=os.path.join(OUT, f"{PRE}_overlay.png"))
            # 뒤로가기 1회 — 오버레이에서
            await page.evaluate("() => history.back()")
            await page.wait_for_timeout(1100)
            rep["afterBackOverlay"] = await state(page)
            await page.screenshot(path=os.path.join(OUT, f"{PRE}_after_back_overlay.png"))
            # 매니저 보고 모달에서 뒤로가기
            if rep["afterBackOverlay"]["modal"]:
                await page.evaluate("() => history.back()")
                await page.wait_for_timeout(1000)
                rep["afterBackReport"] = await state(page)
                await page.screenshot(path=os.path.join(OUT, f"{PRE}_after_back_report.png"))
                await page.evaluate("() => history.back()")
                await page.wait_for_timeout(1000)
                rep["afterBackTwice"] = await state(page)
            rep["console"] = errs[:6]
            await b.close()
    finally:
        srv.terminate()
    print(json.dumps(rep, ensure_ascii=False, indent=1))


asyncio.run(main())
