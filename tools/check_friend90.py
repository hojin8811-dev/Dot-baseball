# -*- coding: utf-8 -*-
"""v90 — 전국대회 조기 탈락 후 평가전 편성 실측(실제 관리자 스킵 버튼으로 시즌 진행)."""
import asyncio, json, os
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v90'
URL = os.environ.get('URL', 'http://127.0.0.1:8790/?v=90')
STATE = ROOT + '/evidence/v90_state_390x844.json'
EVI = ROOT + '/evidence'
RES = []


def ok(n, c, d=''):
    RES.append({'name': n, 'ok': bool(c), 'detail': d})
    print(('PASS ' if c else 'FAIL ') + n + ' | ' + json.dumps(d, ensure_ascii=False)[:500], flush=True)


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2,
                                  storage_state=STATE if os.path.exists(STATE) else None)
        page = await ctx.new_page()
        errs = []
        page.on('pageerror', lambda e: errs.append(str(e)))
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.wait_for_timeout(1300)
        try:
            if await page.locator('#tsContinue').is_visible():
                await page.locator('#tsContinue').click()
                await page.wait_for_timeout(900)
        except Exception:
            pass
        # 세이브가 없으면(라이브) 새 구단을 실제 클릭으로 창단
        if not await page.evaluate("() => (typeof CLUB !== 'undefined' && !!CLUB)"):
            await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
            await page.reload(wait_until='load')
            await page.wait_for_timeout(1400)
            await page.locator('#tsNew').first.click(); await page.wait_for_timeout(700)
            for _ in range(4):
                try:
                    await page.locator('#introNext').first.click(timeout=3000)
                except Exception:
                    pass
                await page.wait_for_timeout(320)
            await page.locator('[data-school="3"]').first.click(); await page.wait_for_timeout(260)
            for sel, w in [('[data-act="next"]', 260), ('[data-act="d16"]', 240), ('[data-act="dp"]', 240), ('[data-act="make"]', 2800)]:
                await page.locator(sel).first.click(timeout=9000); await page.wait_for_timeout(w)
            for _ in range(14):
                try:
                    if await page.evaluate("() => document.getElementById('mgrTut').classList.contains('hidden')"):
                        break
                    await page.locator('#mtCard').click(position={'x': 20, 'y': 12}, timeout=2500)
                except Exception:
                    pass
                await page.wait_for_timeout(240)
            await page.evaluate("() => { try { closeModal(); } catch(e){} }")
            await page.wait_for_timeout(400)
        await page.evaluate("() => { try { adminSet(true, true); } catch(e){} }")
        for _ in range(18):
            ph = await page.evaluate("() => (SEASON.d || {}).phase")
            if ph == 'done':
                break
            await page.evaluate("() => { try { const r = adminSkipBlock(); } catch(e){} renderHub(); }")
            await page.wait_for_timeout(150)
        r = await page.evaluate("""() => {
          const d = SEASON.d;
          const res = (d.results || []).filter(x => x.item && x.item.indexOf('tr') === 0);
          const ev = res.filter(x => x.r === '평가전');
          return { phase: d.phase, gp: d.gp | 0, tourBlocks: res.map(x => x.item + ':' + x.r).slice(-14),
            evalN: ev.length, evalRows: ev.map(x => ({ item: x.item, r: x.r, opp: x.opp, w: x.w, ms: x.ms, os: x.os })),
            tourHist: (d.tourHist || []).map(x => x.name + ':' + (x.champ ? '우승' : x.myOut ? '탈락' : '?')),
            maxGames: SEASON_MAX_GAMES, friendMax: (typeof TOUR_FRIEND_MAX !== 'undefined' ? TOUR_FRIEND_MAX : null) };
        }""")
        ok('시즌 완주(관리자 스킵)', r['phase'] == 'done', {'gp': r['gp']})
        ok('대회 블록 결과에 평가전이 실제로 기록됨', r['evalN'] >= 1, r)
        ok('평가전은 블록당 최대 2경기', all(sum(1 for x in r['evalRows'] if x['item'] == b) <= 2 for b in ('tr1', 'tr2', 'tr3')), r['evalRows'])
        ok('총 경기 수 50경기 상한 유지', r['gp'] <= r['maxGames'], {'gp': r['gp'], 'max': r['maxGames']})
        ok('콘솔 오류 0', len(errs) == 0, {'errs': errs[:3]})
        json.dump(r, open(EVI + '/check_v90_friend_390x844.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        await ctx.close(); await b.close()

asyncio.run(main())
