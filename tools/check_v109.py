# -*- coding: utf-8 -*-
"""꼬마베이스볼 v109 검수 (390x844)
1) 정상 세이브 로드 + .bak 회전
2) 본본 손상 + .bak 있음 -> 복구 + .corrupt 보존
3) 본본 손상 + .bak 없음 -> .corrupt 보존, 덮어쓰기 없음
4) 시즌 세이브 손상 복구
5) 자동 진행 중 팀토크 컷 -> 추천 자동 적용 후 경기 재개
실행: python3 -m http.server 8791 (저장소 루트) 후 python3 tools/check_v109.py
"""
import asyncio, os, sys
from playwright.async_api import async_playwright

URL = os.environ.get('URL') or 'http://127.0.0.1:8791/?v=109'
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

        # 창단 (프로그램 방식) -> 정상 세이브 생성
        made = await page.evaluate("""() => {
          openCreate(); chooseSchool(1);
          wz.d.bat16 = drawStage16(wz.school, null);
          wz.d.pit8 = drawPit8(wz.school, wz.d.bat16);
          buildClub();
          return { club: !!CLUB, name: CLUB && CLUB.name,
                   main: !!localStorage.getItem('kbb5_club_v1') };
        }""")
        ok('창단+정상 세이브', made['club'] and made['main'], made)

        # 저장 회전: 값 바꾸고 다시 저장하면 .bak 에 직전본
        rot = await page.evaluate("""() => {
          const before = localStorage.getItem('kbb5_club_v1');
          CLUB.funds += 7; saveClub();
          return { bakEqBefore: localStorage.getItem('kbb5_club_v1.bak') === before,
                   mainChanged: localStorage.getItem('kbb5_club_v1') !== before };
        }""")
        ok('.bak 회전', rot['bakEqBefore'] and rot['mainChanged'], rot)

        # 시즌 세이브 생성 + 회전 확인
        sea = await page.evaluate("""() => {
          if (!SEASON.d) seasonNew(MY);
          seasonSave();
          const before = localStorage.getItem('kbb5_season_v1');
          SEASON.d.updated = Date.now() + 1; seasonSave();
          return { main: !!before, bak: localStorage.getItem('kbb5_season_v1.bak') === before };
        }""")
        ok('시즌 세이브+.bak 회전', sea['main'] and sea['bak'], sea)

        # 본본 손상 -> 재로드 시 .bak 복구 + .corrupt 보존
        await page.evaluate("""() => {
          localStorage.setItem('kbb5_club_v1', '{"lineup": 깨진JSON');
          localStorage.setItem('kbb5_season_v1', 'not-json{{{');
        }""")
        await page.reload(); await page.wait_for_timeout(2500)
        rec = await page.evaluate("""() => ({
          club: !!CLUB, recovered: window.__KBB_SAVE_RECOVERED || 0,
          corruptClub: (localStorage.getItem('kbb5_club_v1.corrupt') || '').includes('깨진'),
          corruptSeason: (localStorage.getItem('kbb5_season_v1.corrupt') || '').includes('not-json'),
          mainOk: (() => { try { return !!JSON.parse(localStorage.getItem('kbb5_club_v1')).lineup; } catch (e) { return false; } })(),
          season: !!SEASON.d
        })""")
        ok('손상 세이브 .bak 복구', rec['club'] and rec['season'] and rec['recovered'] >= 2 and rec['mainOk'], rec)
        ok('.corrupt 원본 보존', rec['corruptClub'] and rec['corruptSeason'], rec)

        good_raw = await page.evaluate("() => localStorage.getItem('kbb5_club_v1')")
        # .bak 없음 + 손상 -> 원본 보존, 새 창단 전까지 덮어쓰기 없음
        await page.evaluate("""() => {
          localStorage.removeItem('kbb5_club_v1.bak');
          localStorage.setItem('kbb5_club_v1', 'CORRUPT-NO-BAK');
        }""")
        await page.reload(); await page.wait_for_timeout(2500)
        nb = await page.evaluate("""() => ({
          club: !!CLUB, corruptFlag: window.__KBB_SAVE_CORRUPT || 0,
          preserved: localStorage.getItem('kbb5_club_v1.corrupt') === 'CORRUPT-NO-BAK',
          mainUntouched: localStorage.getItem('kbb5_club_v1') === 'CORRUPT-NO-BAK'
        })""")
        ok('백업 없는 손상: 원본 보존·미덮어쓰기', (not nb['club']) and nb['preserved'] and nb['mainUntouched'] and nb['corruptFlag'] >= 1, nb)

        # 구버전 세이브(필드 제거) 로드
        await page.evaluate("""(raw) => {
          const c = JSON.parse(raw);
          delete c.mail; delete c.coach; c.v = 30;
          localStorage.setItem('kbb5_club_v1', JSON.stringify(c));
        }""", good_raw)
        await page.reload(); await page.wait_for_timeout(2500)
        ov = await page.evaluate("() => ({ club: !!CLUB, name: CLUB && CLUB.name })")
        ok('구버전 세이브 로드', ov['club'], ov)

        # 자동 진행 팀토크: 경기 시작 -> 6회초 상태 강제 -> cleanTalkCheck -> 자동 적용 확인
        talk = await page.evaluate("""async () => {
          if (!CLUB) return { skip: true };
          startGame(MY, AI_KEYS[0] || TEAM_KEYS[0]);
          await new Promise(r => setTimeout(r, 800));
          st.auto = true; st.inning = 6; st.half = 'top'; st.talkDone = false; st.talk = null;
          const opened = cleanTalkCheck();
          const wasOpen = WCUT.open;
          await new Promise(r => setTimeout(r, 2200));
          return { skip: false, opened: !!opened, wasOpen, nowOpen: WCUT.open,
                   talk: st.talk ? st.talk.k : null, auto: st.auto };
        }""")
        if not talk.get('skip'):
            ok('자동 진행 팀토크 자동 선택', talk['wasOpen'] and not talk['nowOpen'] and talk['talk'], talk)

        ok('pageerror 0', len(errs) == 0, errs[:3])
        await browser.close()
    print('RESULT %d/%d' % (sum(RES), len(RES)))
    sys.exit(0 if all(RES) else 1)

asyncio.run(main())
