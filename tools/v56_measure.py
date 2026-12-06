"""v56 측정 — 경기 화면 가장자리(파울라인 쪽) 주자·이름표 잘림 실측.
로컬 index.html을 띄워 4구장 × 만루 × 카메라(기본·투구 줌·좌/우 타구 추적)에서
RUN_TAG 상자 · 주자/타자/투수 이름표 상자 · 주자 스프라이트가 **화면(카메라 적용 뒤)** 밖으로
나가는지 센다. 결과는 tmp/v56/measure.json 에도 남긴다.

PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright \
LD_LIBRARY_PATH=/workspace/.libs python3 tools/v56_measure.py [URL]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "tmp", "v56")
PORT = 8831
VW, VH = 390, 844

PROBE = r"""
() => {
  const sx = x => (x - CAM.x) * CAM.z + W / 2;
  const sy = y => (y - CAM.y) * CAM.z + H / 2;
  const out = { W: W, H: H, cam: { x: +CAM.x.toFixed(1), y: +CAM.y.toFixed(1), z: +CAM.z.toFixed(3) },
    venue: FIELD_VENUE.mode, geo: { b1: GEO.b1, b3: GEO.b3, plate: GEO.plate }, rows: [], bad: [] };
  const c = document.createElement('canvas').getContext('2d');
  const plateBox = (cx, y, name) => {
    c.font = '700 9px "Noto Sans CJK KR", sans-serif';
    const tw = Math.max(30, Math.min(74, c.measureText(name).width + 14));
    return { x: +(cx - tw / 2).toFixed(1), y: +(y).toFixed(1), w: +tw.toFixed(1), h: 12.5 };
  };
  const chk = (kind, base, box) => {
    const l = sx(box.x), r = sx(box.x + box.w), t = sy(box.y), b = sy(box.y + box.h);
    const o = { kind: kind, base: base, l: +l.toFixed(1), r: +r.toFixed(1), t: +t.toFixed(1), b: +b.toFixed(1),
      out: [l < 2 ? 'L' + (2 - l).toFixed(1) : '', r > W - 2 ? 'R' + (r - W + 2).toFixed(1) : '',
            t < 2 ? 'T' + (2 - t).toFixed(1) : '', b > H - 2 ? 'B' + (b - H + 2).toFixed(1) : ''].filter(Boolean).join(' ') };
    if (o.out) out.bad.push(o);
    return o;
  };
  st.bases.forEach((b, i) => {
    if (!b) return;
    const q = runnerLeadPt(i);
    const hgt = chibiFieldH(q.y + 1);
    const fr = CHIBI.ready.rr_0 ? 'rr_0' : 'ff_0';
    const bx = CHIBI.box[fr];
    const halfW = bx ? bx.w * (hgt / (bx.h || hgt)) / 2 : hgt * .3;
    const tag = RUN_TAG.list.find(t => t.base === i + 1) || null;
    const row = { base: i + 1, name: b.name || String(b), cx: +q.x.toFixed(1), halfW: +halfW.toFixed(1),
      sprite: [+(q.x - halfW).toFixed(1), +(q.x + halfW).toFixed(1)],
      plate: plateBox(q.x + (i === 1 ? 30 : 0), q.y + 6, b.name || String(b)), tag: tag,
      spriteChk: chk('sprite', i + 1, { x: q.x - halfW, y: q.y - hgt, w: halfW * 2, h: hgt }) };
    row.plateChk = chk('plate', i + 1, row.plate);
    if (tag) row.tagChk = chk('tag', i + 1, tag);
    out.rows.push(row);
  });
  const bat = curBatter();
  if (bat) {
    const s = SLOTS.bat, side = batSide();
    const pb = plateBox(s.x * W - side * 15, s.y * H + 5, bat.name);
    out.batter = { name: bat.name, plate: pb, chk: chk('batPlate', 0, pb) };
  }
  const p = curPitcher();
  if (p) { const s = SLOTS.pit, r = tokenR('pit'); const pb = plateBox(s.x * W, s.y * H - r * .92 + r + 1, p.name); out.pitcher = { name: p.name, plate: pb, chk: chk('pitPlate', 0, pb) }; }
  return out;
}
"""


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
        target = f"http://127.0.0.1:{PORT}/index.html?v=56"
    try:
        async with async_playwright() as pw:
            b = await pw.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
            ctx = await b.new_context(viewport={"width": VW, "height": VH}, device_scale_factor=2)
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
            try:
                await page.evaluate("() => __G.v38.tutClose(true)")
            except Exception:
                pass
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
            await page.wait_for_timeout(300)
            await page.evaluate("() => __G.v51.openMound('season')")
            await page.wait_for_timeout(500)
            await page.evaluate("() => { const b = document.querySelector('#mBody [data-mgo]'); if (b) b.click(); }")
            await page.wait_for_timeout(1600)
            await page.evaluate("() => { __G.auto(false); st.paused = true; if (st.stage !== 'idle') { st.seq = []; st.step = null; st.stage = 'idle'; } }")

            venues = ["school", "local", "sunset", "stadium"]
            cams = {
                "base": "() => { camSnap(); render(); }",
                "zoom": "() => { CAM.x = CAM.tx = W * .5; CAM.y = CAM.ty = H * .80; CAM.z = CAM.tz = 1.07; camClamp(); render(); }",
                "panLeft": "() => { CAM.x = CAM.tx = W * .14; CAM.y = CAM.ty = H * .32; CAM.z = CAM.tz = 1.20; camClamp(); render(); }",
                "panRight": "() => { CAM.x = CAM.tx = W * .86; CAM.y = CAM.ty = H * .32; CAM.z = CAM.tz = 1.20; camClamp(); render(); }",
                "panDown": "() => { CAM.x = CAM.tx = W * .5; CAM.y = CAM.ty = H * .86; CAM.z = CAM.tz = 1.20; camClamp(); render(); }",
            }
            results, bad = {}, []
            for v in venues:
                await page.evaluate("""(v) => {
                  try { setVenue(v, true); } catch (e) { try { applyVenue(v); } catch (e2) {} }
                  const bs = [CLUB.bat[0], CLUB.bat[1], CLUB.bat[2]];
                  st.bases = [{ name: bs[0].name, spd: 78 }, { name: bs[1].name, spd: 66 }, { name: bs[2].name, spd: 91 }];
                }""", v)
                for cn, js in cams.items():
                    await page.evaluate(js)
                    await page.wait_for_timeout(150)
                    pr = await page.evaluate(PROBE)
                    results[f"{v}/{cn}"] = pr
                    for o in pr["bad"]:
                        bad.append(dict(o, state=f"{v}/{cn}"))
            json.dump({"errs": errs[:5], "bad": bad, "res": results}, open(os.path.join(OUT, "measure.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print("console errors:", errs[:5])
            print("bad count:", len(bad))
            for o in bad:
                print(o["state"], o["kind"], "base", o["base"], o["out"], "L", o["l"], "R", o["r"], "T", o["t"], "B", o["b"])
            await ctx.close()
            await b.close()
    finally:
        if srv:
            srv.terminate()


asyncio.run(main())
