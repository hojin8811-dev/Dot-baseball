# -*- coding: utf-8 -*-
"""v85 보조 — '은퇴 레전드 OB 모교 특별 인스트럭터 방문'(obret) 코드 경로만 확인.
실제 플레이로는 4시즌 이상 지나야 은퇴 OB가 생기므로, 세이브의 프로 배출 선배 한 명을
옛 연도로 바꿔 경로를 태운다(UI 실클릭 QA를 대신하는 검사가 아니라 분기 스모크)."""
import asyncio, json
from playwright.async_api import async_playwright

ROOT = '/workspace/work-kbb-v85'
URL = 'http://127.0.0.1:8785/?v=85'
STATE = ROOT + '/evidence/v85_state_pro_390x844.json'
RES, ERR = [], []


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name})
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + json.dumps(detail, ensure_ascii=False)[:400], flush=True)


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch()
        ctx = await br.new_context(viewport={'width': 390, 'height': 844}, locale='ko-KR', storage_state=STATE)
        await ctx.route('**/sw.js*', lambda r: r.fulfill(status=200, content_type='application/javascript', body='/*qa*/'))
        page = await ctx.new_page()
        page.on('pageerror', lambda e: ERR.append(str(e)[:300]))
        page.on('console', lambda m: ERR.append(m.text[:200]) if m.type == 'error' else None)
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.wait_for_timeout(1300)
        if await page.locator('#tsContinue').count():
            await page.locator('#tsContinue').click(timeout=8000)
            await page.wait_for_timeout(1200)
        out = await page.evaluate("""() => {
          if (!(CLUB.pros || []).length) return { skip: 'no pros' };
          const pr = CLUB.pros[0];
          pr.year = seasonYear() - 8;
          pr.career = { yrs: 6, txt: '6시즌 · 타율 .281 · 88홈런' };
          saveClub();
          const rets = obn85Retired().map(x => x.name);
          /* 40% 확률 가지를 강제로 태우기 위해 후보 시드를 여러 번 돌린다 */
          let ev = null, kind = null;
          for (let i = 0; i < 12 && !ev; i++) {
            const o = obn85State();
            o.n = 1000 + i;
            CLUB.obn = o;
            const e = obn85Make();
            if (e && e.kind === 'obret') { ev = e; kind = 'obret'; }
            else if (e) { CLUB.obn = o; }
          }
          return { rets: rets, ev: ev, kind: kind };
        }""")
        ok('⑫ 은퇴 OB 판정 — 옛 연도 선배가 은퇴 목록에 잡힘', bool(out.get('rets')), out.get('rets'))
        ok('⑫ 은퇴 OB는 [모교 특별 인스트럭터 방문] 이벤트로 변형됨', out.get('kind') == 'obret', out.get('ev'))
        if out.get('ev'):
            res = await page.evaluate("""(ev) => { CLUB.rep = CLUB.rep || { ev: null }; CLUB.rep.ev = ev; saveClub();
              try { const r = reportEventApply(true); return { rs: r ? r.rs : '', fame: CLUB.fame, done: r ? r.done : null }; }
              catch (e) { return { err: String(e) }; } }""", out['ev'])
            ok('⑫ [특별 인스트럭션 받기] 적용 — 각성·컨디션·명성 +2 결과 줄', '명성 +2' in (res.get('rs') or ''), res)
        ok('⑫ 분기 스모크 콘솔 오류 0', len([e for e in ERR if 'favicon' not in e]) == 0, ERR[:2])
        passed = sum(1 for r in RES if r['ok'])
        print('RESULT %d/%d' % (passed, len(RES)))
        json.dump({'res': RES, 'err': ERR}, open(ROOT + '/evidence/check_v85_obret.json', 'w'), ensure_ascii=False, indent=1)
        await br.close()

asyncio.run(main())
