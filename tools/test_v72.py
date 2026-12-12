"""v72 검수 — 매니저 동작 3종.

① 12명 전원이 `_full`(기본) · `_p2`(응원) · `_p3`(분석) 세 장을 갖고, 36장 전부 실제로 로드된다.
② `#mgrStage` 에서 [다른 한마디]로 대사를 넘길 때 대사 성격에 따라 동작이 1→2→3 으로 바뀐다
   (경기 보고=승리 2 / 그 외 3, 상대 전력·작전 3, 첫 인사 1, 응원 한마디 2·3·1).
③ 홈 브리핑 쪽지·브리핑 모달 = 3, 경기 후 보고 바·보고 모달 = 승리 2 / 패배 3, 경기 중 제보 = 작전 2 / 위기 3.
④ 390×844 · 360×800 두 뷰포트에서 콘솔 0 · HTTP≥400 0 · 무대 그림 넘침 0.

usage:
  LD_LIBRARY_PATH=/workspace/.libs python3 tools/test_v72.py [--live]
"""
import asyncio, json, os, sys, threading, functools, http.server, socketserver
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v72'
PORT = 0
BASE = ['']
LIVE = 'https://hojin8811-dev.github.io/Dot-baseball/?v=72'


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
    await page.evaluate("() => { try { openCreate(); } catch(e) { window.__cerr = e.message; } }")
    await page.wait_for_timeout(500)
    await page.click('[data-school="4"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="next"]'); await page.wait_for_timeout(250)
    await page.click('[data-act="d16"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="dp"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="make"]'); await page.wait_for_timeout(1800)
    t = await page.evaluate("() => __G.v38 ? __G.v38.tut : null")
    if t and t.get('visible'):
        await page.evaluate("() => __G.v38.tutClose(true)"); await page.wait_for_timeout(300)


async def walk_stage(page, shots, tag):
    """stage 를 열고 모든 대사를 한 칸씩 넘기며 동작(src/pose) 변화를 기록한다."""
    await page.evaluate("() => mgrStageOpen(CLUB.mgr, {brief:true})")
    await page.wait_for_timeout(500)
    n = await page.evaluate("() => { const d=mgrDef(CLUB.mgr); return mgrStageScript(d,'talk',null,true).length; }")
    seq = []
    for i in range(n):
        st = await page.evaluate("""() => { const a=document.getElementById('msArt');
            return { src:a.getAttribute('src'), pose:a.dataset.pose|0, nat:a.naturalWidth,
                     kick:document.getElementById('msKick').textContent,
                     line:document.getElementById('msBubT').textContent.slice(0,26),
                     w:Math.round(a.getBoundingClientRect().width), h:Math.round(a.getBoundingClientRect().height),
                     bodyH:Math.round(document.getElementById('mgrStage').querySelector('.msBody').getBoundingClientRect().height) }; }""")
        seq.append(st)
        if i < 4:
            await page.screenshot(path=f'{shots}/{tag}_pose{i+1}.png')
        await page.click('[data-msact="next"]'); await page.wait_for_timeout(320)
    poses = [s['pose'] for s in seq]
    return {'n': n, 'poses': poses, 'distinct': sorted(set(poses)), 'steps': seq}


async def run(w, h, tag, url=None):
    shots = f'/workspace/work-kbb-v72/shots/v72_{tag}'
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
        await page.goto((url or (BASE[0] + '?v=72')), wait_until='load'); await page.wait_for_timeout(1200)
        await make_club(page)
        await page.wait_for_timeout(700)
        await page.screenshot(path=f'{shots}/01_hub.png')

        # ① 36장 전부 로드
        out['arts'] = await page.evaluate("""async () => { const ids=['seoyeon','chaerin'].concat([...Array(10)].map((_,i)=>'sp'+(i+1)));
            const r={}; for (const id of ids){ const d=mgrDef(id); const row={};
              for (const p of [1,2,3]){ const u=mgrPoseUrl(d,p);
                row[p]=await new Promise(res=>{ const im=new Image(); im.onload=()=>res([im.naturalWidth,im.naturalHeight]);
                  im.onerror=()=>res([0,0]); im.src=u; }); } r[id]=row; } return r; }""")

        # ② 홈 브리핑 쪽지 = 포즈 3
        out['briefNote'] = await page.evaluate("""() => { const e=document.querySelector('.vhBrief img');
            return e ? {src:e.getAttribute('src'), nat:e.naturalWidth} : null; }""")

        # ③ 무대 — 대사 넘김에 따른 동작 전환
        out['stage'] = await walk_stage(page, shots, 'stage')
        await page.click('#msX'); await page.wait_for_timeout(400)

        # ④ 홈 인사 카드 → 무대 (포즈 1 로 시작)
        out['hello'] = await page.evaluate("""() => { const c=document.querySelector('.vhMgrHello');
            if(!c) return null; const i=c.querySelector('img');
            return {src:i.getAttribute('src'), nat:i.naturalWidth, h:Math.round(i.getBoundingClientRect().height)}; }""")
        if await page.query_selector('.vhMgrHello'):
            await page.click('.vhMgrHello'); await page.wait_for_timeout(600)
            out['helloStage'] = await page.evaluate("() => document.getElementById('msArt').getAttribute('src')")
            await page.screenshot(path=f'{shots}/02_hello_stage.png')
            await page.click('#msX'); await page.wait_for_timeout(300)

        # ⑤ 스페셜 매니저 무대 (잠금 상태에서도 동작이 바뀌는지)
        out['sp'] = await page.evaluate("""async () => { const ids=['sp1','sp7','sp10']; const r={};
            for (const id of ids){ mgrStageOpen(id, {}); await new Promise(s=>setTimeout(s,260));
              const seq=[]; const n=mgrStageScript(mgrDef(id),'talk',null,false).length;
              for(let i=0;i<n;i++){ const a=document.getElementById('msArt');
                seq.push([a.dataset.pose|0, a.naturalWidth]); mgrStageNext(); await new Promise(s=>setTimeout(s,150)); }
              r[id]=seq; mgrStageClose(); await new Promise(s=>setTimeout(s,120)); }
            return r; }""")
        await page.wait_for_timeout(400)

        # ⑥ 경기 후 보고 바/모달 — 승리 2 / 패배 3
        out['rep'] = await page.evaluate("""async () => { const d=myMgr();
            const mk=(win,draw)=>({win:win,draw:draw,season:1,gp:1,myScore:5,opScore:3,oppName:'테스트고',
              home:true,mvp:null,grow:[],bench:[],awoken:0,ev:null,next:null,
              train:{left:1,ready:0},reason:''});
            const r={};
            CLUB.rep = Object.assign(mk(true,false), {seen:0}); renderHub(); await new Promise(s=>setTimeout(s,300));
            const e1=document.querySelector('.repBar img'); r.winBar = e1 ? [e1.getAttribute('src'), e1.naturalWidth] : null;
            CLUB.rep = Object.assign(mk(false,false), {seen:0}); renderHub(); await new Promise(s=>setTimeout(s,300));
            const e2=document.querySelector('.repBar img'); r.lossBar = e2 ? [e2.getAttribute('src'), e2.naturalWidth] : null;
            CLUB.rep = Object.assign(mk(true,false), {seen:0}); renderHub();
            openGameReport(); await new Promise(s=>setTimeout(s,400));
            const e3=document.querySelector('.repTop img'); r.winModal = e3 ? [e3.getAttribute('src'), e3.naturalWidth] : null;
            closeModal(); return r; }""")
        await page.wait_for_timeout(300)
        await page.screenshot(path=f'{shots}/03_report.png')

        # ⑦ 넘침 / 콘솔 / 404
        out['overflow'] = await page.evaluate("""() => { const s=document.getElementById('mgrStage');
            mgrStageOpen(CLUB.mgr,{brief:true});
            const b=s.querySelector('.msBody').getBoundingClientRect(); const a=document.getElementById('msArt').getBoundingClientRect();
            const res={art:[Math.round(a.left),Math.round(a.top),Math.round(a.width),Math.round(a.height)],
              body:[Math.round(b.width),Math.round(b.height)],
              overX: a.right > b.right+2, overY: a.top < b.top-2};
            mgrStageClose(); return res; }""")
        out['errs'] = errs[:8]
        out['http'] = bad[:8]
        await b.close()
    return out


def summarize(r):
    arts = r['arts']
    bad = [(k, p, v) for k, row in arts.items() for p, v in row.items() if v[0] == 0]
    st = r['stage']
    return {
        '36 arts loaded': f"{sum(1 for row in arts.values() for v in row.values() if v[0] > 0)}/36",
        'art failures': bad,
        'stage lines': st['n'], 'stage poses': st['poses'], 'distinct poses': st['distinct'],
        'pose changes': sum(1 for i in range(1, len(st['poses'])) if st['poses'][i] != st['poses'][i-1]),
        'stage nat zero': [s['src'] for s in st['steps'] if not s['nat']],
        'briefNote': r['briefNote'], 'hello': r['hello'], 'helloStage': r.get('helloStage'),
        'rep': r['rep'], 'sp': r['sp'], 'overflow': r['overflow'],
        'console': r['errs'], 'http>=400': r['http'],
    }


async def main():
    if '--live' in sys.argv:
        for w, h, tag in [(390, 844, 'live'), (360, 800, 'live360')]:
            r = await run(w, h, tag, LIVE)
            print(f'=== LIVE {w}x{h} ===')
            print(json.dumps(summarize(r), ensure_ascii=False, indent=1))
            json.dump(r, open(f'/workspace/work-kbb-v72/out_v72_{tag}.json', 'w'), ensure_ascii=False, indent=1)
        return
    th = threading.Thread(target=serve, daemon=True); th.start()
    await asyncio.sleep(0.6)
    for w, h, tag in [(390, 844, '390'), (360, 800, '360')]:
        r = await run(w, h, tag)
        print(f'=== {w}x{h} ===')
        print(json.dumps(summarize(r), ensure_ascii=False, indent=1))
        json.dump(r, open(f'/workspace/work-kbb-v72/out_v72_{tag}.json', 'w'), ensure_ascii=False, indent=1)


asyncio.run(main())
