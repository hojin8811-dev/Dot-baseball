"""v49 — 별 분포 튜닝용 원자료 수집(dump).

여러 시드의 신입생 스카우트 풀(lv1~3)과 교내 입부 풀을 모아
pot · ovr · hiddenPot 원자료를 JSON으로 남긴다.
"""
import asyncio, json, os, subprocess, sys
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PORT = 8832
OUT = os.path.join(ROOT, "tmp", "v49_star_raw.json")


async def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    await asyncio.sleep(1)
    target = f"http://127.0.0.1:{PORT}/index.html?v=49probe"
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ctx = await b.new_context(viewport={"width": 390, "height": 844})
            page = await ctx.new_page()
            await page.goto(target, wait_until="networkidle")
            await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
            try:
                if await page.locator("#intro").is_visible():
                    await page.click("#introSkip")
            except Exception:
                pass
            await page.wait_for_timeout(400)
            await page.click('[data-school="4"]')
            await page.click('[data-act="next"]')
            await page.wait_for_timeout(200)
            await page.click('[data-act="d16"]')
            await page.click('[data-act="dp"]')
            await page.click('[data-act="make"]')
            await page.wait_for_timeout(1200)
            await page.evaluate("() => { try { __G.v38.tutClose(true); } catch (e) {} }")
            raw = await page.evaluate("""() => {
              const pick = p => ({ ovr: p.ovr, pot: p.pot, hid: p.hiddenPot });
              const out = { draft: [], admit: [], roster: [] };
              const base = CLUB.created;
              for (let i = 0; i < 24; i++) {
                CLUB.created = base + i * 977;
                [1, 2, 3].forEach(lv => out.draft.push({ lv, ps: genDraftPool(lv).map(pick) }));
              }
              CLUB.created = base;
              for (let i = 0; i < 40; i++) out.admit.push({ seed: i, ps: admitPool('tune' + i).map(pick) });
              out.roster = CLUB.bat.concat(CLUB.pit).map(pick);
              return out;
            }""")
            json.dump(raw, open(OUT, "w"), ensure_ascii=False)
            print("draft pools", len(raw["draft"]), "admit pools", len(raw["admit"]), "roster", len(raw["roster"]))
            await ctx.close()
            await b.close()
    finally:
        srv.terminate()


asyncio.run(main())
