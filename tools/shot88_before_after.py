# -*- coding: utf-8 -*-
"""v88 증거 — 경기장 상단(스코어 카드 · 필드 위 배지) Before/After 컷.
ROOT/OUT 로 대상 폴더를 바꿔 v87 · v88 에 같은 state 로 같은 화면을 찍는다.
"""
import asyncio, json, os
from playwright.async_api import async_playwright

ROOT = os.environ.get('ROOT', '/workspace/work-kbb-v88')
OUT = os.environ.get('OUT', ROOT + '/shots')
PRE = os.environ.get('PRE', 'v88')
URL = os.environ.get('URL', 'http://127.0.0.1:8787/?v=88')
W = int(os.environ.get('VW', '390')); H = int(os.environ.get('VH', '844'))
TAG = '%dx%d' % (W, H)
STATE = os.environ.get('STATE', '/workspace/work-kbb-v88/evidence/v88_stateA_%s.json' % TAG)


async def tap(page, sel, wait=400):
    await page.locator(sel).first.scroll_into_view_if_needed(timeout=8000)
    await page.locator(sel).first.click(timeout=8000)
    await page.wait_for_timeout(wait)


async def calm(page, budget=40):
    """컷인·배너·리플레이·웨이브컷이 없는 순간까지."""
    for _ in range(budget):
        s = await page.evaluate("""() => {
          const hid = id => { const e = document.getElementById(id); return !e || e.classList.contains('hidden') || getComputedStyle(e).display === 'none'; };
          const fb = document.getElementById('fxbanner');
          const bc = document.getElementById('bigCut');
          const rep = document.getElementById('replay');
          const op = e => e ? +getComputedStyle(e).opacity : 0;
          return { fb: !fb || (!fb.classList.contains('show') && op(fb) < 0.05),
                   bc: !bc || (bc.classList.contains('hidden') || op(bc) < 0.05),
                   rep: !rep || getComputedStyle(rep).display === 'none', wcut: hid('wcut'),
                   cheer: hid('cheerCut'), vf: !document.getElementById('venueFlash').classList.contains('on'),
                   mgr: !document.getElementById('mgrRep').classList.contains('show') }; }""")
        if all(s.values()):
            return True
        await page.wait_for_timeout(120)
    return False


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader'])
        ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                  storage_state=STATE if os.path.exists(STATE) else None,
                                  user_agent='Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Mobile Safari/537.36')
        page = await ctx.new_page()
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.wait_for_timeout(1500)
        if await page.locator('#tsContinue').is_visible():
            await tap(page, '#tsContinue', 1100)
        await page.evaluate("() => { try { adminSet(false, true); } catch(e){} }")
        await page.evaluate("() => { try { closeModal(); } catch(e){} }")
        await tap(page, '#hubTabs button[data-tab="dash"]', 600)
        await page.evaluate("() => { try { hlUserSet(true); } catch(e){} }")
        if await page.locator('[data-act="homeplay"]').count():
            await tap(page, '[data-act="homeplay"]', 800)
        else:
            await tap(page, '#hubTabs button[data-tab="season"]', 500)
            await tap(page, '[data-act="szplay"]', 800)
        if await page.locator('[data-mgo]').count():
            await tap(page, '[data-mgo]', 500)
        # 빠른 진행 카드가 뜬 순간
        for _ in range(200):
            if await page.evaluate("() => { const e = document.getElementById('hlFast'); return e && !e.classList.contains('hidden') && getComputedStyle(e).display !== 'none'; }"):
                break
            for sel in ('#wcOpts button', '#wcGo', '#caPass', '#cuSwing', '#boothTap'):
                try:
                    if await page.locator(sel).count() and await page.locator(sel).first.is_visible():
                        await page.locator(sel).first.click(timeout=600)
                        break
                except Exception:
                    pass
            await page.wait_for_timeout(90)
        try:
            await page.locator('#btnPause2').click(timeout=2500)   # 일시정지 → 새 컷인이 안 뜬다
        except Exception:
            pass
        okc = await calm(page, 220)
        print('calm', okc)
        fw = await page.evaluate("() => { const r = document.getElementById('fieldWrap').getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height }; }")
        await page.screenshot(path='%s/%s-fieldtop-%s.png' % (OUT, PRE, TAG),
                              clip={'x': 0, 'y': fw['y'], 'width': W, 'height': 130})
        await page.screenshot(path='%s/%s-top-%s.png' % (OUT, PRE, TAG))
        try:
            await page.locator('#board').screenshot(path='%s/%s-board-%s.png' % (OUT, PRE, TAG))
        except Exception as e:
            print('board shot fail', e)
        print('OK', PRE, TAG)
        await ctx.close(); await b.close()

asyncio.run(main())
