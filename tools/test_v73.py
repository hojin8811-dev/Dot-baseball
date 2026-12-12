"""v73 검수 — 새 선수 초상화 150종 반영 뒤 로컬/라이브 점검.

① 초상화 500장(p_) + 얼굴 칩 500장(f_)이 전부 로드된다(naturalWidth>0) · 404 0.
② 새로 그린 150종이 실제로 384×384 로 뜨고, 한 구단 25명의 얼굴이 서로 겹치지 않는다.
③ 창단·홈·라커룸·선수 상세·감독실(스카우트) 화면에서 콘솔 오류 0 · HTTP≥400 0.
④ 스크린샷: 홈 / 라커룸 로스터 / 선수 상세 / 스카우트 풀.

usage:
  python3 tools/test_v73.py            # 로컬 (v73 자산)
  python3 tools/test_v73.py --old      # 로컬 + 옛 초상화(before 비교용)
  python3 tools/test_v73.py --live
"""
import asyncio, functools, http.server, json, os, socketserver, sys, threading
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v72'
OLD = '/workspace/work-kbb-v72/gen/old'
LIVE = 'https://hojin8811-dev.github.io/Dot-baseball/?v=73'
BASE = ['']
USE_OLD = '--old' in sys.argv
TAG = 'old' if USE_OLD else ('live' if '--live' in sys.argv else 'local')


class Q(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        rel = path.split('?', 1)[0].lstrip('/')
        if USE_OLD and rel.startswith('assets/players/'):
            cand = os.path.join(OLD, os.path.basename(rel))
            if os.path.exists(cand):
                return cand
        return super().translate_path(path)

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
    await page.wait_for_timeout(400)
    await page.evaluate("() => openCreate()")
    await page.wait_for_timeout(500)
    await page.click('[data-school="4"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="next"]'); await page.wait_for_timeout(250)
    await page.click('[data-act="d16"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="dp"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="make"]'); await page.wait_for_timeout(1800)
    t = await page.evaluate("() => __G.v38 ? __G.v38.tut : null")
    if t and t.get('visible'):
        await page.evaluate("() => __G.v38.tutClose(true)"); await page.wait_for_timeout(300)


async def run(w, h, tag, url=None):
    shots = f'{ROOT}/shots/v73_{tag}'
    os.makedirs(shots, exist_ok=True)
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True)
        page = await ctx.new_page()
        errs, bad = [], []
        page.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        page.on('pageerror', lambda e: errs.append('PAGEERROR ' + str(e)))
        page.on('response', lambda r: bad.append(f'{r.status} {r.url}') if r.status >= 400 else None)
        await page.goto((url or (BASE[0] + '?v=73')), wait_until='load'); await page.wait_for_timeout(1400)
        await page.screenshot(path=f'{shots}/00_intro.png')
        await make_club(page)
        await page.wait_for_timeout(800)
        await page.screenshot(path=f'{shots}/01_hub.png')

        # ① 초상화·칩 1000장 전부 로드
        out['assets'] = await page.evaluate("""async () => {
            const pools = ART_BAT.concat(ART_PIT);
            const urls = [];
            pools.forEach(a => { urls.push([a.p + '.png', 'p']); urls.push([a.f + '.webp', 'f']); });
            const fails = [], sizes = {};
            await Promise.all(urls.map(([u, k]) => new Promise(res => {
              const im = new Image();
              im.onload = () => { const key = k + ':' + im.naturalWidth + 'x' + im.naturalHeight; sizes[key] = (sizes[key] || 0) + 1; res(); };
              im.onerror = () => { fails.push(u); res(); };
              im.src = 'assets/' + u;
            })));
            return { total: urls.length, fails: fails.slice(0, 20), failN: fails.length, sizes: sizes };
        }""")

        # ② 한 구단 25명 얼굴 겹침 0
        out['club'] = await page.evaluate("""() => {
            const bat = CLUB.bat.map(p => p.art), pit = CLUB.pit.map(p => p.art);
            return { bat: bat.length, pit: pit.length, batUnique: new Set(bat).size, pitUnique: new Set(pit).size,
                     names: CLUB.bat.slice(0, 4).map(p => [p.name, p.art]) };
        }""")

        # ③ 라커룸 로스터
        await page.evaluate("() => openRoster()"); await page.wait_for_timeout(700)
        await page.screenshot(path=f'{shots}/02_roster.png')
        await page.evaluate("() => { const r=document.getElementById('lockScroll')||document.querySelector('.lkBody'); if(r) r.scrollTop = 420; }")
        await page.wait_for_timeout(400)
        await page.screenshot(path=f'{shots}/03_roster2.png')

        # ④ 선수 상세(초상화 384)
        out['detail'] = await page.evaluate("""async () => {
            const p = CLUB.bat[1];
            openDetail(p.pid, false); await new Promise(s => setTimeout(s, 700));
            const im = document.querySelector('#modal img');
            return { src: im && im.getAttribute('src'), nat: im ? [im.naturalWidth, im.naturalHeight] : null };
        }""")
        await page.screenshot(path=f'{shots}/04_detail.png')
        await page.evaluate("() => closeModal()"); await page.wait_for_timeout(300)

        # ⑤ 스카우트 풀 (감독실)
        out['scout'] = await page.evaluate("""async () => {
            showHub('office'); await new Promise(s => setTimeout(s, 700));
            const imgs = [...document.querySelectorAll('#hubMain img, .hub img')].slice(0, 30);
            return { n: imgs.length, zero: imgs.filter(i => !i.naturalWidth).length };
        }""")
        await page.screenshot(path=f'{shots}/05_office.png')

        # ⑥ 라인업 (작은 얼굴 칩)
        await page.evaluate("() => openLineup()"); await page.wait_for_timeout(700)
        await page.screenshot(path=f'{shots}/06_lineup.png')

        out['errs'] = errs[:8]
        out['http'] = bad[:8]
        await b.close()
    return out


async def main():
    if '--live' in sys.argv:
        for w, h, tg in [(390, 844, 'live'), (360, 800, 'live360')]:
            r = await run(w, h, tg, LIVE)
            print(f'=== LIVE {w}x{h} ==='); print(json.dumps(r, ensure_ascii=False, indent=1))
            json.dump(r, open(f'{ROOT}/out_v73_{tg}.json', 'w'), ensure_ascii=False, indent=1)
        return
    th = threading.Thread(target=serve, daemon=True); th.start()
    await asyncio.sleep(0.5)
    for w, h, tg in [(390, 844, TAG), (360, 800, TAG + '360')]:
        r = await run(w, h, tg)
        print(f'=== {w}x{h} ({tg}) ==='); print(json.dumps(r, ensure_ascii=False, indent=1))
        json.dump(r, open(f'{ROOT}/out_v73_{tg}.json', 'w'), ensure_ascii=False, indent=1)


asyncio.run(main())
