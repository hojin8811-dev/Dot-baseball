"""v57 측정 3b — 2년차 코치 시장·재계약·3년차 전환까지 E2E.
시즌1(예약 4명) → 50경기 → 시즌2(코치 영입·시장 닫힘·빠른 경기 수입/체력) → 50경기 → 시즌3(재계약).

PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright LD_LIBRARY_PATH=/workspace/.libs \
python3 tools/v57_probe_season2.py [URL]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "tmp", "v57")
PORT = 8846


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
            ctx = await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2.625)
            page = await ctx.new_page()
            page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
            page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            await page.goto(target, wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.v57", timeout=30000)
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
            await page.wait_for_timeout(300)

            def dump(tag, obj):
                print(tag, json.dumps(obj, ensure_ascii=False)[:1500])

            dump("FUND0", await page.evaluate("() => ({ funds: CLUB.funds, fame: CLUB.fame, cond: Math.round(condAvg()*10)/10 })"))
            await page.evaluate("() => { __G.v50.scoutPick(2); __G.v50.admitPick(2); }")
            await page.evaluate("() => { __G.v47.playSeasonToEnd(); }")
            await page.wait_for_timeout(300)
            await page.evaluate("() => { __G.showHub('season'); const b = document.querySelector('[data-act=szresult]'); if (b) b.click(); }")
            await page.wait_for_timeout(400)
            dump("OFF1", await page.evaluate("() => ({ a: __G.v57.admissions, off: SEASON.d.off, cuts: CLUB.lastCuts||[], funds: CLUB.funds })"))
            await page.evaluate("() => { const b = document.querySelector('#modal.show [data-act=newseason]'); if (b) b.click(); }")
            await page.wait_for_timeout(800)
            dump("S2START", await page.evaluate("() => ({ a: __G.v57.admissions, mkt: __G.v57.coachMarket, funds: CLUB.funds, cond: Math.round(condAvg()*10)/10 })"))

            # 코치 영입 (타격코치 B급 380만원)
            hire = await page.evaluate("""() => { const L = __G.v57.coachMarket.list; const t = L.find(c => c.tier === 'B') || L[0];
              const before = CLUB.funds; const r = __G.v50.hireRaw('bat', t.id);
              return { id: t.id, name: t.name, cost: t.cost, before, after: CLUB.funds, r: r, mkt: __G.v57.coachMarket }; }""")
            dump("HIRE", hire)
            # 빠른 경기 1 — 시장 닫힘·수입·체력
            g1 = await page.evaluate("""() => { const f0 = CLUB.funds, c0 = Math.round(condAvg()*10)/10, e0 = (CLUB.coachMk|0);
              const r = seasonQuickMy();
              return { r: r && { sa: r.sa, sh: r.sh, win: r.sa < r.sh, gp: r.gp }, income: st.income,
                funds0: f0, funds1: CLUB.funds, cond0: c0, cond1: Math.round(condAvg()*10)/10, mk0: e0, mk1: CLUB.coachMk|0,
                open: coachMarketOpen() }; }""")
            dump("GAME1", g1)
            # 같은 주 안에서 코치 시장은 닫힌 채
            dump("MKTAFTER", await page.evaluate("() => __G.v57.coachMarket"))

            s2 = await page.evaluate("() => __G.v47.playSeasonToEnd()")
            dump("SEASON2", {k: s2[k] for k in ("n", "gp", "phase", "champion", "cups", "off")})
            dump("OFF2", await page.evaluate("() => ({ a: __G.v57.admissions, off: SEASON.d.off, cuts: CLUB.lastCuts||[], funds: CLUB.funds, coach: CLUB.coach })"))
            await page.evaluate("() => { __G.showHub('season'); const b = document.querySelector('[data-act=szresult]'); if (b) b.click(); }")
            await page.wait_for_timeout(400)
            txt = await page.evaluate("() => { const m = document.querySelector('#modal.show'); return m ? m.innerText.replace(/\\s+/g,' ') : ''; }")
            print("RESULT2:", txt[:420])
            await page.evaluate("() => { const b = document.querySelector('#modal.show [data-act=newseason]'); if (b) b.click(); }")
            await page.wait_for_timeout(800)
            dump("S3START", await page.evaluate("() => ({ a: __G.v57.admissions, mkt: __G.v57.coachMarket, state: __G.v47.state } )"))
            # 만료 계약 → 시장 닫으면 자동 재계약
            dump("RENEW", await page.evaluate("""() => { const before = __G.v57.coachMarket;
              coachMarketSet(false); const after = __G.v57.coachMarket;
              return { before: before, after: after, funds: CLUB.funds }; }"""))
            await page.screenshot(path=os.path.join(OUT, "season3_after.png"))
            # ── 시즌3 실제 경기 1경기 — 관리자 스킵으로 끝까지(돈줄·체력 1회·자동 불펜) ──
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
            await page.wait_for_timeout(200)
            await page.evaluate("() => __G.v51.openMound('season')")
            await page.wait_for_timeout(500)
            await page.evaluate("() => { const b = document.querySelector('#mBody [data-mgo]'); if (b) b.click(); }")
            await page.wait_for_timeout(1800)
            await page.evaluate("() => { try { const hf = document.getElementById('hlFast'); if (hf) hf.classList.add('hidden'); } catch (e) {} }")
            pre = await page.evaluate("""() => { const line = CLUB.lineup.map(e => findP1(e.pid)).filter(Boolean);
              return { funds: CLUB.funds, starter: (findP1(CLUB.starter)||{}).name||'',
                bat: line.map(p => ({ name: p.name, cond: Math.round(condPct(p)) })), inning: st.inning, started: st.started,
                pen: __G.v54.pen }; }""")
            dump("REALPRE", pre)
            res = await page.evaluate("""() => { const r = adminSkipGame();
              return { r: r, income: st.income, funds: CLUB.funds, guard: !!st.v51CondDone,
                pbox: (st.pbox && st.pbox[st.my] ? st.pbox[st.my].map(x => ({ n: x.name, outs: x.outs, h: x.h, k: x.k, r: x.r })) : []),
                pen: (st.autoPenLog||[]).slice(-4), score: [st.score[st.away], st.score[st.home]], over: st.over,
                bat: CLUB.lineup.map(e => findP1(e.pid)).filter(Boolean).map(p => ({ name: p.name, cond: Math.round(condPct(p)) })),
                res: (() => { const o = document.getElementById('overlay'); return o && !o.classList.contains('hidden') ? o.innerText.replace(/\\s+/g,' ').slice(0,180) : ''; })() }; }""")
            dump("REALGAME", res)
            await page.screenshot(path=os.path.join(OUT, "season3_realgame.png"))
            # 새로고침 유지
            await page.reload(wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.club", timeout=30000)
            await page.wait_for_timeout(1200)
            dump("RELOAD3", await page.evaluate("() => ({ a: __G.v57.admissions, mkt: __G.v57.coachMarket, state: __G.v47.state })"))
            await ctx.close()
            await b.close()
    finally:
        if srv:
            srv.terminate()
    print("ERRORS:", json.dumps(errs[:10], ensure_ascii=False))


asyncio.run(main())
