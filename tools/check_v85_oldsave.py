# -*- coding: utf-8 -*-
"""v85 옛 세이브 호환 — 라이브 v84에서 실제로 창단한 세이브를 v85 로컬에 그대로 물려 본다.
(localStorage 는 브라우저 저장 상태 파일로 넘긴다 — 새 필드가 없는 옛 세이브.)"""
import asyncio, json, os
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v85'
W, H = 390, 844
LIVE = 'https://hojin8811-dev.github.io/Dot-baseball/?v=84'
LOCAL = 'http://127.0.0.1:8785/?v=85'
STATE = ROOT + '/evidence/state_v84.json'
RES, ERR, BAD = [], [], []


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name})
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + json.dumps(detail, ensure_ascii=False)[:400], flush=True)


async def tap(page, sel, wait=400):
    loc = page.locator(sel).first
    await loc.scroll_into_view_if_needed(timeout=9000)
    await loc.click(timeout=12000)
    await page.wait_for_timeout(wait)


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])

        # ── ① 라이브 v84 에서 실제 창단 ─────────────────────────────
        c1 = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True, locale='ko-KR')
        p1 = await c1.new_page()
        await p1.goto(LIVE, wait_until='load', timeout=90000)
        await p1.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await p1.reload(wait_until='load')
        await p1.wait_for_timeout(2000)
        await tap(p1, '#tsNew', 900)
        for _ in range(4):
            await tap(p1, '#introNext', 450)
        for sel, w in [('[data-school="3"]', 280), ('[data-act="next"]', 320), ('[data-act="d16"]', 280),
                       ('[data-act="dp"]', 280), ('[data-act="make"]', 3000)]:
            await tap(p1, sel, w)
        await p1.wait_for_timeout(800)
        old = await p1.evaluate("""() => { const c = JSON.parse(localStorage.getItem('kbb5_club_v1') || '{}');
          return { ver: (document.querySelector('.brand i')||{}).textContent, name: c.name, v: c.v,
            keys: Object.keys(c).length, hasObn: 'obn' in c, hasMjG: 'mjGenius' in c, hasQ85: 'q85' in c,
            fame: c.fame, pros: (c.pros||[]).length, bat: (c.bat||[]).length, pit: (c.pit||[]).length }; }""")
        ok('⓪ 라이브 v84 에서 실제 창단한 옛 세이브 확보(새 필드 없음)', old['name'] and not old['hasObn'] and not old['hasQ85'], old)
        await c1.storage_state(path=STATE)
        await c1.close()

        # ── ② 그 세이브로 v85 부팅 ────────────────────────────────
        c2 = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                  is_mobile=True, has_touch=True, locale='ko-KR', storage_state=STATE)
        await c2.route('**/sw.js*', lambda r: r.fulfill(status=200, content_type='application/javascript', body='/*qa*/'))
        p2 = await c2.new_page()
        p2.on('console', lambda m: ERR.append(m.text[:200]) if m.type == 'error' else None)
        p2.on('pageerror', lambda e: ERR.append('pageerror: ' + str(e)[:300]))
        p2.on('response', lambda r: BAD.append('%d %s' % (r.status, r.url[-60:])) if r.status >= 400 else None)
        # 옛 세이브는 라이브(https) 오리진의 localStorage 라, 로컬 오리진에 같은 키를 그대로 옮긴다
        raw = json.load(open(STATE))
        kv = []
        for o in raw.get('origins', []):
            kv += o.get('localStorage', [])
        await p2.goto(LOCAL, wait_until='load', timeout=60000)
        await p2.evaluate("(d) => { try { localStorage.clear(); d.forEach(x => localStorage.setItem(x.name, x.value)); } catch(e){} }", kv)
        await p2.reload(wait_until='load')
        await p2.wait_for_timeout(1800)
        await p2.wait_for_timeout(600)
        boot = await p2.evaluate("() => ({ cont: (() => { const b = document.getElementById('tsContinue'); return b ? !b.hidden : null; })(), hub: !document.getElementById('hub').classList.contains('hidden'), title: (() => { const t = document.getElementById('titleScreen'); return t ? !t.classList.contains('hidden') : null; })() })")
        print('BOOT', json.dumps(boot, ensure_ascii=False))
        if boot.get('cont'):
            await tap(p2, '#tsContinue', 1600)
        elif boot.get('title'):
            await tap(p2, '#tsNew', 900)
        for _ in range(6):
            if await p2.evaluate("() => document.getElementById('modal').classList.contains('show')"):
                await p2.evaluate("() => { try { closeModal(); } catch(e){} }")
            await p2.wait_for_timeout(150)
        st = await p2.evaluate("""() => ({ season: seasonNo(), name: CLUB.name,
          obn: CLUB.obn || null, mjG: CLUB.mjGenius === undefined ? 'undefined' : CLUB.mjGenius,
          q85: CLUB.q85 || null, fame: CLUB.fame,
          hub: !document.getElementById('hub').classList.contains('hidden'),
          hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
        ok('① 옛 세이브로 v85 부팅 — 홈 정상 · 장기 과제 상태 자동 생성(새 필드는 없거나 기본값)',
           st['hub'] and (st['obn'] is None or isinstance(st['obn'], dict))
           and isinstance(st['q85'], dict) and st['mjG'] in ('undefined', None) and st['hOver'] == 0, st)
        await p2.screenshot(path=ROOT + '/shots/v85-020-oldsave-home-%dx%d.png' % (W, H))

        # 명예의전당 — 누적값 자동 반영
        # 창단 직후 세이브라 매니저 튜토리얼이 떠 있다 — 화면의 [건너뛰기] 버튼으로 닫는다
        for _ in range(4):
            if await p2.locator('#mtSkip').count() and await p2.locator('#mtSkip').is_visible():
                await p2.locator('#mtSkip').click(timeout=4000)
                await p2.wait_for_timeout(500)
            else:
                break
        for _ in range(6):
            if await p2.evaluate("() => document.getElementById('modal').classList.contains('show')"):
                await p2.evaluate("() => { try { closeModal(); } catch(e){} }")
            await p2.wait_for_timeout(150)
        try:
            await tap(p2, '#hubTabs button[data-tab="dash"]', 800)
        except Exception as e:
            print('TAB_ERR', str(e)[:120])
        for _ in range(6):
            if await p2.evaluate("() => document.getElementById('modal').classList.contains('show')"):
                await p2.evaluate("() => { try { closeModal(); } catch(e){} }")
            await p2.wait_for_timeout(150)
        for _ in range(4):
            try:
                await p2.locator('[data-act="hall"]').first.scroll_into_view_if_needed(timeout=5000)
                await p2.locator('[data-act="hall"]').first.click(timeout=6000)
                await p2.wait_for_timeout(1200)
                break
            except Exception as e:
                print('HALL_ERR', str(e)[:120])
                await p2.wait_for_timeout(500)
        board = await p2.evaluate("""() => { const b = document.getElementById('q85Board');
          const rows = b ? [...b.querySelectorAll('.q85Row')] : [];
          return { open: !!b, head: b ? (b.querySelector('.q85H')||{}).innerText.replace(/\\s+/g,' ') : '',
            rows: rows.length, txt: rows.map(r => r.innerText.replace(/\\s+/g,' ').trim()).slice(0, 2),
            hOver: document.documentElement.scrollWidth - document.documentElement.clientWidth }; }""")
        ok('① 옛 세이브에서도 명예의전당 학교 장기 과제 보드가 누적값으로 그려짐',
           board['open'] and board['rows'] == 5 and board['hOver'] == 0, board)
        await p2.screenshot(path=ROOT + '/shots/v85-021-oldsave-hall-%dx%d.png' % (W, H))
        ok('① 옛 세이브 부팅 콘솔 오류 0 · HTTP≥400 0', len(ERR) == 0 and len(BAD) == 0, {'err': ERR[:3], 'bad': BAD[:3]})

        passed = sum(1 for r in RES if r['ok'])
        print('RESULT %d/%d' % (passed, len(RES)))
        json.dump({'res': RES, 'err': ERR, 'bad': BAD}, open(ROOT + '/evidence/check_v85_oldsave.json', 'w'), ensure_ascii=False, indent=1)
        await br.close()

asyncio.run(main())
