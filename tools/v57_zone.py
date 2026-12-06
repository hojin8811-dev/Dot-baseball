import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT="/workspace/v39_work"; PORT=8848
PROBE = r"""
() => {
  const z = document.getElementById('zoneMini');
  const cvs = document.getElementById('gameCanvas') || document.querySelector('canvas');
  const zr = z ? z.getBoundingClientRect() : null, cr = cvs ? cvs.getBoundingClientRect() : null;
  const vis = z && getComputedStyle(z).display !== 'none' && zr && zr.width > 4;
  const box = vis ? { l: zr.left - cr.left, t: zr.top - cr.top, r: zr.right - cr.left, b: zr.bottom - cr.top } : null;
  const sx = x => (x - CAM.x) * CAM.z + W / 2, sy = y => (y - CAM.y) * CAM.z + H / 2;
  const rows = [];
  const hit = (l, t, r, b) => box ? (Math.min(r, box.r) - Math.max(l, box.l)) > 0 && (Math.min(b, box.b) - Math.max(t, box.t)) > 0 : false;
  LABEL_FIT.list.forEach(b => { const l = sx(b.x), r = sx(b.x + b.w), t = sy(b.y), bb = sy(b.y + b.h); rows.push({ k: b.kind, n: b.name, l, t, r, b: bb, z: hit(l, t, r, bb) }); });
  RUN_TAG.list.forEach(t2 => { const l = sx(t2.x), r = sx(t2.x + t2.w), t = sy(t2.y), bb = sy(t2.y + t2.h); rows.push({ k: 'tag', n: t2.text, l, t, r, b: bb, z: hit(l, t, r, bb) }); });
  return { W, H, cam: [Math.round(CAM.x), Math.round(CAM.y), +CAM.z.toFixed(2)], box, vis, n: rows.length, hits: rows.filter(r => r.z) };
}
"""
async def main():
    srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--bind","127.0.0.1"],cwd=ROOT,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        async with async_playwright() as pw:
            b=await pw.chromium.launch()
            for vw,vh in ((390,844),(390,680)):
                ctx=await b.new_context(viewport={"width":vw,"height":vh},device_scale_factor=2.625); page=await ctx.new_page()
                await page.goto(f"http://127.0.0.1:{PORT}/index.html?v=57",wait_until="networkidle")
                await page.wait_for_function("window.__G && window.__G.v57",timeout=30000); await page.wait_for_timeout(500)
                try:
                    if await page.locator("#intro").is_visible(): await page.click("#introSkip")
                except Exception: pass
                await page.click('[data-school="4"]'); await page.wait_for_timeout(140)
                await page.click('[data-act="next"]'); await page.wait_for_timeout(180)
                await page.click('[data-act="d16"]'); await page.wait_for_timeout(140)
                await page.click('[data-act="dp"]'); await page.wait_for_timeout(140)
                await page.click('[data-act="make"]'); await page.wait_for_timeout(900)
                try: await page.evaluate("() => __G.v38.tutClose(true)")
                except Exception: pass
                await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }"); await page.wait_for_timeout(200)
                await page.evaluate("() => __G.v51.openMound('season')"); await page.wait_for_timeout(400)
                await page.evaluate("() => { const b = document.querySelector('#mBody [data-mgo]'); if (b) b.click(); }"); await page.wait_for_timeout(1600)
                await page.evaluate("() => { try { __G.auto(false); HL.on=false; } catch(e){} st.paused=true; if (st.stage!=='idle'){st.seq=[];st.step=null;st.stage='idle';} const hf=document.getElementById('hlFast'); if(hf) hf.classList.add('hidden'); const fb=document.getElementById('fxbanner'); if (fb) fb.classList.remove('show'); }")
                await page.wait_for_timeout(300)
                print("===", vw, vh)
                for v in ("school","stadium"):
                    await page.evaluate("(v) => { try { setVenue(v,true); } catch(e){ applyVenue(v); } camSnap(); const bs=[CLUB.bat[6],CLUB.bat[7],CLUB.bat[8]]; st.bases=[{name:bs[0].name,spd:78},{name:bs[1].name,spd:66},{name:bs[2].name,spd:91}]; }", v)
                    await page.evaluate("() => { camSnap(); render(); }"); await page.wait_for_timeout(150)
                    print(v, "base", json.dumps(await page.evaluate(PROBE), ensure_ascii=False)[:400])
                    await page.evaluate("() => { camFocus(W*.5,H*.06,1.10,.60); updateCam(2.0); updateCam(2.0); render(); }"); await page.wait_for_timeout(120)
                    print(v, "homer", json.dumps(await page.evaluate(PROBE), ensure_ascii=False)[:400])
                await ctx.close()
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
