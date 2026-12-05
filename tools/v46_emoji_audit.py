"""v46 — 화면에 실제로 그려지는 컬러 이모지 전수 조사(390×844).
홈·라커룸·시즌·운영·훈련장·경기 헤더·경기 종료·매니저 보고·미션·코치 센터를 돌며
'보이는 텍스트'에 남은 이모지를 (화면, 요소, 문구)로 모은다. ★☆ 같은 글자 기호는 제외.

PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright LD_LIBRARY_PATH=/workspace/.libs \
python3 tools/v46_emoji_audit.py [844|680]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8875
PHONE = len(sys.argv) > 1 and "680" in sys.argv[1]
VW, VH = 390, 680 if PHONE else 844

SCAN = r"""() => {
  const EMO = /[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}\u{FE0F}\u{1F1E6}-\u{1F1FF}]/u;
  const KEEP = /[★☆→←↑↓·•ⓘ▲▼]/g;
  const out = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
  let n;
  while ((n = walker.nextNode())) {
    const t = n.nodeValue || '';
    if (!EMO.test(t.replace(KEEP, ''))) continue;
    const el = n.parentElement;
    if (!el || !el.getClientRects().length) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const id = el.closest('[id]') ? el.closest('[id]').id : '';
    const cls = (el.className || '').toString().slice(0, 40);
    out.push({ sel: (el.tagName.toLowerCase()) + (id ? '#' + id : '') + (cls ? '.' + cls.split(' ')[0] : ''),
      txt: t.replace(/\s+/g, ' ').trim().slice(0, 60), id: id });
  }
  /* 캔버스 밖 UI 속성(aria-label·title)도 본다 */
  [...document.querySelectorAll('[aria-label],[title]')].forEach(el => {
    if (!el.getClientRects().length) return;
    ['aria-label', 'title'].forEach(a => {
      const v = el.getAttribute(a) || '';
      if (EMO.test(v.replace(KEEP, ''))) out.push({ sel: el.tagName.toLowerCase() + '[' + a + ']', txt: v.slice(0, 60), id: el.id || '' });
    });
  });
  return out;
}"""


async def scan(page, tag, acc):
    res = await page.evaluate(SCAN)
    for r in res:
        r["screen"] = tag
    acc.extend(res)
    return res


async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    errs, acc = [], []
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
            ctx = await b.new_context(viewport={"width": VW, "height": VH}, device_scale_factor=2)
            page = await ctx.new_page()
            page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
            page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            await page.goto(f"http://127.0.0.1:{PORT}/index.html?v=46", wait_until="networkidle")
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
            await page.click('[data-act="make"]'); await page.wait_for_timeout(1400)
            await page.evaluate("() => { try { __G.v38.tutClose(true); } catch (e) {} try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
            await page.wait_for_timeout(800)
            for tab, tag in [("dash", "home"), ("locker", "locker"), ("season", "season"), ("ops", "ops")]:
                await page.evaluate(f"() => __G.hubTab('{tab}')")
                await page.wait_for_timeout(500)
                await scan(page, tag, acc)
            # 코치 초빙 센터 · 미션 모달
            try:
                await page.evaluate("() => { try { __G.v43 && __G.v43.open && __G.v43.open(); } catch (e) {} }")
                await page.wait_for_timeout(400)
                await scan(page, "office", acc)
                await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
            except Exception:
                pass
            try:
                await page.evaluate("() => { try { __G.v42.openMissions(); } catch (e) {} }")
                await page.wait_for_timeout(400)
                await scan(page, "missions", acc)
                await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
            except Exception:
                pass
            # 훈련장
            await page.evaluate("() => { try { __G.openTrain(); } catch (e) {} }")
            await page.wait_for_timeout(1200)
            await scan(page, "train", acc)
            await page.evaluate("() => { try { __G.closeTrain(); } catch (e) {} }")
            await page.wait_for_timeout(400)
            # 경기
            await page.evaluate("() => { const b = document.querySelector('[data-act=\"homeplay\"]'); if (b) b.click(); }")
            await page.wait_for_timeout(2400)
            await scan(page, "match", acc)
            await page.evaluate("() => { try { __G.v45.showBanner(); } catch (e) {} }")
            await page.wait_for_timeout(400)
            await scan(page, "match_banner", acc)
            # 빠른 종료 — 관리자 스킵이 없으면 시즌 빠른 시뮬
            finished = await page.evaluate("""() => {
              try { if (typeof adminSkipNow === 'function') { adminSkipNow(); return 'skip'; } } catch (e) {}
              return 'none';
            }""")
            await page.wait_for_timeout(2600)
            await scan(page, "end_overlay", acc)
            await page.evaluate("() => { const b = document.getElementById('btnTeams2'); if (b) b.click(); }")
            await page.wait_for_timeout(1400)
            await scan(page, "report", acc)
            print("FINISH", finished)
            print(json.dumps({"n": len(acc), "items": acc, "console": errs[:5]}, ensure_ascii=False, indent=1))
            await b.close()
    finally:
        srv.terminate()


asyncio.run(main())
