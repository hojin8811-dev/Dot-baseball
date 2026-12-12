"""v72 보조 검수 — 홈 인사 카드(포즈 1) / 무대 동작 전환 스샷 / 전환 애니메이션 클래스."""
import asyncio, json, os, threading, functools, http.server, socketserver
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v72'
BASE = ['http://127.0.0.1:%d/' % 0]
PORT = 0


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    handler = functools.partial(Q, directory=ROOT)
    httpd = socketserver.ThreadingTCPServer(('127.0.0.1', 0), handler)
    httpd.daemon_threads = True
    BASE[0] = 'http://127.0.0.1:%d/' % httpd.server_address[1]
    httpd.serve_forever()


async def make_club(page):
    await page.evaluate("() => { try { document.getElementById('introSkip').click(); } catch(e){} }")
    await page.wait_for_timeout(350)
    await page.evaluate("() => openCreate()")
    await page.wait_for_timeout(450)
    await page.click('[data-school="4"]'); await page.wait_for_timeout(180)
    await page.click('[data-act="next"]'); await page.wait_for_timeout(220)
    await page.click('[data-act="d16"]'); await page.wait_for_timeout(180)
    await page.click('[data-act="dp"]'); await page.wait_for_timeout(180)
    await page.click('[data-act="make"]'); await page.wait_for_timeout(1700)
    t = await page.evaluate("() => __G.v38 ? __G.v38.tut : null")
    if t and t.get('visible'):
        await page.evaluate("() => __G.v38.tutClose(true)"); await page.wait_for_timeout(250)


async def main():
    th = threading.Thread(target=serve, daemon=True); th.start()
    await asyncio.sleep(0.6)
    shots = f'{ROOT}/shots/v72_extra'
    os.makedirs(shots, exist_ok=True)
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True)
        page = await ctx.new_page()
        errs = []
        page.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        page.on('pageerror', lambda e: errs.append('PAGEERROR ' + str(e)))
        await page.goto(BASE[0] + '?v=72', wait_until='load'); await page.wait_for_timeout(1100)
        await make_club(page)

        # 브리핑 쪽지를 접으면 홈 인사 카드가 뜬다
        await page.evaluate("() => { mgrBriefDismiss(true, false); renderHub(); }")
        await page.wait_for_timeout(700)
        out['hello'] = await page.evaluate("""() => { const c=document.querySelector('.vhMgrHello'); if(!c) return null;
            const i=c.querySelector('img');
            return {src:i.getAttribute('src'), nat:i.naturalWidth,
                    box:[Math.round(i.getBoundingClientRect().width),Math.round(i.getBoundingClientRect().height)]}; }""")
        await page.screenshot(path=f'{shots}/01_home_hello.png')
        if out['hello']:
            await page.click('.vhMgrHello'); await page.wait_for_timeout(600)
            out['stageStart'] = await page.evaluate("""() => { const a=document.getElementById('msArt');
                return {src:a.getAttribute('src'), pose:a.dataset.pose|0, cls:a.className, nat:a.naturalWidth}; }""")
            await page.screenshot(path=f'{shots}/02_stage_p1.png')
            # 대사 4칸 넘겨 포즈 2(응원)까지
            seq = []
            for k in range(4):
                await page.click('[data-msact="next"]'); await page.wait_for_timeout(420)
                st = await page.evaluate("""() => { const a=document.getElementById('msArt');
                    return {pose:a.dataset.pose|0, src:a.getAttribute('src'), nat:a.naturalWidth,
                            swp:a.classList.contains('swp'), op:getComputedStyle(a).opacity}; }""")
                seq.append(st)
                await page.screenshot(path=f'{shots}/03_stage_step{k+1}.png')
            out['steps'] = seq
            # 포즈 2 가 한 번이라도 나오면 그 순간을 크게 한 장 더
            await page.click('#msX'); await page.wait_for_timeout(300)
        out['errs'] = errs[:6]
        await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))


asyncio.run(main())
