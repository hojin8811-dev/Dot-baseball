# -*- coding: utf-8 -*-
"""꼬마베이스볼 v113 검수 (390x844) — 효과음 합성
1) 첫 터치 전 AudioContext 미생성
2) 녹음 버퍼를 비운 상태에서 타격·헛스윙·포구·환호·버튼·플레이볼 합성 호출(SFX.made 증가)
3) 음소거 시 합성 노드 미생성, 효과음 볼륨이 마스터에 반영
4) 창단→바로 경기 시작 시 playball 호출
실행: python3 -m http.server 8793 (저장소 루트) 후 python3 tools/check_v113.py
"""
import asyncio, os, sys
from playwright.async_api import async_playwright

URL = os.environ.get('URL') or 'http://127.0.0.1:8793/?v=113'
RES = []

def ok(name, cond, detail=''):
    RES.append(bool(cond))
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + str(detail)[:300], flush=True)

async def main():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(
            executable_path=os.path.expanduser('~/.cache/ms-playwright/chromium-1260/chrome-linux64/chrome'),
            args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await browser.new_context(viewport={'width': 390, 'height': 844})
        page = await ctx.new_page()
        errs = []
        page.on('pageerror', lambda e: errs.append(str(e)))
        await page.goto(URL)
        await page.wait_for_timeout(2000)
        pre = await page.evaluate("() => ({ctx: !!SFX.ctx, title: document.title})")
        ok('첫 터치 전 AudioContext 미생성', not pre['ctx'], pre)
        ok('타이틀 v113', 'v113' in pre['title'], pre['title'])

        # 첫 터치(창단 시작)로 unlock
        await page.click('[data-act="tsnew"]')
        await page.wait_for_timeout(800)
        st = await page.evaluate("() => ({ctx: !!SFX.ctx, state: SFX.ctx && SFX.ctx.state})")
        ok('첫 터치 뒤 AudioContext 생성', st['ctx'], st)

        # 녹음 버퍼 제거 → 합성 폴백 강제, 이벤트별 made 증가 확인
        ev = await page.evaluate("""async () => {
          AUD.buf = {}; AUD.bad = {};
          if (SFX.ctx.state !== 'running') await SFX.ctx.resume();
          const out = {};
          const run = (name, fn) => { const m0 = SFX.made; fn(); out[name] = SFX.made - m0; };
          run('bat', () => sfx.bat(.72, 'crack'));
          run('whiff', () => sfx.whiff());
          run('mitt', () => sfx.mitt());
          run('cheer', () => sfx.cheer(.6, 1.2));
          SFX.lastUi = 0; run('ui', () => sfx.ui());
          run('playball', () => sfx.playball());
          out.calls = SFX.calls.map(c => c.n);
          out.state = SFX.ctx.state;
          return out;
        }""")
        for k in ['bat', 'whiff', 'mitt', 'cheer', 'ui', 'playball']:
            ok(f'합성 {k} 노드 생성', ev[k] > 0, ev)

        # 음소거: 노드 미생성 + 마스터 0, 해제 시 볼륨 반영
        mu = await page.evaluate("""() => {
          sfxMute(true);
          const m0 = SFX.made; sfx.bat(.72, 'crack'); sfx.playball();
          const mutedMade = SFX.made - m0, masterMuted = SFX.master.gain.value;
          VOL.sfx = 40; sfxMute(false);
          return {mutedMade, masterMuted, masterOn: SFX.master.gain.value};
        }""")
        ok('음소거 시 합성 노드 미생성', mu['mutedMade'] == 0 and mu['masterMuted'] == 0, mu)
        ok('효과음 볼륨 마스터 반영(40%)', abs(mu['masterOn'] - 0.4) < 1e-6, mu)

        # 창단 → 바로 경기: playball 실제 호출
        for sel in ['#introSkip', '.schRow', '[data-act="next"]', '[data-act="dall"]', '[data-act="makeplay"]']:
            el = await page.query_selector(sel)
            assert el, 'missing ' + sel
            await el.click(); await page.wait_for_timeout(900)
        await page.evaluate("() => { SFX.calls.length = 0; }")
        el = await page.query_selector('[data-mgo]')
        assert el, 'missing mound go'
        await el.click(); await page.wait_for_timeout(1500)
        game = await page.evaluate("() => ({started: st.started, calls: SFX.calls.map(c => c.n)})")
        ok('경기 시작 시 playball 호출', game['started'] and 'playball' in game['calls'], game)

        ok('pageerror 0', len(errs) == 0, errs[:3])
        await browser.close()
    print('RESULT %d/%d' % (sum(RES), len(RES)))
    sys.exit(0 if all(RES) else 1)

asyncio.run(main())
