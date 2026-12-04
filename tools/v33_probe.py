"""v33 개발용 실측 — 투수·야수 그려진 크기, 타자-포수 겹침(픽셀), ff_1 사용 여부, 구종 궤적.

사용법:
  PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright \
  LD_LIBRARY_PATH=/workspace/.libs:/workspace/tmp/libs/usr/lib/x86_64-linux-gnu \
  python3 tools/v33_probe.py [URL]
"""
import asyncio, functools, http.server, json, os, socket, sys, threading
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")


def serve():
    """file:// 은 WebP 를 교차 출처로 보고 캔버스가 오염된다(getImageData 불가). 로컬 HTTP 로 띄운다."""
    with socket.socket() as sk:
        sk.bind(("127.0.0.1", 0))
        port = sk.getsockname()[1]
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{port}/index.html"


async def main():
    url = sys.argv[1] if len(sys.argv) > 1 else serve()
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        ctx = await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2.625)
        page = await ctx.new_page()
        errs = []
        page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
        await page.goto(url, wait_until="networkidle")
        await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
        await page.wait_for_timeout(600)
        try:
            if await page.locator("#intro").is_visible():
                await page.click("#introSkip")
                await page.wait_for_timeout(200)
        except Exception:
            pass
        await page.click('[data-school="4"]')
        await page.wait_for_timeout(150)
        await page.click('[data-act="next"]')
        await page.wait_for_timeout(200)
        await page.click('[data-act="d16"]')
        await page.wait_for_timeout(150)
        await page.click('[data-act="dp"]')
        await page.wait_for_timeout(150)
        await page.click('[data-act="make"]')
        await page.wait_for_timeout(900)
        await page.evaluate("() => __G.showHub('season')")
        await page.wait_for_timeout(400)
        await page.click('[data-act="szplay"]')
        await page.wait_for_timeout(1400)
        # 경기가 idle 로 돌아오고 리플레이/배너가 끝날 때까지 기다린다
        await page.evaluate("() => { __G.state.auto = false; }")
        for _i in range(80):
            stt = await page.evaluate("() => ({stage: __G.state.stage, over: __G.state.over, paused: __G.state.paused})")
            if _i % 10 == 0:
                print("wait", _i, stt)
            if stt["stage"] == "idle":
                break
            try:
                await page.evaluate("() => __G.skipReplay && __G.skipReplay()")
            except Exception:
                pass
            await page.wait_for_timeout(250)
        await page.wait_for_timeout(900)
        print("STAGE:", await page.evaluate("() => ({stage: __G.state.stage, over: __G.state.over, view: __G.v33.viewOn, cer: __G.v33.cer})"))
        await page.evaluate("() => { __G.v32.setVenue('school'); }")
        await page.wait_for_timeout(300)

        print("ERRORS:", errs[:8])
        print("PIT:", json.dumps(await page.evaluate("() => __G.v33.pitScale"), ensure_ascii=False))
        print("FLD:", json.dumps(await page.evaluate("() => __G.v33.fldFrames"), ensure_ascii=False))
        print("TRAJ:", json.dumps(await page.evaluate("() => __G.v33.traj"), ensure_ascii=False))
        print("BATCAT:", json.dumps(await page.evaluate("() => __G.v33.batCatOverlap()"), ensure_ascii=False))
        # 대기 화면 — 마운드 투수와 내야수
        await page.evaluate("() => { __G.state.stage='idle'; __G.anim.swing=-1; __G.v20.renderNow(); }")
        await page.wait_for_timeout(300)
        await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, "v33_probe_field.png"))
        await page.evaluate("() => { __G.v29.setHand('우'); __G.v20.renderNow(); }")
        await page.wait_for_timeout(250)
        await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, "v33_probe_bat_R.png"))
        await page.evaluate("() => { __G.v29.setHand('좌'); __G.v20.renderNow(); }")
        await page.wait_for_timeout(250)
        await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, "v33_probe_bat_L.png"))
        await page.evaluate("() => { __G.v29.setHand(null); }")
        # 구종별 궤적 정지 컷 (같은 진행도 p)
        for k in ("fast", "slider", "curve", "change", "fork"):
            await page.evaluate("() => { window.__BALLDBG = {}; }")
            info = await page.evaluate("(k) => __G.v33.freezePitch(k, 0.94)", k)
            print("DBG", k, json.dumps(await page.evaluate("() => window.__BALLDBG"), ensure_ascii=False))
            print("PITCH", k, json.dumps(info, ensure_ascii=False))
            await page.wait_for_timeout(250)
            await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, "v33_probe_pitch_%s.png" % k))
            await page.evaluate("() => __G.v33.unfreeze()")
            await page.wait_for_timeout(200)
        print("ERRORS2:", errs[:8])
        await b.close()

asyncio.run(main())
