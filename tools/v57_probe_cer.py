"""v57 측정 2 — 홈런/장타 카메라 팬 때 포수·타자·주자 이름표와 주력 태그가
(a) 캔버스(카메라 프레임) 밖으로 잘리는지 (b) 캔버스 아래 하단 카드와 붙는지 실측한다.

PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright LD_LIBRARY_PATH=/workspace/.libs \
python3 tools/v57_probe_cer.py [URL]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "tmp", "v57")
PORT = 8842

PROBE = r"""
() => {
  const W0 = W, H0 = H;
  const sx = x => (x - CAM.x) * CAM.z + W0 / 2;
  const sy = y => (y - CAM.y) * CAM.z + H0 / 2;
  const cw = document.getElementById('fieldWrap') || document.getElementById('gameCanvas');
  const cv = document.getElementById('gameCanvas') || document.querySelector('canvas');
  const cr = cv ? cv.getBoundingClientRect() : null;
  const out = { W: W0, H: H0, cam: [Math.round(CAM.x), Math.round(CAM.y), +CAM.z.toFixed(2)],
    frame: viewFrame(), canvas: cr ? [Math.round(cr.left), Math.round(cr.top), Math.round(cr.width), Math.round(cr.height)] : null,
    rows: [], bad: [], low: 0 };
  LABEL_FIT.list.forEach(b => {
    const l = sx(b.x), r = sx(b.x + b.w), t = sy(b.y), bb = sy(b.y + b.h);
    const row = { k: b.kind, n: b.name, l: +l.toFixed(1), r: +r.toFixed(1), t: +t.toFixed(1), b: +bb.toFixed(1),
      dx: b.dx, dy: b.dy, out: [l < -.5 ? 'L' : '', r > W0 + .5 ? 'R' : '', t < -.5 ? 'T' : '', bb > H0 + .5 ? 'B' : ''].join('') };
    if (row.out) out.bad.push(row);
    if (bb > H0 - 8) out.low++;
    out.rows.push(row);
  });
  RUN_TAG.list.forEach(t => {
    const l = sx(t.x), r = sx(t.x + t.w), tt = sy(t.y), bb = sy(t.y + t.h);
    const row = { k: 'tag', n: t.text, l: +l.toFixed(1), r: +r.toFixed(1), t: +tt.toFixed(1), b: +bb.toFixed(1), out: '' };
    if (l < -.5 || r > W0 + .5 || tt < -.5 || bb > H0 + .5) { row.out = 'X'; out.bad.push(row); }
    if (bb > H0 - 8) out.low++;
    out.rows.push(row);
  });
  return out;
}
"""

CASES = [
    ("base", "camSnap();"),
    ("pitch", "camFocus(W*.5, H*.80, 1.07, .55);"),
    ("homerC", "camFocus(W*.5, H*.06, 1.10, .60);"),
    ("homerL", "camFocus(W*.10, H*.12, 1.10, .60);"),
    ("homerR", "camFocus(W*.90, H*.12, 1.10, .60);"),
    ("deepT", "camFocus(W*.5, H*.04, 1.14, .62);"),
]


async def main():
    os.makedirs(OUT, exist_ok=True)
    target = None
    for a in sys.argv[1:]:
        if a.startswith("http"):
            target = a
    srv = None
    if not target:
        srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                               cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
        target = f"http://127.0.0.1:{PORT}/index.html?v=57"
    try:
        async with async_playwright() as pw:
            b = await pw.chromium.launch()
            for vw, vh in ((390, 844), (390, 680)):
                ctx = await b.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=2.625)
                page = await ctx.new_page()
                await page.goto(target, wait_until="networkidle")
                await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
                await page.wait_for_timeout(500)
                try:
                    if await page.locator("#intro").is_visible():
                        await page.click("#introSkip")
                except Exception:
                    pass
                await page.click('[data-school="4"]'); await page.wait_for_timeout(140)
                await page.click('[data-act="next"]'); await page.wait_for_timeout(180)
                await page.click('[data-act="d16"]'); await page.wait_for_timeout(140)
                await page.click('[data-act="dp"]'); await page.wait_for_timeout(140)
                await page.click('[data-act="make"]'); await page.wait_for_timeout(900)
                try:
                    await page.evaluate("() => __G.v38.tutClose(true)")
                except Exception:
                    pass
                await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
                await page.wait_for_timeout(200)
                await page.evaluate("() => __G.v51.openMound('season')")
                await page.wait_for_timeout(400)
                await page.evaluate("() => { const b = document.querySelector('#mBody [data-mgo]'); if (b) b.click(); }")
                await page.wait_for_timeout(1600)
                await page.evaluate("""() => { try { __G.auto(false); } catch (e) {} try { HL.on = false; } catch (e) {}
                  st.paused = true; if (st.stage !== 'idle') { st.seq = []; st.step = null; st.stage = 'idle'; }
                  const hf = document.getElementById('hlFast'); if (hf) hf.classList.add('hidden'); }""")
                await page.wait_for_timeout(150)
                print("=== %dx%d ===" % (vw, vh))
                for v in ("school", "local", "sunset", "stadium"):
                    await page.evaluate("""(v) => { try { setVenue(v, true); } catch (e) { try { applyVenue(v); } catch (e2) {} }
                      const bs = [CLUB.bat[6], CLUB.bat[7], CLUB.bat[8]];
                      st.bases = [{ name: bs[0].name, spd: 78 }, { name: bs[1].name, spd: 66 }, { name: bs[2].name, spd: 91 }];
                      st.stage = 'flight'; A.ball.on = true; A.ball.x = W*.5; A.ball.y = H*.18; }""", v)
                    for cn, js in CASES:
                        await page.evaluate("() => { " + js + " updateCam(2.0); updateCam(2.0); render(); }")
                        await page.wait_for_timeout(120)
                        r = await page.evaluate(PROBE)
                        r["case"] = cn
                        print(json.dumps(r, ensure_ascii=False))
                        await page.screenshot(path=os.path.join(OUT, f"cer_{v}_{cn}_{vw}x{vh}.png"))
                await ctx.close()
            await b.close()
    finally:
        if srv:
            srv.terminate()


asyncio.run(main())
