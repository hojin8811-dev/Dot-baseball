# -*- coding: utf-8 -*-
"""v83 수입/지출 출처별 집계 — 한 시즌을 실제 경로(seasonQuickMy)로 돌리며
CLUB.funds 변동을 호출 함수별로 합산한다. WINP 로 상위권/하위권을 고정한다."""
import asyncio, json, os
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v83'
URL = 'http://127.0.0.1:8783/?v=%s' % os.environ.get('VER', '83')
WINP = float(os.environ.get('WINP', '0.70'))


async def tap(page, sel, wait=380):
    loc = page.locator(sel).first
    await loc.scroll_into_view_if_needed(timeout=7000)
    await loc.click(timeout=9000)
    await page.wait_for_timeout(wait)


JS = r"""
(winp) => {
  window.__winP = winp;
  if (!window.__qgOrig) window.__qgOrig = quickGame;
  window.quickGame = function (a, h) {
    const r = window.__qgOrig(a, h);
    if (a === MY || h === MY) {
      const win = Math.random() < winp;
      const me = win ? 4 + ((Math.random() * 4) | 0) : (Math.random() * 4) | 0;
      const op = win ? (Math.random() * 3) | 0 : me + 1 + ((Math.random() * 3) | 0);
      return { aw: op, hm: me };
    }
    return r;
  };
  const A = {}; let v = CLUB.funds;
  Object.defineProperty(CLUB, 'funds', { configurable: true,
    get() { return v; },
    set(nv) { const d = +(nv - v).toFixed(1);
      if (d) { const st = (new Error()).stack.split('\n').slice(1, 6); let fn = '?';
        for (const s of st) { const m = s.match(/at (?:[^ ]+ )?\(?https?:\/\/[^ )]*:(\d+):\d+\)?/); if (m && !/evaluate/.test(s)) { fn = (s.trim().split(' ')[1] || s.trim()).replace(/\(.*/, ''); break; } }
        A[fn] = +( (A[fn] || 0) + d ).toFixed(1); }
      v = nv; } });
  let g = 0; const rows = [];
  while (SEASON.d.phase !== 'done' && g++ < 200) { const r = seasonQuickMy(); if (!r) break; }
  return { A: A, funds: CLUB.funds, gp: SEASON.d.gp, rec: { w: SEASON.d.rec[MY].w, l: SEASON.d.rec[MY].l },
    prizes: (SEASON.d.prizes || []).map(x => x.name + '+' + x.fund), fame: CLUB.fame, upkeep: clubUpkeep(), wk: weekOpsInfo().total,
    prev: incomePreview(true) };
}
"""


async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        ctx = await br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR')
        await ctx.route('**/sw.js*', lambda r: r.fulfill(status=200, content_type='application/javascript', body='/*qa*/'))
        page = await ctx.new_page()
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.evaluate("() => { try { localStorage.clear(); localStorage.setItem('kbb5_intro_v1','1'); } catch(e){} }")
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1100)
        await tap(page, '#tsNew', 650)
        for _ in range(4):
            await tap(page, '#introNext', 350)
        for sel, w in [('[data-school="4"]', 220), ('[data-act="next"]', 260), ('[data-act="d16"]', 220),
                       ('[data-act="dp"]', 220), ('[data-act="make"]', 2000)]:
            await tap(page, sel, w)
        await page.evaluate("() => { try { __G.v38.tutClose(true); } catch(e){} }")
        await page.wait_for_timeout(400)
        out = await page.evaluate(JS, WINP)
        print(json.dumps(out, ensure_ascii=False, indent=1))
        await br.close()


asyncio.run(main())
