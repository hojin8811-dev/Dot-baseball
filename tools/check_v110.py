# -*- coding: utf-8 -*-
"""꼬마베이스볼 v110 검수 (390x844) — 시설 갈래 선택
1) 옛 세이브(facBranch 없음) 로드 -> 갈래 미선택 중립, 효과 배율 1
2) 갈래 시트 카드 3장 + 도입(70만원 차감) + 효과 수치
3) 시즌 중 변경 차단, 다음 시즌 변경(100만원)
4) 주간 유지비 반영, ★1 시설 갈래 잠금
5) 운영 탭 시설 카드 갈래 표시 + 스크린샷
실행: python3 -m http.server 8791 (저장소 루트) 후 python3 tools/check_v110.py
"""
import asyncio, os, sys
from playwright.async_api import async_playwright

URL = os.environ.get('URL') or 'http://127.0.0.1:8791/?v=110'
SHOT = os.environ.get('SHOT') or os.path.expanduser('~/workspace/projects/dot-baseball-v110-branch.png')
RES = []

def ok(name, cond, detail=''):
    RES.append(bool(cond))
    print(('PASS ' if cond else 'FAIL ') + name + ' | ' + str(detail)[:300], flush=True)

async def main():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(executable_path=os.path.expanduser('~/.cache/ms-playwright/chromium-1260/chrome-linux64/chrome'))
        ctx = await browser.new_context(viewport={'width': 390, 'height': 844})
        page = await ctx.new_page()
        errs = []
        page.on('pageerror', lambda e: errs.append(str(e)))
        await page.goto(URL)
        await page.wait_for_timeout(2500)

        made = await page.evaluate("""() => {
          openCreate(); chooseSchool(1);
          wz.d.bat16 = drawStage16(wz.school, null);
          wz.d.pit8 = drawPit8(wz.school, wz.d.bat16);
          buildClub();
          if (!SEASON.d) seasonNew(MY);
          return { club: !!CLUB, fac: CLUB.fac, funds: CLUB.funds, season: seasonNo() };
        }""")
        ok('창단', made['club'], made)

        # 옛 세이브 시뮬: facBranch 제거 후 재로드 -> 중립
        await page.evaluate("""() => {
          const c = JSON.parse(localStorage.getItem('kbb5_club_v1'));
          delete c.facBranch; c.v = 30;
          localStorage.setItem('kbb5_club_v1', JSON.stringify(c));
        }""")
        await page.reload(); await page.wait_for_timeout(2500)
        old = await page.evaluate("""() => ({
          club: !!CLUB, branch: facBranchOf('train'),
          batTrain: facMod('train','batTrain'), gate: facMod('stad','gate'),
          upkeep: facBranchUpkeep(), trainLv: facLv('train'), farmLv: facLv('farm')
        })""")
        ok('옛 세이브 중립 로드', old['club'] and old['branch'] is None and old['batTrain'] == 1 and old['gate'] == 1 and old['upkeep'] == 0, old)

        # 갈래 시트: train ★2 카드 3장
        sheet = await page.evaluate("""() => {
          CLUB.funds = 500; saveClub();
          const opened = facBranchSheet('train');
          const cards = document.querySelectorAll('#mBody .brCard').length;
          const txt = document.getElementById('mBody').textContent;
          return { opened, cards, hasGain: txt.includes('이득'), hasLoss: txt.includes('대가') };
        }""")
        ok('갈래 비교 카드 3장', sheet['opened'] and sheet['cards'] == 3 and sheet['hasGain'] and sheet['hasLoss'], sheet)
        await page.screenshot(path=SHOT)

        # 도입: 타격 특화 70만원 차감 + 효과
        adopt = await page.evaluate("""() => {
          const before = CLUB.funds;
          const r = facBranchChoose('train', 'bat');
          const led = (CLUB.ledger || []).filter(x => x.t.includes('갈래')).pop();
          return { r: !!r, spent: led ? -led.v : -1, branch: facBranchOf('train').name,
                   batTrain: facMod('train','batTrain'), pitTrain: facMod('train','pitTrain'),
                   upkeep: facBranchUpkeep(), saved: !!JSON.parse(localStorage.getItem('kbb5_club_v1')).facBranch };
        }""")
        ok('갈래 도입·효과', adopt['r'] and adopt['spent'] == 70 and adopt['batTrain'] == 1.12 and adopt['pitTrain'] == 0.92 and adopt['upkeep'] == 1 and adopt['saved'], adopt)

        # 시즌 중 변경 차단
        block = await page.evaluate("""() => {
          const before = CLUB.funds;
          facBranchChoose('train', 'pit');
          return { branch: facBranchOf('train').id, spent: before - CLUB.funds };
        }""")
        ok('시즌 중 변경 차단', block['branch'] == 'bat' and block['spent'] == 0, block)

        # 다음 시즌 변경 100만원 (season 기록을 지난 시즌으로)
        change = await page.evaluate("""() => {
          CLUB.facBranch.train.season = seasonNo() - 1;
          const before = CLUB.funds;
          const r = facBranchChoose('train', 'pit');
          return { r: !!r, spent: before - CLUB.funds, branch: facBranchOf('train').id,
                   pitTrain: facMod('train','pitTrain') };
        }""")
        ok('다음 시즌 변경', change['r'] and change['spent'] == 100 and change['branch'] == 'pit' and change['pitTrain'] == 1.12, change)

        # ★1 시설 잠금 + 주간 유지비 반영
        misc = await page.evaluate("""() => {
          const locked = facBranchSheet('farm');   // farm ★1
          const w0 = weekOpsInfo();
          facBranchChoose('stad', 'local');        // stad ★2, 유지비 2
          const w1 = weekOpsInfo();
          return { locked: locked === false, farmLv: facLv('farm'),
                   branchUpkeep: facBranchUpkeep(), wkDiff: w1.total - w0.total,
                   gate: facMod('stad','gate'), fame: facMod('stad','fame') };
        }""")
        ok('★1 잠금·유지비', misc['locked'] and misc['branchUpkeep'] == 3 and misc['wkDiff'] == 2 and misc['gate'] == 1.05, misc)

        # 운영 탭 카드 갈래 표시
        ui = await page.evaluate("""() => {
          showHub('ops');
          const txt = document.body.textContent;
          const btns = document.querySelectorAll('[data-fbranch]').length;
          return { btns, hasBranch: txt.includes('갈래 · 투수 특화'), hasPick: txt.includes('갈래 선택하기') };
        }""")
        await page.wait_for_timeout(600)
        ok('운영 카드 갈래 표시', ui['btns'] == 6 and ui['hasBranch'] and ui['hasPick'], ui)

        ok('pageerror 0', len(errs) == 0, errs[:3])
        await browser.close()
    print('RESULT %d/%d' % (sum(RES), len(RES)))
    sys.exit(0 if all(RES) else 1)

asyncio.run(main())
