"""v57 측정 1b — 실제로 그려진 응원 띠(CHEER_BAND)와 관중석 치어리더 상자를 읽어
겹침·캔버스 밖 잘림을 센다. 4구장 × 2뷰포트에서 문구 3종 × 응원 팝을 모두 돌린 최악값도 함께 본다.

PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright LD_LIBRARY_PATH=/workspace/.libs \
python3 tools/v57_probe_cheer.py [URL]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "tmp", "v57")
PORT = 8845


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
                await page.wait_for_function("window.__G && window.__G.v57", timeout=30000)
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
                      camSnap(); CROWD.energy = .35; }""", v)
                    row = await page.evaluate("""() => {
                      const out = { venue: FIELD_VENUE.mode, worst: null, best: 0, clip: 0, minFs: 99, maxW: 0 };
                      Object.keys(TEAMS).forEach(k => {
                        [0, 1, 2].forEach(idx => {
                          [false, true].forEach(fire => {
                            const r = __G.v57.bandSet(k, idx, fire);
                            if (!r.rec) return;
                            out.minFs = Math.min(out.minFs, r.rec.fs);
                            out.maxW = Math.max(out.maxW, Math.round(r.box.r - r.box.l));
                            out.clip += r.clip;
                            if (r.over > 0 && (!out.worst || r.over > out.worst.over))
                              out.worst = { over: r.over, k: k, idx: idx, fire: fire, line: r.rec.line,
                                box: r.box, cheer: r.cheers.map(c => ({ l: Math.round(c.l), r: Math.round(c.r), ov: c.ov })) };
                          });
                        });
                      });
                      __G.v57.bandClear();
                      return out;
                    }""")
                    print(json.dumps(row, ensure_ascii=False))
                    await page.evaluate("""() => { const k = Object.keys(TEAMS)[126] || Object.keys(TEAMS)[0];
                      __G.v57.bandSet(k, 2, true); render(); }""")
                    await page.wait_for_timeout(100)
                    await page.screenshot(path=os.path.join(OUT, f"cheer_{v}_{vw}x{vh}.png"))
                    await page.evaluate("() => __G.v57.bandClear()")
                await ctx.close()
            await b.close()
    finally:
        if srv:
            srv.terminate()


asyncio.run(main())
