"""v45 — 상용화 마감 2차 QA (390×844 / 390×680).
① 경기 화면 시인성(하이라이트 배너 위치·크기 · 구종 미니존 크기) ② 훈련장 성장 팝업 계단식
③ 액션 버튼 아이콘(컬러 이모지 0) ④ 리플레이/경기 중 뒤로가기 ⑤ 스크롤 overscroll
⑥ 창단 → 훈련 → 운영 → 경기 → 보고 완주 + 스크린샷.

PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright LD_LIBRARY_PATH=/workspace/.libs \
python3 tools/v45_qa.py [844|680]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8865
PHONE = len(sys.argv) > 1 and "680" in sys.argv[1]
VW, VH = 390, 680 if PHONE else 844
PRE = "v45_qa_phone" if PHONE else "v45_qa"


async def shot(page, name):
    await page.screenshot(path=os.path.join(OUT, f"{PRE}_{name}.png"))


EMOJI_RE = r"[\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F]"


async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    errs, report = [], {}
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
            ctx = await b.new_context(viewport={"width": VW, "height": VH}, device_scale_factor=2)
            page = await ctx.new_page()
            page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
            page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            await page.goto(f"http://127.0.0.1:{PORT}/index.html?v=45", wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
            await page.wait_for_timeout(800)
            try:
                if await page.locator("#intro").is_visible():
                    await shot(page, "0_intro")
                    await page.click("#introSkip")
                    await page.wait_for_timeout(300)
            except Exception:
                pass
            # 창단
            await page.click('[data-school="4"]'); await page.wait_for_timeout(250)
            await page.click('[data-act="next"]'); await page.wait_for_timeout(300)
            await page.click('[data-act="d16"]'); await page.wait_for_timeout(200)
            await page.click('[data-act="dp"]'); await page.wait_for_timeout(200)
            await page.click('[data-act="make"]'); await page.wait_for_timeout(1500)
            try:
                tut = await page.evaluate("() => __G.v38.tut")
                if tut["visible"]:
                    await page.evaluate("() => __G.v38.tutClose(true)")
            except Exception:
                pass
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
            await page.wait_for_timeout(1800)
            await shot(page, "1_home")
            report["home"] = await page.evaluate(r"""() => {
              const b = document.getElementById('hubBody');
              const acts = [...document.querySelectorAll('#hubBody button')];
              const emo = acts.filter(x => /[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]/u.test(x.innerText.replace(/[★☆→←↑↓·•ⓘ]/g, '')))
                .map(x => x.innerText.replace(/\s+/g, ' ').trim());
              return { scroll: b.scrollHeight - b.clientHeight, ovx: b.scrollWidth > b.clientWidth + 1,
                acts: acts.length, emo: emo,
                ic: document.querySelectorAll('#hubBody .actIc, #hubBody .mbIc svg').length,
                osb: getComputedStyle(b).overscrollBehaviorY,
                moodBtn: [...document.querySelectorAll('.moodBtns button')].map(x => x.innerText.replace(/\s+/g, ' ').trim()) };
            }""")

            # 훈련 — 성장 팝업이 여러 명 겹칠 때 간격
            await page.evaluate("() => __G.openTrain()")
            await page.wait_for_timeout(1500)
            await shot(page, "2_train")
            await page.evaluate("""() => { const b = document.querySelector('[data-trainrun]'); if (b) b.click(); }""")
            await page.wait_for_timeout(700)
            await shot(page, "3_train_pops")
            pops = await page.evaluate("() => __G.v45.pops")
            report["pops"] = pops
            await page.wait_for_timeout(900)
            await shot(page, "4_train_result")
            await page.evaluate("() => { try { __G.v18.closeTrain(); } catch (e) {} }")
            await page.wait_for_timeout(500)

            # 운영 탭 — 특식·의무실·후원 버튼 아이콘
            await page.evaluate("() => __G.showHub('ops')")
            await page.wait_for_timeout(700)
            await shot(page, "5_ops")
            report["ops"] = await page.evaluate(r"""() => {
              const rows = [...document.querySelectorAll('.ow3 button')];
              return { n: rows.length, emo: rows.filter(x => /[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]/u.test(x.innerText.replace(/[★☆→←↑↓·•ⓘ]/g, '')))
                  .map(x => x.innerText.replace(/\s+/g, ' ').trim()),
                ic: rows.map(x => !!x.querySelector('svg')), txt: rows.map(x => x.innerText.replace(/\s+/g, ' ').trim().slice(0, 40)) };
            }""")
            await page.evaluate("() => __G.showHub('dash')")
            await page.wait_for_timeout(500)

            # 경기 — 배너 위치 · 미니존 크기
            await page.evaluate("""() => { document.querySelector('[data-act="homeplay"]').click(); }""")
            await page.wait_for_timeout(2000)
            await page.evaluate("() => { window.hlBannerShow('⚡ 하이라이트 진입', '1회말 0사 1·2루'); }")
            await page.wait_for_timeout(400)
            await shot(page, "6_game_banner")
            report["game"] = await page.evaluate("""() => {
              const r = el => { const b = el.getBoundingClientRect(); return [Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)]; };
              const f = document.getElementById('field'), b = document.getElementById('hlBanner'), z = document.getElementById('zoneMini');
              const fr = f.getBoundingClientRect(), br = b.getBoundingClientRect(), zr = z.getBoundingClientRect();
              return { field: [Math.round(fr.height)], canvas: [W, H], stretch: Math.round(H / fr.height * 1000) / 1000,
                banner: r(b), bannerTopPct: Math.round((br.y - fr.y) / fr.height * 1000) / 10,
                bannerH: Math.round(br.height), bannerBottomPct: Math.round((br.bottom - fr.y) / fr.height * 1000) / 10,
                bannerOverPitcher: (br.bottom - fr.y) / fr.height,
                zone: r(z), zoneW: Math.round(zr.width), zoneH: Math.round(zr.height) };
            }""")
            await page.wait_for_timeout(2400)
            await shot(page, "7_game_play")

            # 뒤로가기 — 리플레이 중
            rep = {}
            await page.evaluate("() => { __G.v45.makeReplay('test'); }")
            await page.wait_for_timeout(250)
            rep["replayOn"] = await page.evaluate("() => __G.v45.backState")
            await page.evaluate("() => { history.back(); }")
            await page.wait_for_timeout(700)
            rep["afterBack"] = await page.evaluate("() => __G.v45.backState")
            await shot(page, "8_back_replay")
            # 모달을 뒤로가기로 닫으면 경기가 다시 이어진다
            await page.evaluate("() => { history.back(); }")
            await page.wait_for_timeout(700)
            rep["afterBack2"] = await page.evaluate("() => __G.v45.backState")
            await shot(page, "9_back_resume")
            report["back"] = rep

            # 끝까지 완주
            fin = await page.evaluate("""() => { __G.auto(false); __G.pause(true);
              let g = 0; while (!__G.state.over && g++ < 90) __G.v36.fast(30);
              const s = __G.state;
              return { over: s.over, inn: s.inning, score: s.score, line: s.line,
                ov: (document.getElementById('ovText') || {}).innerText || '' }; }""")
            await page.wait_for_timeout(600)
            await shot(page, "10_over")
            await page.evaluate("() => { const b = document.getElementById('btnTeams2'); if (b) b.click(); }")
            await page.wait_for_timeout(1600)
            await shot(page, "11_report")
            report["report"] = await page.evaluate(r"""() => { const m = document.querySelector('#modal.show');
              const btns = [...document.querySelectorAll('#mBody button')];
              return { open: !!m, emo: btns.filter(x => /[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]/u.test(x.innerText.replace(/[★☆→←↑↓·•ⓘ]/g, '')))
                  .map(x => x.innerText.replace(/\s+/g, ' ').trim()),
                ic: btns.map(x => !!x.querySelector('svg')).filter(Boolean).length,
                txt: m ? m.innerText.replace(/\s+/g, ' ').slice(0, 120) : '' }; }""")
            await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
            await page.wait_for_timeout(900)
            await shot(page, "12_after")
            report["after"] = await page.evaluate("""() => { const b = document.getElementById('hubBody');
              return { scroll: b.scrollHeight - b.clientHeight, rec: __G.club.rec || '' }; }""")
            report["game_end"] = {k: fin[k] for k in ("over", "inn", "score")}
            report["console"] = errs[:8]
            await b.close()
    finally:
        srv.terminate()
    print(json.dumps(report, ensure_ascii=False, indent=1))


asyncio.run(main())
