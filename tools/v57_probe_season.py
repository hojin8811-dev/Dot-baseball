"""v57 측정 3 — 시즌 50경기 → 졸업/진급/스카우트·입부 예약 → 2년차 코치 시장 E2E 회귀.
v50~v56 변경(학년 필터·1학년 트레이드·스카우트/입부 예약·3학년 포지션 확정→드래프트→명예의 전당·
1년 코치 시장 재개장·v55 돈줄/체력/자동 불펜)이 시즌 전환에서 이어지는지 상태를 찍는다.

PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright LD_LIBRARY_PATH=/workspace/.libs \
python3 tools/v57_probe_season.py [URL]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "tmp", "v57")
PORT = 8843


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
    errs = []
    try:
        async with async_playwright() as pw:
            b = await pw.chromium.launch()
            for vw, vh in ((390, 844),):
                ctx = await b.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=2.625)
                page = await ctx.new_page()
                page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
                page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
                await page.goto(target, wait_until="networkidle")
                await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
                await page.wait_for_timeout(600)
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
                await page.wait_for_timeout(400)

                def dump(tag, obj):
                    print(tag, json.dumps(obj, ensure_ascii=False))

                dump("S1", await page.evaluate("() => __G.v47.state"))
                dump("COACH0", await page.evaluate("() => ({ open: coachMarketOpen(), mk: CLUB.coachMk, seed: CLUB.coachSeed, season: seasonNo(), c: (CLUB.coaches||[]).map(x=>x&&x.k) })"))

                # ── 스카우트 지명 2명 · 교내 입부 2명 예약 ─────────────────
                sc = await page.evaluate("() => { try { return __G.v50.scoutPick(2); } catch (e) { return { err: String(e) }; } }")
                dump("SCOUT", sc)
                ad = await page.evaluate("() => { try { return __G.v50.admitPick(2); } catch (e) { return { err: String(e) }; } }")
                dump("ADMIT", ad)
                dump("INC", await page.evaluate("() => __G.v50.incoming"))

                # ── 코치 1년 계약 상태에서 50경기 ───────────────────────────
                s1 = await page.evaluate("() => __G.v47.playSeasonToEnd()")
                dump("SEASON1", {k: s1[k] for k in ("n", "gp", "phase", "block", "champion", "cups", "tourHist", "off")})
                await page.wait_for_timeout(400)
                dump("AFTER_OFF", await page.evaluate("""() => ({ st: __G.v47.state, off: SEASON.d.off,
                  inc: __G.v50.incoming,
                  coaches: (CLUB.coaches||[]).map(x=>x?x.k:null), mk: CLUB.coachMk, open: coachMarketOpen() })"""))
                await page.evaluate("() => { __G.showHub('season'); const b = document.querySelector('[data-act=szresult]'); if (b) b.click(); }")
                await page.wait_for_timeout(600)
                await page.screenshot(path=os.path.join(OUT, "season_result.png"))
                txt = await page.evaluate("() => { const m = document.querySelector('#modal.show'); return m ? m.innerText.replace(/\\s+/g,' ') : ''; }")
                print("RESULT_MODAL:", txt[:700])
                # 새 시즌 시작
                nb = await page.evaluate("() => !!document.querySelector('#modal.show [data-act=newseason]')")
                print("newseason button:", nb)
                await page.evaluate("() => { const b = document.querySelector('#modal.show [data-act=newseason]'); if (b) b.click(); }")
                await page.wait_for_timeout(900)
                dump("SEASON2", await page.evaluate("() => ({ st: __G.v47.state, open: coachMarketOpen(), mk: CLUB.coachMk, season: seasonNo(), inc: __G.v50.incoming, coaches: (CLUB.coaches||[]).map(x=>x?x.k:null) })"))
                await page.screenshot(path=os.path.join(OUT, "season2_start.png"))
                # 코치 시장 화면
                await page.evaluate("() => { __G.showHub('office'); try { openCoachCenter('bat'); } catch (e) {} }")
                await page.wait_for_timeout(600)
                await page.screenshot(path=os.path.join(OUT, "season2_coach.png"))
                dump("COACHMKT", await page.evaluate("() => __G.v50.market"))
                await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")

            # ── 새로고침 뒤 시즌2 유지 ──────────────────────────────
            await page.reload(wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.club", timeout=30000)
            await page.wait_for_timeout(1200)
            dump("RELOAD2", await page.evaluate("() => ({ st: __G.v47.state, open: coachMarketOpen(), mk: CLUB.coachMk, season: seasonNo() })"))
            await ctx.close()
            await b.close()
    finally:
        if srv:
            srv.terminate()
    print("ERRORS:", json.dumps(errs[:12], ensure_ascii=False))


asyncio.run(main())
