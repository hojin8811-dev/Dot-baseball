"""v73b — 키링 v72/73 리포트 2건 재현·검증
  ① 경기 중 '경기 종료 — 0:0' 잔상  ② 오늘의 마운드 마지막 투수 카드가 하단 버튼 바에 가림
usage: python3 tools/repro_v73b.py [--tag before|after] [--ver 73b]
"""
import asyncio, functools, http.server, json, os, socketserver, sys, threading
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v73b'
BASE = ['']
TAG = 'before'
VER = '73b'
if '--tag' in sys.argv:
    TAG = sys.argv[sys.argv.index('--tag') + 1]
if '--ver' in sys.argv:
    VER = sys.argv[sys.argv.index('--ver') + 1]
SHOTS = f'{ROOT}/shots/v73b_{TAG}'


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


async def run(w, h):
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
        bad = []
        page.on('response', lambda r: bad.append(f'{r.status} {r.url[-60:]}') if r.status >= 400 else None)
        await page.goto(BASE[0] + f'?v={VER}', wait_until='load'); await page.wait_for_timeout(1300)
        await make_club(page)
        await page.wait_for_timeout(700)

        # ── ② 오늘의 마운드 — 마지막 카드 가림
        await page.evaluate("() => { try { showHub('dash'); } catch(e){} }")
        await page.wait_for_timeout(400)
        await page.evaluate("() => { const b=document.querySelector('[data-act=\"homeplay\"]'); if(b) b.click(); }")
        await page.wait_for_timeout(700)
        modal = await page.evaluate("() => { const m=document.getElementById('modal'); return m && m.classList.contains('show'); }")
        if not modal:
            await page.evaluate("() => { try { openMound('season'); } catch(e){} }")
            await page.wait_for_timeout(600)
        mb = await page.evaluate("""() => {
            const b=document.getElementById('mBody'); if(!b) return null;
            b.scrollTop = b.scrollHeight;
            return {title: document.getElementById('mTitle').textContent, sh: b.scrollHeight, ch: b.clientHeight, st: b.scrollTop};
        }""")
        await page.wait_for_timeout(250)
        res['mound'] = await page.evaluate("""() => {
            const rows=[...document.querySelectorAll('#mBody .mndRow')];
            const foot=document.querySelector('#mBody .mndFoot')||document.getElementById('mFoot');
            if(!rows.length||!foot) return {rows:rows.length, foot:!!foot};
            const last=rows[rows.length-1], lr=last.getBoundingClientRect(), fr=foot.getBoundingClientRect();
            const btns=[...last.querySelectorAll('button')];
            const btnBoxes=btns.map(x=>x.getBoundingClientRect());
            const cover=btnBoxes.map(r=>{
                const x=Math.round(r.left+r.width/2), y=Math.round(r.top+r.height/2);
                const t=document.elementFromPoint(x,y);
                return t? (t.className||t.id||t.tagName):null;
            });
            const b=document.getElementById('mBody');
            return {rows:rows.length, lastName:(last.querySelector('.w b')||{}).textContent,
                    lastTop:Math.round(lr.top), lastBottom:Math.round(lr.bottom), lastH:Math.round(lr.height),
                    footTop:Math.round(fr.top), footBottom:Math.round(fr.bottom), footH:Math.round(fr.height),
                    overlap:Math.round(lr.bottom-fr.top), btnCovered:cover,
                    bodyScroll:{st:Math.round(b.scrollTop),sh:b.scrollHeight,ch:b.clientHeight},
                    atBottom: b.scrollTop + b.clientHeight >= b.scrollHeight - 2,
                    innerH: window.innerHeight};
        }""")
        await page.screenshot(path=f'{SHOTS}/{w}x{h}_b2_mound.png')

        # ── ① 경기 시작 후 '경기 종료 — 0:0' 잔상
        await page.evaluate("() => { const b=document.querySelector('[data-mgo]'); if(b) b.click(); }")
        await page.wait_for_timeout(1500)
        res['start'] = await page.evaluate("""() => {
            const scan=()=>{
              const out=[];
              const walk=(el)=>{ for(const n of el.children){ if(n.id==='overlay'||n.id==='modal') { } walk(n); } };
              for(const el of document.querySelectorAll('#app *')){
                if(el.children.length) continue;
                const t=(el.textContent||'').trim();
                if(!t) continue;
                if(!/경기 종료|0 *: *0|0:0/.test(t)) continue;
                const cs=getComputedStyle(el), r=el.getBoundingClientRect();
                let o=cs.opacity, vis=cs.visibility, disp=cs.display;
                for(let p=el; p; p=p.parentElement){ const c=getComputedStyle(p); o=Math.min(+o, +c.opacity); if(c.display==='none') {disp='none';} if(c.visibility==='hidden'){vis='hidden';} }
                out.push({id:el.id||null, cls:(el.className||'').toString().slice(0,40), tag:el.tagName, text:t.slice(0,40),
                          rect:[Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)],
                          opacity:+o, vis, disp, z:cs.zIndex});
              }
              return out;
            };
            const ov=document.getElementById('overlay');
            return {hits:scan(), overlayHidden:ov.classList.contains('hidden'), ovStyle:{op:getComputedStyle(ov).opacity, pe:getComputedStyle(ov).pointerEvents, z:getComputedStyle(ov).zIndex},
                    title:document.getElementById('ovTitle').textContent, score:document.getElementById('ovScore').textContent,
                    innings:document.getElementById('inningTxt').textContent, over:(__G.st||{}).over, started:(__G.st||{}).started};
        }""")
        await page.screenshot(path=f'{SHOTS}/{w}x{h}_b1_start.png')

        # 1회말까지 진행(×4)
        try:
            await page.click('[data-rate="4"]')
        except Exception:
            pass
        for i in range(60):
            st = await page.evaluate("() => ({i:document.getElementById('inningTxt').textContent, over:(__G.st||{}).over})")
            if '1회말' in st['i'] or st['over']:
                break
            await page.wait_for_timeout(1000)
        await page.wait_for_timeout(1200)
        res['first_inning'] = await page.evaluate("""() => {
            const ov=document.getElementById('overlay');
            const vis=el=>{ let o=1; for(let p=el;p;p=p.parentElement){const c=getComputedStyle(p); o=Math.min(o,+c.opacity); if(c.display==='none'||c.visibility==='hidden') o=0;} return o; };
            const hits=[];
            for(const el of document.querySelectorAll('#app *')){
                const t=(el.textContent||'').trim();
                if(!t || !/경기 종료|0 *: *0/.test(t)) continue;
                const r=el.getBoundingClientRect();
                if(r.width<1||r.height<1) continue;
                if(vis(el)<=.02) continue;
                hits.push({tag:el.tagName, id:el.id||null, cls:(el.className||'').toString().slice(0,40), text:t.slice(0,40), rect:[Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]});
            }
            return {inning:document.getElementById('inningTxt').textContent, visibleHits:hits,
                    overlayHidden:ov.classList.contains('hidden'),
                    scoreA:document.getElementById('scoreAway').textContent, scoreH:document.getElementById('scoreHome').textContent};
        }""")
        await page.screenshot(path=f'{SHOTS}/{w}x{h}_b1_first_inning.png')

        res['consoleErrors'] = errs[:10]
        res['httpBad'] = bad[:10]
        await b.close()
    return res


async def main():
    t = threading.Thread(target=serve, daemon=True); t.start()
    await asyncio.sleep(0.4)
    out = {}
    for (w, h) in [(390, 844), (390, 680)]:
        out[f'{w}x{h}'] = await run(w, h)
    print(json.dumps(out, ensure_ascii=False, indent=1))


asyncio.run(main())
