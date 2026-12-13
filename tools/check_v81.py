# -*- coding: utf-8 -*-
"""v81 실클릭 검수 — 타이틀 화면 · 오프닝 4컷 동선 · 뒤로가기.

검수 항목
 ① 부팅 → 타이틀 화면 즉시 표시(창단/홈 화면 번쩍임 0) · 390×844 · 360×800
 ② 저장 구단 없음: [새 야구부 창단] → 오프닝 4컷 → 학교 선택 → 실제 창단 → 홈
 ③ 저장 구단 있음: 재부팅 → [이어하기](구단명·시즌·주차) → 홈 / [새 야구부 창단] → 초기화 확인 → 오프닝
 ④ 홈 → 학교 정보 → 오프닝 다시 보기 → 닫기 시 홈 유지
 ⑤ 안드로이드 뒤로가기(popstate): 타이틀(종료 확인) · 창단 화면 → 타이틀 · 오프닝 → 학교 선택
 ⑥ 콘솔 0 · HTTP≥400 0 · 가로 넘침 0 · 글자 대비 4.5:1 이상 · 세이브 c.v 38
"""
import asyncio, json, os, time
from playwright.async_api import async_playwright
from PIL import Image

ROOT = '/workspace/work-kbb-v81'
LIVE = os.environ.get('LIVE') == '1'
W = int(os.environ.get('VW', '390'))
H = int(os.environ.get('VH', '800' if os.environ.get('VW') == '360' else '844'))
URL = ('https://hojin8811-dev.github.io/Dot-baseball/?v=81' if LIVE else 'http://127.0.0.1:8781/?v=81')
PROFILE = ROOT + ('/live-v81-' if LIVE else '/qa-v81-') + str(W)
SHOTS = ROOT + ('/evidence' if LIVE else '/shots')
os.makedirs(SHOTS, exist_ok=True)
RES, LOG = [], []
_n = [0]


def ok(name, cond, detail=''):
    RES.append({'n': len(RES) + 1, 'ok': bool(cond), 'name': name, 'detail': detail})
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + json.dumps(detail, ensure_ascii=False)[:320] if detail else ''), flush=True)


def hook(page):
    page.on('console', lambda m: LOG.append({'t': 'console', 'type': m.type, 'text': m.text[:300]}) if m.type == 'error' else None)
    page.on('pageerror', lambda e: LOG.append({'t': 'pageerror', 'text': str(e)[:400]}))
    page.on('requestfailed', lambda r: LOG.append({'t': 'reqfail', 'url': r.url[-70:], 'err': str(r.failure or '')[:80]}))
    page.on('response', lambda r: LOG.append({'t': 'http', 'url': r.url[-70:], 'status': r.status}) if r.status >= 400 else None)


async def shot(page, name):
    _n[0] += 1
    p = '%s/v81-%03d-%s-%d%s.png' % (SHOTS, _n[0], name, W, '-live' if LIVE else '')
    await page.screenshot(path=p, animations='allow')
    return p


async def tap(page, sel, wait=380, nth=0):
    loc = page.locator(sel).nth(nth)
    await loc.scroll_into_view_if_needed(timeout=7000)
    await loc.click(timeout=9000)
    await page.wait_for_timeout(wait)


async def state(page):
    return await page.evaluate("""() => ({ title: __V81.title, screens: __V81.screens, intro: __V81.intro,
      ver: (typeof CLUB !== 'undefined' && CLUB) ? CLUB.v : null,
      club: (typeof CLUB !== 'undefined' && CLUB) ? { name: CLUB.name, school: CLUB.school } : null,
      hubName: (document.querySelector('#hubName span') || {}).textContent || '',
      createStep: (document.getElementById('cwStep') || {}).textContent || '',
      modalTitle: (document.getElementById('mTitle') || {}).textContent || '',
      modal: document.getElementById('modal').classList.contains('show') })""")


async def tut_close(page):
    for _ in range(8):
        if await page.evaluate("() => { const el=document.getElementById('mgrTut'); return !el || el.classList.contains('hidden'); }"):
            return True
        await page.evaluate("() => { try { closeMgrTut(true); } catch(e){ try { __G.v38.tutClose(true); } catch(e2){} } }")
        await page.wait_for_timeout(280)
    return False


async def clear_modal(page):
    for _ in range(3):
        if not await page.evaluate("() => document.getElementById('modal').classList.contains('show')"):
            return True
        await page.evaluate("() => { try { const mk=document.querySelector('#modal.mk'); closeModal(); if(mk) document.getElementById('modal').classList.remove('mk'); } catch(e){} }")
        await page.wait_for_timeout(220)
    return not await page.evaluate("() => document.getElementById('modal').classList.contains('show')")


async def overshoot(page):
    return await page.evaluate("""() => {
      const app = document.getElementById('app');
      const ar = app.getBoundingClientRect();
      const bad = [];
      document.querySelectorAll('#titleScreen *').forEach(el => {
        const b = el.getBoundingClientRect();
        if (b.width && (b.left < ar.left - 0.6 || b.right > ar.right + 0.6)) bad.push(el.className || el.tagName);
      });
      const wrap = document.querySelector('#titleScreen .tsWrap');
      return { hOverflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
        wOverflow: bad.slice(0, 6), wrapScroll: wrap ? [wrap.scrollHeight, wrap.clientHeight] : null };
    }""")


def lum(rgb):
    def f(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb[:3]
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return round((hi + 0.05) / (lo + 0.05), 2)


async def contrast_check(page, path, boxes):
    """스크린샷 픽셀로 **글자 뒤 배경**의 실제 색을 재고 WCAG 대비를 계산한다.
    글자가 없는 여백(카드 안쪽 위·아래)을 직접 샘플한다."""
    im = Image.open(path).convert('RGB')
    sx = im.width / W
    out = {}
    for name, (x, y, w, h) in boxes.items():
        px = []
        for yy in range(int(y * sx), int((y + h) * sx)):
            for xx in range(int(x * sx), int((x + w) * sx)):
                if 0 <= xx < im.width and 0 <= yy < im.height:
                    px.append(im.getpixel((xx, yy)))
        if not px:
            continue
        px.sort(key=lum)
        out[name] = px[len(px) // 2]
    return out


async def create_club(page):
    """새 동선: 타이틀 [새 야구부 창단] → 오프닝 4컷 → 학교 선택 → 뽑기 → 창단 완료"""
    for sel, w in [('[data-school="4"]', 240), ('[data-act="next"]', 280),
                   ('[data-act="d16"]', 240), ('[data-act="dp"]', 240), ('[data-act="make"]', 2000)]:
        await tap(page, sel, w)
    await tut_close(page)
    await page.wait_for_timeout(1200)


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2,
                                   is_mobile=True, has_touch=True, locale='ko-KR')
        page = await ctx.new_page()
        hook(page)

        # ── ① 저장 구단 없음: 부팅 → 타이틀 ──────────────────────────────
        await page.goto(URL, wait_until='load', timeout=60000)
        await page.evaluate("() => { try { localStorage.clear(); } catch(e){} }")
        await page.reload(wait_until='load')
        # 부팅 직후 0.15~1.0초 사이 매 순간 창단/홈 화면이 보이면 안 된다
        flash = []
        for i in range(8):
            s = await page.evaluate("""() => ({ c: !document.getElementById('create').classList.contains('hidden'),
              h: !document.getElementById('hub').classList.contains('hidden'),
              t: (()=>{const e=document.getElementById('titleScreen'); return !!e && !e.classList.contains('hidden') && e.getBoundingClientRect().height > 500;})(),
              op: getComputedStyle(document.getElementById('titleScreen')).opacity })""")
            flash.append(s)
            await page.wait_for_timeout(110)
        await page.wait_for_timeout(900)
        st = await state(page)
        ok('① 부팅 즉시 타이틀 화면(창단·홈 화면 번쩍임 0)', all(x['t'] for x in flash) and not any(x['c'] or x['h'] for x in flash),
           {'frames': [{'t': x['t'], 'c': x['c'], 'h': x['h']} for x in flash]})
        ok('① 첫 접속: 저장 구단 없음 → [이어하기] 숨김 · [새 야구부 창단] 메인',
           st['title']['save'] is None and st['title']['cont']['hidden'] and 'main' in st['title']['newBtn']['cls'],
           st['title'])
        ov = await overshoot(page)
        ok('① 넘침 0(가로) · 타이틀 내부 스크롤 없음', ov['hOverflow'] == 0 and not ov['wOverflow'] and ov['wrapScroll'][0] <= ov['wrapScroll'][1] + 1, ov)
        p1 = await shot(page, 'title-nosave')

        # 글자 대비 — 배지(흰 글자) · 메인 버튼(네이비 글자) 실측
        boxes = await page.evaluate("""() => {
          const ar = document.getElementById('app').getBoundingClientRect();
          const r = el => { const b = el.getBoundingClientRect(); return [b.left-ar.left, b.top-ar.top, b.width, b.height]; };
          const bd = document.querySelector('.tsBadge'), nw = document.getElementById('tsNew');
          const logo = document.querySelector('.tsLogo');
          return { badgeBg: r(bd), logoBox: r(logo), btnBg: r(nw) };
        }""")
        bx, by, bw, bh = boxes['badgeBg']
        nx, ny, nw2, nh2 = boxes['btnBg']
        px = await contrast_check(page, p1, {
            'badgeBg': [bx + 4, by + 2, bw - 8, 4],          # 배지 안쪽 위 여백(글자 없음)
            'btnBg': [nx + 4, ny + 3, nw2 - 8, 4],           # 아이보리 카드 위 여백
            'footBg': [18, H - 30, W - 36, 6],               # 하단 안내문 뒤 배경
        })
        c_logo = ratio(px['badgeBg'], (255, 255, 255))
        c_kicker = ratio(px['badgeBg'], (255, 227, 171))
        c_btn = ratio(px['btnBg'], (18, 33, 60))
        c_meta = ratio(px['btnBg'], (70, 88, 122))
        c_foot = ratio(px['footBg'], (147, 166, 190))
        ok('① 글자 대비 4.5:1 이상(로고·키커·버튼 제목/메타·하단 안내)',
           min(c_logo, c_kicker, c_btn, c_meta, c_foot) >= 4.5,
           {'logo': c_logo, 'kicker': c_kicker, 'btn_title': c_btn, 'btn_meta': c_meta, 'foot': c_foot, 'bg': px})

        # ── ② [새 야구부 창단] → 오프닝 4컷 → 학교 선택 ─────────────────
        await tap(page, '#tsNew', 700)
        st = await state(page)
        ok('② [새 야구부 창단] → 오프닝 4컷(모드 create) · 타이틀 숨김',
           st['intro']['open'] and st['intro']['mode'] == 'create' and not st['screens']['title'] and '1 / 4' in await page.inner_text('#introStep'),
           st['intro'])
        p2 = await shot(page, 'intro-cut1')
        for i in range(3):
            await tap(page, '#introNext', 420)
        nxt = await page.inner_text('#introNext')
        step4 = await page.inner_text('#introStep')
        p3 = await shot(page, 'intro-cut4')
        await tap(page, '#introNext', 700)
        st = await state(page)
        ok('② 4컷 마지막 [시작하기] → 학교 선택(#create) 연결',
           st['screens']['create'] and not st['screens']['intro'] and 'STEP 1' in st['createStep'],
           {'next': nxt, 'step4': step4, 'step': st['createStep'], 'screens': st['screens']})
        p4 = await shot(page, 'create-after-intro')

        # 실제 창단
        await create_club(page)
        st = await state(page)
        ok('② 학교 선택 → 실제 창단 완료 → 야구부 홈 진입',
           st['screens']['hub'] and not st['screens']['create'] and bool(st['club'] and st['club']['name']),
           {'club': st['club'], 'hubName': st['hubName'], 'screens': st['screens']})
        v = await page.evaluate("() => { try { return JSON.parse(localStorage.getItem('kbb5_club_v1')).v; } catch(e) { return 'ERR'; } }")
        ok('② 세이브 호환 c.v 38 유지', v == 38, {'c.v': v})
        p5 = await shot(page, 'hub-after-create')

        # ── ③ 저장 구단 있음: 재부팅 → 이어하기 ─────────────────────────
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1000)
        st = await state(page)
        cont_txt = st['title']['cont']['txt'] if st['title']['cont'] else ''
        ok('③ 재부팅 → 타이틀 · [이어하기]에 구단명·시즌·주차 표시',
           (not st['title']['cont']['hidden']) and st['title']['save'] is not None and
           (st['club']['name'][:2] in cont_txt) and ('시즌' in cont_txt) and ('경기' in cont_txt),
           {'cont': cont_txt, 'save': st['title']['save'], 'screens': st['screens']})
        p6 = await shot(page, 'title-save')
        await tap(page, '#tsContinue', 1200)
        await tut_close(page)
        await page.wait_for_timeout(500)
        st = await state(page)
        ok('③ [이어하기] → 타이틀 숨기고 홈 바로 진입(구단명 일치)',
           st['screens']['hub'] and not st['screens']['title'] and st['hubName'].strip()[:2] == st['club']['name'][:2],
           {'hubName': st['hubName'], 'club': st['club']['name'], 'screens': st['screens']})
        p7 = await shot(page, 'hub-continue')

        # ── ④ 홈 → 학교 정보 → 오프닝 다시 보기 → 닫기 시 홈 ───────────
        await tap(page, '.vhInfoBtn', 600)
        has_intro_btn = await page.locator('[data-openintro]').count()
        await tap(page, '[data-openintro]', 900)
        st = await state(page)
        ok('④ 홈 → 학교 정보 → [오프닝 다시 보기] → 오프닝(모드 replay)',
           has_intro_btn > 0 and st['intro']['open'] and st['intro']['mode'] == 'replay', st['intro'])
        await tap(page, '#introSkip', 800)
        st = await state(page)
        ok('④ 다시 보기 닫기 → 홈 유지(창단 화면으로 새지 않음)',
           st['screens']['hub'] and not st['screens']['create'] and not st['screens']['title'] and not st['intro']['open'],
           st['screens'])
        p8 = await shot(page, 'home-after-replay')

        # ── ⑤ [새 야구부 창단] 초기화 확인 ─────────────────────────────
        await page.evaluate("() => { try { localStorage.setItem('kbb5_intro_v1','1'); } catch(e){} }")
        await page.reload(wait_until='load')
        await page.wait_for_timeout(1000)
        await tap(page, '#tsNew', 700)
        st = await state(page)
        ok('⑤ 저장 구단 있음 + [새 야구부 창단] → 초기화 확인 모달',
           st['modal'] and '새 야구부' in st['modalTitle'], {'modal': st['modalTitle']})
        p9 = await shot(page, 'reset-confirm')
        await tap(page, '[data-act="tskeep"]', 600)
        st = await state(page)
        ok('⑤ 초기화 [취소] → 모달 닫히고 타이틀 유지(구단 그대로)',
           (not st['modal']) and st['screens']['title'] and st['title']['save'] is not None, st['screens'])
        await tap(page, '#tsNew', 700)
        await tap(page, '[data-act="tsreset"]', 900)
        st = await state(page)
        gone = await page.evaluate("() => { try { return localStorage.getItem('kbb5_club_v1') === null; } catch(e) { return false; } }")
        ok('⑤ 초기화 [실행] → 세이브 삭제 · 오프닝(create) 시작',
           st['intro']['open'] and st['intro']['mode'] == 'create' and gone and not st['screens']['title'],
           {'intro': st['intro'], 'saveRemoved': gone})
        p10 = await shot(page, 'after-reset-intro')

        # ── ⑥ 뒤로가기: 오프닝 → 학교 선택 / 창단 화면 → 타이틀 ────────
        await page.go_back()
        await page.wait_for_timeout(700)
        st = await state(page)
        ok('⑥ 오프닝에서 뒤로가기 → 학교 선택(#create)으로(동선 유지)',
           st['screens']['create'] and not st['screens']['intro'], st['screens'])
        await page.go_back()
        await page.wait_for_timeout(700)
        st = await state(page)
        ok('⑥ 학교 선택에서 뒤로가기(구단 없음) → 타이틀 화면 복귀',
           st['screens']['title'] and not st['screens']['create'], {'screens': st['screens'], 'title': st['title']['save']})
        p11 = await shot(page, 'back-to-title')
        await page.go_back()
        await page.wait_for_timeout(700)
        st = await state(page)
        ok('⑥ 타이틀에서 뒤로가기 → 게임 종료 확인 모달',
           st['modal'] and '종료' in st['modalTitle'], {'modal': st['modalTitle']})
        await tap(page, '[data-exitno]', 600)
        st = await state(page)
        ok('⑥ [계속하기] → 모달 닫히고 타이틀 유지', (not st['modal']) and st['screens']['title'], st['screens'])

        # ── ⑦ 건너뛰기 경로도 학교 선택으로 ─────────────────────────────
        await tap(page, '#tsNew', 700)
        await tap(page, '#introSkip', 700)
        st = await state(page)
        ok('⑦ 오프닝 [건너뛰기] → 학교 선택(#create)',
           st['screens']['create'] and not st['screens']['intro'], st['screens'])

        # ── 로그 ───────────────────────────────────────────────────────
        errs = [l for l in LOG if l['t'] in ('console', 'pageerror')]
        http = [l for l in LOG if l['t'] == 'http']
        fails = [l for l in LOG if l['t'] == 'reqfail' and 'ERR_ABORTED' not in (l.get('err') or '')]
        ok('콘솔 오류 0 · 페이지 오류 0', len(errs) == 0, errs[:4])
        ok('HTTP≥400 0 · 요청 실패 0', len(http) == 0 and len(fails) == 0, (http + fails)[:4])

        npass = sum(1 for r in RES if r['ok'])
        print('\n=== %d/%d PASS (%d×%d) ===' % (npass, len(RES), W, H), flush=True)
        out = ('/evidence/check_v81_%d.json' if LIVE else '/evidence/check_v81_%d_local.json') % W
        json.dump({'w': W, 'h': H, 'live': LIVE, 'pass': npass, 'total': len(RES), 'res': RES, 'log': LOG},
                  open(ROOT + out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        await ctx.close()
        await br.close()

asyncio.run(main())
