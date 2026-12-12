"""v73 버그 5건 재현/검증 — 각 장면을 캡처하고 겹침·넘침을 수치로 남긴다.

usage: python3 tools/repro_v73.py [--tag before|after]
"""
import asyncio, functools, http.server, json, os, socketserver, sys, threading
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v72'
BASE = ['']
TAG = 'after'
if '--tag' in sys.argv:
    TAG = sys.argv[sys.argv.index('--tag') + 1]
SHOTS = f'{ROOT}/shots/bug_{TAG}'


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


async def rect(page, sel):
    return await page.evaluate("""(sel) => { const e = document.querySelector(sel); if (!e) return null;
        const r = e.getBoundingClientRect();
        return { t: Math.round(r.top), b: Math.round(r.bottom), l: Math.round(r.left), r: Math.round(r.right),
                 w: Math.round(r.width), h: Math.round(r.height) }; }""", sel)


async def run(w, h, tag):
    os.makedirs(SHOTS, exist_ok=True)
    res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True)
        page = await ctx.new_page()
        errs = []
        page.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        page.on('pageerror', lambda e: errs.append('PAGEERROR ' + str(e)))
        await page.goto(BASE[0] + '?v=73', wait_until='load'); await page.wait_for_timeout(1300)
        await make_club(page)
        await page.wait_for_timeout(700)

        # ── ① 매니저 무대 위 토스트 — 금 안내
        res['b1'] = await page.evaluate("""async () => {
            mgrStageOpen('sp_01', {}); await new Promise(s => setTimeout(s, 400));
            const btns = [...document.querySelectorAll('#mgrStage [data-msact]')].map(b => b.textContent.trim());
            const btn = [...document.querySelectorAll('#mgrStage [data-msact]')].pop();
            if (btn) btn.click();
            await new Promise(s => setTimeout(s, 300));
            const t = document.getElementById('toast'), st = document.getElementById('mgrStage');
            const tr = t.getBoundingClientRect(), sr = st.getBoundingClientRect();
            const cx = Math.round(tr.left + tr.width / 2), cy = Math.round(tr.top + tr.height / 2);
            const top = document.elementFromPoint(cx, cy);
            return { btns: btns, toastText: (t.textContent || '').trim(), toastShown: getComputedStyle(t).opacity,
                     toastZ: getComputedStyle(t).zIndex, stageZ: getComputedStyle(st).zIndex,
                     stageVisible: !st.classList.contains('hidden'), rect: [Math.round(tr.top), Math.round(tr.height)],
                     topEl: top ? (top.id || top.className || top.tagName) : null };
        }""")
        await page.screenshot(path=f'{SHOTS}/{tag}_b1_toast_stage.png')
        await page.evaluate("() => { try { mgrStageClose(); } catch(e){} }"); await page.wait_for_timeout(300)

        # ── ② 끝내기 승리 → 결과서 (컷인 겹침)
        res['b2'] = await page.evaluate("""async () => {
            try { closeModal(); } catch(e){}
            const opp = (groupKeys(myGroupIdx()).filter(k => k !== MY)[0]);
            __G.start(MY, opp);
            await new Promise(s => setTimeout(s, 500));
            st.started = true; st.over = false;
            st.home = MY; st.away = opp; st.my = MY;
            st.score[MY] = 3; st.score[opp] = 2;
            st.inning = 9; st.half = 'bot';
            finishGame('끝내기');
            await new Promise(s => setTimeout(s, 260));
            const bc = document.getElementById('bigCut'), ov = document.getElementById('overlay');
            const bcr = bc.getBoundingClientRect();
            const mid = { x: Math.round(bcr.left + bcr.width / 2), y: Math.round(Math.min(bcr.bottom - 10, bcr.top + 90)) };
            const topDuring = document.elementFromPoint(mid.x, mid.y);
            const during = { cut: !bc.classList.contains('hidden') && bc.classList.contains('show'),
                             overlayOpen: !ov.classList.contains('hidden'), top: topDuring ? (topDuring.id || topDuring.className) : null };
            await new Promise(s => setTimeout(s, 2100));
            const cutAfter = !bc.classList.contains('hidden');
            const ovAfter = !ov.classList.contains('hidden');
            const col = document.elementFromPoint(mid.x, mid.y);
            const ttl = document.getElementById('ovTitle').getBoundingClientRect();
            const topTitle = document.elementFromPoint(Math.round(ttl.left + 30), Math.round(ttl.top + ttl.height / 2));
            return { during, cutStillShown: cutAfter, overlayOpen: ovAfter,
                     afterTop: col ? (col.id || col.className) : null,
                     titleTop: topTitle ? (topTitle.id || topTitle.className) : null,
                     title: document.getElementById('ovTitle').textContent };
        }""")
        await page.screenshot(path=f'{SHOTS}/{tag}_b2_result.png')
        res['b2']['titleRect'] = await rect(page, '#ovTitle')

        # ── ③ 경기 1회 진행 후 홈 '진행 현황' 카드
        await page.evaluate("() => { try { closeModal(); } catch(e){} }")
        await page.evaluate("""async () => {
            try { closeModal(); } catch(e){}
            try { if (st.over) { } } catch(e){}
            document.getElementById('overlay').classList.add('hidden');
            showHub('dash'); await new Promise(s => setTimeout(s, 500));
        }""")
        await page.wait_for_timeout(600)
        await page.screenshot(path=f'{SHOTS}/{tag}_b3_home.png')
        res['b3'] = await page.evaluate("""() => {
            const hero = document.querySelector('.vhHero'), inr = document.querySelector('.vhHeroIn');
            const nx = document.querySelector('.vhNext'), k = document.querySelector('.vhNext .k'), vs = document.querySelector('.vhNext b');
            const stats = document.querySelector('.vhStats');
            const R = e => { if (!e) return null; const r = e.getBoundingClientRect();
              return { t: Math.round(r.top), b: Math.round(r.bottom), w: Math.round(r.width), h: Math.round(r.height) }; };
            const kr = R(k), vr = R(vs), hr = R(hero), sir = R(stats), nr = R(nx);
            return { hero: hr, inner: R(inr), next: nr, k: kr, vs: vr, stats: sir,
                     kOverVs: !!(kr && vr && kr.b > vr.t - 2 && kr.t < vr.b),
                     statsClipped: !!(sir && hr && sir.b > hr.b + 1),
                     heroScroll: hero ? [hero.scrollHeight, hero.clientHeight] : null,
                     kText: k ? k.textContent : '', rows: [document.querySelectorAll('.vhNext').length] };
        }""")

        # ── ④ 매니저 교체 모달 문구 반복
        res['b4'] = await page.evaluate("""async () => {
            const d = openMgrModal(); await new Promise(s => setTimeout(s, 500));
            const line = d.line;
            const txt = document.querySelector('#modal .mBody') ? document.querySelector('#modal .mBody').innerText : document.body.innerText;
            const reps = txt.split(line).length - 1;
            return { line: line, repeats: reps, hasToday: reps > 0,
                     eff: d.effect, effReps: txt.split(d.effect).length - 1 };
        }""")
        await page.screenshot(path=f'{SHOTS}/{tag}_b4_mgr.png')
        await page.evaluate("() => closeModal()"); await page.wait_for_timeout(200)

        # ── ⑤a 라이벌 더비 배너 vs 투수 카드 탭줄
        res['b5a'] = await page.evaluate("""async () => {
            const opp = (groupKeys(myGroupIdx()).filter(k => k !== MY)[0]);
            __G.start(MY, opp);
            await new Promise(s => setTimeout(s, 500));
            st.started = true; st.v26 = { rival: opp, why: '권역 라이벌' };
            derbyPaint();
            await new Promise(s => setTimeout(s, 350));
            const db = document.getElementById('derbyBar'), pit = document.getElementById('cardPit');
            const tabs = pit ? pit.querySelector('.mcTabs') : null;
            const R = e => { if (!e) return null; const r = e.getBoundingClientRect();
              return { t: Math.round(r.top), b: Math.round(r.bottom), l: Math.round(r.left), r: Math.round(r.right) }; };
            const dr = R(db), tr = R(tabs);
            return { derby: dr, tabs: tr, on: !db.classList.contains('hidden'),
                     overlap: !!(dr && tr && dr.b > tr.t && dr.t < tr.b) };
        }""")
        await page.screenshot(path=f'{SHOTS}/{tag}_b5a_derby.png')

        # ── ⑤b 시즌 탭 최근 결과 칩
        await page.evaluate("""async () => { try { document.getElementById('overlay').classList.add('hidden'); } catch(e){}
            try { st.started = false; } catch(e){}
            showHub('season'); await new Promise(s => setTimeout(s, 700)); }""")
        await page.wait_for_timeout(600)
        await page.screenshot(path=f'{SHOTS}/{tag}_b5b_season.png')
        res['b5b'] = await page.evaluate("""() => {
            const out = [];
            document.querySelectorAll('#hubMain .snForm, #hubMain .formChip, #hubMain .snRes, #hubMain [class*="form"]').forEach(e => {
                const r = e.getBoundingClientRect(); const pr = e.parentElement.getBoundingClientRect();
                out.push({ cls: e.className, t: Math.round(r.top), b: Math.round(r.bottom),
                           pT: Math.round(pr.top), clip: r.top < pr.top - 1,
                           txt: (e.innerText || '').replace(/\\s+/g, ' ').slice(0, 40) });
            });
            return out.slice(0, 12);
        }""")

        res['errs'] = errs[:6]
        await b.close()
    return res


async def main():
    th = threading.Thread(target=serve, daemon=True); th.start()
    await asyncio.sleep(0.5)
    for w, h, tg in [(390, 844, TAG), (360, 800, TAG + '360')]:
        r = await run(w, h, tg)
        print(f'=== {w}x{h} {tg} ==='); print(json.dumps(r, ensure_ascii=False, indent=1))
        json.dump(r, open(f'{ROOT}/out_bug_{tg}.json', 'w'), ensure_ascii=False, indent=1)


asyncio.run(main())
