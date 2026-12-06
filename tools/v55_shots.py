"""v55 — 화면 전수 눈검수 스크린샷(390×844 · 390×680) + 넘침 계측.
python3 tools/v55_shots.py [w|p]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8853
PHONE = len(sys.argv) > 1 and sys.argv[1] == "p"
VW, VH = (390, 680) if PHONE else (390, 844)
PRE = "v55p" if PHONE else "v55"

PROBE = """() => {
  const doc = document.documentElement;
  const bad = [];
  document.querySelectorAll('body *').forEach(e => {
    const r = e.getBoundingClientRect();
    if (r.width <= 0 || r.height <= 0) return;
    if (getComputedStyle(e).visibility === 'hidden' || getComputedStyle(e).display === 'none') return;
    if (r.right > innerWidth + 1 || r.left < -1) {
      // 화면 밖으로 밀려 있는(스크롤 영역 안) 요소는 제외 — 조상 중 overflow 스크롤이 있으면 넘침이 아니다
      let p = e.parentElement, insideScroll = false;
      while (p && p !== document.body) {
        const cs = getComputedStyle(p);
        if (/(auto|scroll)/.test(cs.overflowX)) { insideScroll = true; break; }
        p = p.parentElement;
      }
      if (!insideScroll) bad.push(e.tagName + '.' + (e.className || '').toString().slice(0, 24) + ' r=' + Math.round(r.right));
    }
  });
  const m = document.getElementById('mBody');
  return { docW: doc.scrollWidth, vw: innerWidth,
    modalOver: m ? m.scrollWidth - m.clientWidth : 0,
    bad: bad.slice(0, 6) };
}"""


async def make_club(page):
    await page.click('[data-school="4"]'); await page.wait_for_timeout(150)
    await page.click('[data-act="next"]'); await page.wait_for_timeout(220)
    await page.click('[data-act="d16"]'); await page.wait_for_timeout(160)
    await page.click('[data-act="dp"]'); await page.wait_for_timeout(160)
    await page.click('[data-act="make"]'); await page.wait_for_timeout(1300)
    try:
        tut = await page.evaluate("() => __G.v38.tut")
        if tut["visible"]:
            await page.evaluate("() => __G.v38.tutClose(true)"); await page.wait_for_timeout(300)
    except Exception:
        pass


async def main():
    os.makedirs(OUT, exist_ok=True)
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    out = {}
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
            ctx = await b.new_context(viewport={"width": VW, "height": VH}, device_scale_factor=2.625)
            page = await ctx.new_page()
            errs = []
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.on("console", lambda m: errs.append("console:" + m.text) if m.type == "error" else None)
            await page.goto(f"http://127.0.0.1:{PORT}/index.html?v=55", wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
            await page.wait_for_timeout(700)
            try:
                if await page.locator("#intro").is_visible():
                    await page.click("#introSkip"); await page.wait_for_timeout(300)
            except Exception:
                pass
            await make_club(page)

            async def shot(name):
                await page.wait_for_timeout(280)
                await page.screenshot(path=os.path.join(OUT, f"{PRE}_{name}.png"))
                pr = await page.evaluate(PROBE)
                out[name] = pr

            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} document.getElementById('overlay').classList.add('hidden'); __G.showHub('dash'); }")
            await shot("home")
            await page.evaluate("() => __G.showHub('locker')")
            await shot("locker_bat")
            await page.evaluate("() => __G.v50.setView('pit')")
            await shot("locker_pit")
            await page.evaluate("() => { __G.v50.setView('bat'); __G.v50.gradePick('1'); }")
            await shot("locker_grade1")
            await page.evaluate("() => { __G.v50.gradePick('all'); }")
            # 타자 상세
            bid = await page.evaluate("() => { const p = CLUB.bat[0]; return p.pid; }")
            await page.evaluate("(pid) => openDetail(pid)", bid)
            await shot("detail_bat")
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
            # 투수 상세(보유 구종)
            pit = await page.evaluate("() => { const r = __G.v53.roster.slice().sort((a,b)=>b.count-a.count); return r[0]; }")
            pidd = await page.evaluate("(n) => (CLUB.pit.find(x => x.name === n) || {}).pid || ''", pit["name"])
            await page.evaluate("(pid) => { try { __G.v53.pitchDetail(pid); } catch (e) { openDetail(pid); } }", pidd)
            await shot("detail_pit")
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
            # 훈련장 + 결과
            await page.evaluate("() => { __G.showHub('dash'); __G.openTrain(); }")
            await page.wait_for_timeout(500)
            await shot("train_before")
            await page.evaluate("() => { try { __G.v53.trainReal(); } catch (e) {} }")
            await page.wait_for_timeout(700)
            await shot("train_result")
            trHead = await page.evaluate("() => __G.v54.trainHead")
            out["trainHead"] = trHead
            await page.evaluate("() => { try { __G.closeTrain(); } catch (e) {} try { __G.closeModal(); } catch (e) {} }")
            # 시즌
            await page.evaluate("() => __G.showHub('season')")
            await shot("season")
            await page.evaluate("() => { try { openMarket('trade'); } catch (e) {} }")
            await shot("trade")
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
            await page.evaluate("() => { try { openMarket('scout'); } catch (e) {} }")
            await shot("scout")
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
            await page.evaluate("() => { try { openAdmit(); } catch (e) {} }")
            await shot("admit")
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
            # 운영
            await page.evaluate("() => __G.showHub('ops')")
            await shot("ops")
            await page.evaluate("() => { try { openCoachCenter(); } catch (e) {} }")
            await shot("coach")
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
            await page.evaluate("() => { try { openShop(); } catch (e) {} }")
            await shot("shop")
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
            # 오늘의 마운드
            await page.evaluate("() => { __G.showHub('dash'); __G.v51.openMound('season'); }")
            await page.wait_for_timeout(700)
            await shot("mound")
            moundTxt = await page.evaluate("() => (document.querySelector('#mBody') || {}).innerText || ''")
            out["moundTxt"] = moundTxt[:500]
            # 경기
            await page.evaluate("() => { const b = document.querySelector('#mBody [data-mgo]'); if (b) b.click(); }")
            await page.wait_for_timeout(1800)
            await page.evaluate("() => { __G.auto(false); st.paused = true; if (st.stage !== 'idle') { st.seq = []; st.step = null; st.stage = 'idle'; } }")
            await page.wait_for_timeout(300)
            await shot("field")
            await page.evaluate("() => { try { openBullpen(); } catch (e) {} }")
            await shot("bullpen")
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
            await page.evaluate("() => { try { openBench(); } catch (e) {} }")
            await shot("bench")
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
            await page.evaluate("() => { try { openMenu('shift'); } catch (e) {} }")
            await shot("shift")
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
            # 자동 불펜 실동작 — 82구
            r1 = await page.evaluate("() => __G.v54.probe({ inning: 3, lead: 1, cur: 'sp', pitches: 82 })")
            out["autoPen"] = {"changed": r1.get("changed"), "cur": (r1.get("cur") or {}).get("name"),
                              "why": ((r1.get("log") or [{}])[0]).get("why"), "err": r1.get("err")}
            await shot("auto_pen")
            # 스킵 → 결과
            sk = await page.evaluate("() => { try { return adminSkipGame(); } catch (e) { return { err: String(e) }; } }")
            await page.wait_for_timeout(1200)
            await shot("result")
            out["skip"] = sk
            out["errors"] = errs[:10]
            await b.close()
    finally:
        srv.terminate()
    print(json.dumps(out, ensure_ascii=False, indent=1))


asyncio.run(main())
