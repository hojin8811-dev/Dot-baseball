"""v1 라이브/로컬 검수 — 390×844 세로, 콘솔 오류 0 · 가로 넘침 0 · 이미지 404 0 확인 후 스크린샷.

사용법:
  LD_LIBRARY_PATH=/workspace/.libs python3 tools/live_check.py                     # 로컬 http 서버(루트)
  LD_LIBRARY_PATH=/workspace/.libs python3 tools/live_check.py https://.../Dot-baseball/?v=1
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8821
TAG = "v1_live"


async def check(target, label):
    errs, failed, bad_resp = [], [], []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        page = await b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.on("response", lambda r: bad_resp.append(f"{r.status} {r.url}") if r.status >= 400 else None)

        await page.goto(target, wait_until="networkidle")
        await page.wait_for_function("window.__G && document.querySelector('.pwrap img') && document.querySelector('.pwrap img').naturalWidth>0", timeout=25000)
        await page.wait_for_timeout(1200)

        info = await page.evaluate("""() => {
          const imgs = [...document.images];
          const d = document.documentElement;
          const over = [...document.querySelectorAll('#app *')].filter(el => {
            const r = el.getBoundingClientRect(); return r.width > 0 && (r.right > 390.6 || r.left < -0.6);
          }).map(el => (el.className && el.className.baseVal === undefined ? el.className : el.tagName));
          return {
            title: document.title,
            scrollW: d.scrollWidth, innerW: innerWidth, scrollH: d.scrollHeight, innerH: innerHeight,
            overflow: over.slice(0, 8),
            imgs: imgs.length, brokenImgs: imgs.filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src')),
            faces: Object.keys(SPRITES || {}).filter(k => k.startsWith('face_')).map(k => [k, SPRITES[k].naturalWidth]),
            portraits: Object.keys(SPRITES || {}).filter(k => k.startsWith('portrait_')).map(k => [k, SPRITES[k].naturalWidth]),
            brand: document.querySelector('.brand') ? document.querySelector('.brand').innerText.replace(/\\n/g, ' ') : null
          };
        }""")
        print(f"[{label}] " + json.dumps(info, ensure_ascii=False), flush=True)

        await page.screenshot(path=os.path.join(OUT, f"{TAG}_{label}_idle.png"))
        # 한 이닝 자동 진행 화면
        await page.evaluate("() => { const b=[...document.querySelectorAll('.tool')].find(x=>/자동/.test(x.innerText)); if(b) b.click(); }")
        await page.wait_for_timeout(3500)
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_{label}_play.png"))
        st = await page.evaluate("() => ({inning: (typeof st!=='undefined') ? st.inning : null, outs: (typeof st!=='undefined') ? st.outs : null, phase: (typeof st!=='undefined') ? st.phase : null, score: (typeof st!=='undefined') ? [st.score.a, st.score.b] : null})")
        print(f"[{label}] state " + json.dumps(st, ensure_ascii=False), flush=True)
        await b.close()

    print(f"[{label}] consoleErrors={len(errs)} {json.dumps(errs[:8], ensure_ascii=False)}", flush=True)
    print(f"[{label}] requestFailed={len(failed)} {json.dumps(failed[:8], ensure_ascii=False)}", flush=True)
    print(f"[{label}] http>=400={len(bad_resp)} {json.dumps(bad_resp[:8], ensure_ascii=False)}", flush=True)
    return info, errs, failed, bad_resp


async def main():
    os.makedirs(OUT, exist_ok=True)
    target = sys.argv[1] if len(sys.argv) > 1 else None
    srv = None
    if not target:
        srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                               cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
        target = f"http://127.0.0.1:{PORT}/index.html?v=1"
    try:
        info, errs, failed, bad = await check(target, "local" if srv else "live")
        ok = not errs and not failed and not bad and not info["overflow"] and not info["brokenImgs"] and info["scrollW"] <= 390
        print("RESULT", "PASS" if ok else "FAIL", target, flush=True)
        return 0 if ok else 1
    finally:
        if srv:
            srv.terminate()


sys.exit(asyncio.run(main()))
