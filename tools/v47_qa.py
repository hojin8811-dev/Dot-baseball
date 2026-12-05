"""v47 — 시즌·졸업 루프 E2E + UI 마감 QA (390×844 / 390×680).

① 두 시즌 연속 50경기 완주 → 졸업·진급·신입생 → 시즌2/3 전환 무결성
② 전환 초기화(훈련 2회 · 준비도 · 이벤트/선배 · 운영 후원 쿨다운)
③ 누적 기록(명예의 전당 · 우승기 · 프로 지명)
④ 홈 제목 단색 공 SVG(이모지 0) · 경기 토스트 1줄 위치 · 구장 배지
⑤ 스크린샷 preview/v47_*.png

PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright LD_LIBRARY_PATH=/workspace/.libs:/workspace/tmp/libs/usr/lib/x86_64-linux-gnu \
python3 tools/v47_qa.py [844|680]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8874
PHONE = len(sys.argv) > 1 and "680" in sys.argv[1]
VW, VH = 390, 680 if PHONE else 844
PRE = "v47_phone" if PHONE else "v47"


async def shot(page, name):
    await page.screenshot(path=os.path.join(OUT, f"{PRE}_{name}.png"))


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
            await page.goto(f"http://127.0.0.1:{PORT}/index.html?v=47", wait_until="networkidle")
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
            await page.click('[data-act="make"]'); await page.wait_for_timeout(1500)
            await page.evaluate("() => { try { __G.v38.tutClose(true); } catch (e) {} try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
            await page.evaluate("() => { const f = document.getElementById('fxbanner'); if (f) f.classList.remove('show'); }")
            await page.wait_for_timeout(900)

            # ① 홈 — 제목 아이콘(단색 공 SVG)·이모지 0·스크롤 0
            await shot(page, "home")
            rep["home"] = await page.evaluate("""() => {
              const t = document.querySelector('.vhHeroT');
              const svg = t ? t.querySelector('svg') : null;
              const ball = svg ? { w: Math.round(svg.getBoundingClientRect().width),
                fill: [...svg.querySelectorAll('[fill]')].map(x => x.getAttribute('fill')),
                stroke: [...svg.querySelectorAll('[stroke]')].map(x => x.getAttribute('stroke')) } : null;
              const b = document.getElementById('hubBody');
              const emo = __G.v46.emoji;
              return { title: t ? t.innerText.trim() : '', ball, emoji: emo, scroll: b.scrollHeight - b.clientHeight,
                ovx: b.scrollWidth > b.clientWidth + 1, cards: document.querySelectorAll('#hubBody .vhStat').length };
            }""")

            # ② 경기 토스트 — 1줄·상단 배너 아래·2루 주수 위
            await page.evaluate("""() => { const b = document.querySelector('[data-act="homeplay"]'); if (b) b.click(); }""")
            await page.wait_for_timeout(2200)
            rep["toast"] = await page.evaluate("() => __G.v47.toastProbe('구종 미니존 숨김 — 야구장을 넓게 봅니다')")
            await shot(page, "match_toast")
            rep["toastLong"] = await page.evaluate("() => __G.v47.toastProbe('투수 교체 완료 · 백동길 → 신하준 (3회 2사)')")
            await page.wait_for_timeout(200)
            await page.evaluate("() => __G.v47.hideToast()")
            # 배지(구장·중계캠·LIVE)·이닝 스코어
            rep["badges"] = await page.evaluate("""() => {
              const r = id => { const e = document.getElementById(id); if (!e) return null; const b = e.getBoundingClientRect(), c = getComputedStyle(e);
                return { id, box: [Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)],
                  radius: c.borderRadius, font: c.fontSize, ls: c.letterSpacing, bg: c.backgroundImage.slice(0, 40) }; };
              const line = document.getElementById('line');
              return { live: r('live'), cam: r('camTag'), venue: r('venueTag'),
                line: line ? { h: Math.round(line.getBoundingClientRect().height), bg: getComputedStyle(line).backgroundImage.slice(0, 40) } : null,
                emoji: __G.v46.emoji.length };
            }""")
            await page.wait_for_timeout(600)
            await shot(page, "match_badges")

            # ③ 9이닝 완주
            fin = await page.evaluate("""() => { __G.auto(false); __G.pause(true);
              let g = 0; while (!__G.state.over && g++ < 120) __G.v36.fast(30);
              const s = __G.state; return { over: s.over, inn: s.inning, score: s.score }; }""")
            rep["nine"] = fin
            await page.wait_for_timeout(500)
            await shot(page, "match_over")
            await page.evaluate("() => { const b = document.getElementById('btnTeams2'); if (b) b.click(); }")
            await page.wait_for_timeout(1500)
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
            await page.wait_for_timeout(500)

            # ④ 시즌1 — 50경기 완주 (두 대회 결송까지)
            rep["s1"] = await page.evaluate("() => __G.v47.playSeasonToEnd()")
            await page.wait_for_timeout(400)
            await page.evaluate("() => { __G.showHub('season'); const b = document.querySelector('[data-act=szresult]'); if (b) b.click(); }")
            await page.wait_for_timeout(800)
            await shot(page, "season_result")
            rep["result"] = await page.evaluate("""() => { const m = document.querySelector('#modal.show');
              return m ? { open: true, txt: m.innerText.replace(/\\s+/g, ' ').slice(0, 220),
                btn: [...m.querySelectorAll('[data-act="newseason"]')].length } : { open: false }; }""")
            rep["done"] = await page.evaluate("() => __G.v47.state")

            # ⑤ 시즌2 — 결과 모달의 '새 시즌 시작'으로 (실제 사용자 경로)
            await page.evaluate("() => { const b = document.querySelector('#modal.show [data-act=newseason]'); if (b) b.click(); }")
            await page.wait_for_timeout(900)
            rep["s2"] = await page.evaluate("() => __G.v47.state")
            await page.evaluate("() => __G.showHub('dash')")
            await page.wait_for_timeout(500)
            await shot(page, "season2_home")
            rep["home2"] = await page.evaluate("""() => { const b = document.getElementById('hubBody');
              return { scroll: b.scrollHeight - b.clientHeight, txt: b.innerText.replace(/\\s+/g, ' ').slice(0, 260), emoji: __G.v46.emoji.length }; }""")
            rep["trainBtn2"] = await page.evaluate("""() => { const b = document.querySelector('[data-act=train]');
              return { txt: b ? b.innerText.replace(/\\s+/g, ' ') : '', dis: b ? b.disabled : null }; }""")
            await page.evaluate("() => __G.showHub('ops')")
            await page.wait_for_timeout(500)
            await shot(page, "season2_ops")
            rep["ops2"] = await page.evaluate("""() => [...document.querySelectorAll('.ow3 button')].map(b => ({ txt: b.innerText.replace(/\\s+/g, ' '), dis: b.disabled }))""")
            await page.evaluate("() => __G.showHub('locker')")
            await page.wait_for_timeout(500)
            await shot(page, "season2_locker")
            rep["locker2"] = await page.evaluate("""() => { const rows = document.querySelectorAll('#hubBody .lkRow'); return { rows: rows.length,
              txt: (document.querySelector('#hubBody') || {}).innerText.replace(/\\s+/g, ' ').slice(0, 120) }; }""")

            # ⑥ 시즌2 — 50경기 완주 → 누적 기록 확인
            rep["s2end"] = await page.evaluate("() => __G.v47.playSeasonToEnd()")

            # ⑦ 시즌3 전환 → 누적(명예의 전당 2 · 시즌3 · 프로 지명 누적)
            rep["s3"] = await page.evaluate("""() => {
              __G.showHub('season');
              const b = document.querySelector('[data-act=szresult]'); if (b) b.click();
              const nb = document.querySelector('#modal.show [data-act=newseason]'); if (nb) nb.click();
              return __G.v47.state; }""")
            await page.wait_for_timeout(700)
            rep["hof3"] = await page.evaluate("""() => { const s = __G.v47.state;
              return { hof: s.hof, seasonNo: s.seasonNo, pros: s.pros, grads: s.grads, lineupOk: s.lineupOk,
                starterOk: s.starterOk, pos: s.pos, roles: s.roles, total: s.total, train: s.train,
                fundWait: s.fundWait, cal: s.cal }; }""")
            await page.evaluate("() => __G.showHub('season')")
            await page.wait_for_timeout(500)
            await shot(page, "season3_hall")
            await page.evaluate("() => __G.showHub('dash')")
            await page.wait_for_timeout(400)
            await shot(page, "season3_home")
            rep["console"] = errs[:10]
            await b.close()
    finally:
        srv.terminate()
    print(json.dumps(rep, ensure_ascii=False, indent=1, default=str))


asyncio.run(main())
