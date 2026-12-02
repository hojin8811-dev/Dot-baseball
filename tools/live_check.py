"""v11 검수 — v10(일러스트 120종·지연 로딩) + v11(22라운드 시즌·가을야구·우승·스트라이크존·MVP/박스).

v11 추가 (시즌·경기 디테일)
  · 구단 허브 **시즌 탭**(11구단 순위·선발 로테이션 5인·오늘의 매치업·가을야구 커트라인)
  · 시즌 경기 시작(라운드·상대·선발 기록) · **미니 스트라이크존**(구종·구속·궤적·착탄점·판정 5색)
  · **고의사구**(수비 작전 메뉴) · **병살타/희생플라이** 판정 · **타구 비거리·타구속도**
  · 경기 종료 **오늘의 MVP 카드 · 박스스코어**(타자/투수 탭)
  · 시즌 저장(localStorage) · 22라운드 완주 → **가을야구 대진표** → **우승 트로피** → 새로고침 유지
  · 폰 세로 390×680 시즌 탭 잘림 0

v10 추가
  · **지연 로딩**: 부팅에는 얼굴 칩(120)+로고만 받고 초상화는 0장 → 상세 모달을 열면 그 선수 초상화만 받는다
  · 리그(AI 10구단 180명) 얼굴이 풀(야수 66·투수 54)에 골고루 퍼졌는지(중복 몰림 0)
  · 일러스트 120종 파일 전부 로드(missing 0 · 404 0) · 야수 풀 66 / 투수 풀 54
  · 라커룸 행 얼굴 칩과 그 선수 상세 모달 초상화가 **같은 그림**인지(1:1) 6명 대조
  · **내 구단 65명(야수 38 · 투수 27)의 얼굴이 서로 하나도 겹치지 않는지(Set 65 = 65)**
  · 1군 28명(야수 18 · 투수 10) 얼굴도 전원 서로 다른지
  · 경기 선수 카드 초상화도 같은 선수면 같은 그림인지


확인 항목
  · 화면 꽉 참: #app 가로가 뷰포트와 같은지(양옆 여백 0), 세로 100dvh, 축소 배율 1(1:1)
  · 창단 1단계(엠블럼 20종) → 2단계 65명 → 구단 허브(라커룸)
  · 라커룸/라인업/상세/뽑기 카드의 **OVR 등급 배지**와 12px 이상 글씨
  · v6 회귀: 라커룸 필터·정렬·1↔2군·라인업·선발 · 대시보드 · 시설 강화 저장 · 9이닝 완주
  · **이적시장 FA**: 28명 풀 · 검색·포지션/정렬 · 상세 모달 · 영입(내 선수 1명 교체) → 65명 유지·자금 차감·저장
  · **이적시장 트레이드**: AI 10구단 180명 · 구단 필터 · 가치 게이지 · 현금 얹기 → 성사 → 내/AI 로스터 맞교환
  · **신인 드래프트**: 스카우트 ★ 연동 풀 36명 · 잠재력 범위 공개 · 3라운드 지명 → 2군 합류 · 65명 유지
  · 새로고침 후 FA·트레이드·드래프트 결과 유지
  · 콘솔 오류 0, 요청 실패 0, 404 0, 문서 넘침 0, 뷰포트 밖 0, 한자 0, 글씨 하한

사용법:
  PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/pw-browsers \\
  LD_LIBRARY_PATH=/workspace/.cache/syslibs/usr/lib/x86_64-linux-gnu \\
  python3 tools/live_check.py [URL]
"""
import asyncio, json, os, re, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8823
TAG = "v11"
VW, VH = 390, 844
PHONE_W, PHONE_H = 390, 680
HANJA = re.compile(r"[\u4e00-\u9fff]")

OVERFLOW_JS = """
  const _app = document.getElementById('app');
  const _ar = _app.getBoundingClientRect();
  const _clip = (el, axis) => {
    let n = el.parentElement;
    while (n && n !== _app) {
      const cs = getComputedStyle(n);
      const ov = axis === 'y' ? cs.overflowY : cs.overflowX;
      if (ov !== 'visible') return true;
      n = n.parentElement;
    }
    return false;
  };
  const _name = el => el.id || (el.tagName + '.' + (typeof el.className === 'string' ? el.className : ''));
  const _overflow = () => {
    const bad = [];
    for (const el of _app.querySelectorAll('*')) {
      const r = el.getBoundingClientRect();
      if (r.width <= 0 || r.height <= 0) continue;
      const outX = r.left < _ar.left - 0.6 || r.right > _ar.right + 0.6;
      const outY = r.top < _ar.top - 0.6 || r.bottom > _ar.bottom + 0.6;
      if (outX && !_clip(el, 'x')) bad.push(_name(el));
      else if (outY && !_clip(el, 'y')) bad.push(_name(el));
    }
    return bad.slice(0, 8);
  };
"""

SCREEN_PROBE = "() => {\n" + OVERFLOW_JS + """
  const app = document.getElementById('app');
  const d = document.documentElement;
  return {
    scale: parseFloat(app.getAttribute('data-scale')) || 1,
    innerW: innerWidth, innerH: innerHeight,
    appRect: [Math.round(_ar.left), Math.round(_ar.top), Math.round(_ar.right), Math.round(_ar.bottom)],
    appW: Math.round(_ar.width), gapL: Math.round(_ar.left), gapR: Math.round(innerWidth - _ar.right),
    appInside: _ar.left >= -0.6 && _ar.top >= -0.6 && _ar.right <= innerWidth + 0.6 && _ar.bottom <= innerHeight + 0.6,
    scrollW: d.scrollWidth, scrollH: d.scrollHeight,
    overflow: _overflow(),
    screens: [...document.querySelectorAll('.screen')].filter(s => !s.classList.contains('hidden')).map(s => s.id),
    imgs: document.images.length,
    broken: [...document.images].filter(i => i.getAttribute('src') && (!i.complete || i.naturalWidth === 0)).map(i => i.getAttribute('src')),
    hanja: (document.body.innerText.match(/[\\u4e00-\\u9fff]/g) || []).length
  };
}
"""

HUB_PROBE = "() => {\n" + OVERFLOW_JS + """
  const d = document.documentElement;
  const box = sel => { const el = document.querySelector(sel); if (!el) return null;
    const r = el.getBoundingClientRect();
    return { top: Math.round(r.top), bottom: Math.round(r.bottom), h: Math.round(r.height), w: Math.round(r.width),
             inside: r.left >= -0.6 && r.top >= -0.6 && r.right <= innerWidth + 0.6 && r.bottom <= innerHeight + 0.6 }; };
  const hub = window.__G.hub, st = window.__G.state;
  return {
    scale: parseFloat(document.getElementById('app').getAttribute('data-scale')) || 1,
    innerW: innerWidth, innerH: innerHeight,
    appW: Math.round(_ar.width), gapL: Math.round(_ar.left), gapR: Math.round(innerWidth - _ar.right),
    appInside: _ar.left >= -0.6 && _ar.top >= -0.6 && _ar.right <= innerWidth + 0.6 && _ar.bottom <= innerHeight + 0.6,
    scrollW: d.scrollWidth, scrollH: d.scrollHeight, overflow: _overflow(),
    screens: [...document.querySelectorAll('.screen')].filter(s => !s.classList.contains('hidden')).map(s => s.id),
    title: document.title,
    header: box('.hubHead'), tabs: box('.hubTabs'), body: box('.hubBody'), foot: box('.lkFoot'),
    game: { started: st.started, over: st.over, inning: st.inning, score: st.score, income: st.income || null },
    broken: [...document.images].filter(i => i.getAttribute('src') && (!i.complete || i.naturalWidth === 0)).map(i => i.getAttribute('src')),
    hanja: (document.body.innerText.match(/[\\u4e00-\\u9fff]/g) || []).length,
    hub: hub, market: window.__G.market, draft: window.__G.draft
  };
}
"""

FONT_PROBE = """() => {
  const fs = sel => {
    const el = document.querySelector(sel);
    if (!el) return 0;
    return Math.round(parseFloat(getComputedStyle(el).fontSize) * 10) / 10;
  };
  return {
    hubName: fs('#hubName'), hubFunds: fs('#hubFunds'), lkTb: fs('.lkTb'),
    lkName: fs('#hubBody .lkRow .l1 b'), lkMeta: fs('#hubBody .lkRow .l2'),
    hubTab: fs('.hubTabs button b'), facName: fs('.fac .fmb b'), facEff: fs('.fac .eff'),
    dashNm: fs('.dClub .nm'), lbOrder: fs('.lbOrder span'),
    pdName: fs('.pdTop .nm'), pdOv: fs('.pdOv b'), pdbLab: fs('.pdb span:first-child'),
    teamName: fs('#awayName'), score: fs('#scoreAway'), inning: fs('#inningTxt'),
    cardName: fs('#pName2'), booth: fs('.brow .txt'), actionLb: fs('.mbtn .lb'),
    scHead: fs('.scHead h2'), mcName: fs('.mc .nm'),
    grd: fs('#hubBody .lkRow .grd'), grdLg: fs('.pdOv .grd'), mkName: fs('#mkList .mkRow .l1 b'),
    mkMeta: fs('#mkList .mkRow .l2'), mkOv: fs('#mkList .mkRow .ov b'), mkTb: fs('.mkTb'),
    drRd: fs('.drHead .rd'), drMeta: fs('.drHead .mt'), gauge: fs('.gTxt'), cardGrd: fs('#cards .grd'),
    atkBadge: fs('#atkBadge'), ctag: fs('#pTag')
  };
}
"""

# v7b — 피아식별(공수 배지 · 카드 라벨 · 토큰 링) 상태
ID_PROBE = """() => {
  const st = window.__G.idState;
  const cs = sel => { const e = document.querySelector(sel); if (!e) return null; const s = getComputedStyle(e);
    return { color: s.color, bg: s.backgroundColor, img: s.backgroundImage.slice(0, 90),
      fs: Math.round(parseFloat(s.fontSize) * 10) / 10, text: e.textContent.trim(),
      h: Math.round(e.getBoundingClientRect().height) }; };
  const card = id => { const e = document.getElementById(id); const s = getComputedStyle(e);
    return { border: s.borderColor, img: s.backgroundImage.slice(0, 70), cls: e.className }; };
  const lg = document.getElementById('idLegend');
  const lgr = lg ? lg.getBoundingClientRect() : null;
  return { st, badge: cs('#atkBadge'), ptag: cs('#pTag'), btag: cs('#bTag'),
    cardPit: card('cardPit'), cardBat: card('cardBat'),
    legend: lg ? { text: lg.textContent.replace(/\\s+/g, ' ').trim(),
      fs: Math.round(parseFloat(getComputedStyle(lg).fontSize) * 10) / 10,
      inside: lgr.left >= -0.6 && lgr.top >= -0.6 && lgr.right <= innerWidth + 0.6 } : null };
}"""


def rgb(s):
    m = re.findall(r"(\d+)", s or "")
    return tuple(int(x) for x in m[:3]) if len(m) >= 3 else (0, 0, 0)


def goldish(c):
    return c[0] >= 140 and c[0] - c[2] >= 45 and c[0] >= c[1]


def grayish(c):
    return c[0] - c[2] <= 40


async def bgm_peak(page, n=10, gap=110):
    """BGM 출력 RMS 최대값 — 8분음표 사이에 0이 찍힐 수 있어 여러 번 읽는다."""
    best = 0.0
    for _ in range(n):
        best = max(best, await page.evaluate("() => __G.bgm.level"))
        await page.wait_for_timeout(gap)
    return round(best, 5)

FONT_MIN = {
    "hubName": 14, "hubFunds": 14, "lkTb": 12, "lkName": 12.5, "lkMeta": 9,
    "hubTab": 12.5, "facName": 12, "facEff": 10, "dashNm": 15, "lbOrder": 9.5,
    "pdName": 15, "pdOv": 18, "pdbLab": 9.5,
    "teamName": 12, "score": 26, "inning": 11, "cardName": 12.5, "booth": 11,
    "actionLb": 13, "scHead": 18, "mcName": 11,
    "grd": 11.5, "grdLg": 13, "mkName": 12, "mkMeta": 9, "mkOv": 14, "mkTb": 11.5,
    "drRd": 15, "drMeta": 9, "gauge": 9.5, "cardGrd": 12,
    "atkBadge": 8.5, "ctag": 8.5,
}

GRADE_CASES = {90: "S", 95: "S", 89: "A", 80: "A", 79: "B", 70: "B",
               69: "C", 60: "C", 59: "D", 50: "D", 49: "E", 20: "E"}


def font_fail(f):
    return {k: [f.get(k, 0), v] for k, v in FONT_MIN.items() if 0 < f.get(k, 0) < v}


def avg(rows, key="ovr"):
    return round(sum(r[key] for r in rows) / max(1, len(rows)), 1)


async def new_page(browser, target, vw, vh, errs, failed, bad_resp):
    ctx = await browser.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=2.625)
    page = await ctx.new_page()
    page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.on("response", lambda r: bad_resp.append(f"{r.status} {r.url}") if r.status >= 400 else None)
    await page.goto(target, wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=25000)
    await page.wait_for_timeout(700)
    return ctx, page


async def draw_all(page, positions=("SS", "3B")):
    """창단 2단계 — 4개 뽑기 + 추가 야수 포지션 선택."""
    await page.click('[data-act="d16"]')
    await page.wait_for_timeout(150)
    n16 = await page.evaluate("() => document.querySelectorAll('#wzStages .stg:nth-child(1) .mc').length")
    grades16 = await page.evaluate("() => [...document.querySelectorAll('#wzStages .stg:nth-child(1) .mc')].map(c => c.querySelector('.grd') ? c.querySelector('.grd').textContent : '')")
    await page.click('[data-act="r16"]')
    await page.wait_for_timeout(200)
    n16b = await page.evaluate("() => document.querySelectorAll('#wzStages .stg:nth-child(1) .mc').length")
    reroll_off = await page.evaluate("() => document.querySelector('[data-act=\"r16\"]').disabled")
    for pos in positions:
        await page.click(f'[data-xpos="{pos}"]')
        await page.wait_for_timeout(80)
    await page.click('[data-act="dx"]')
    await page.wait_for_timeout(150)
    nx = await page.evaluate("() => document.querySelectorAll('#wzStages .stg:nth-child(2) .mc').length")
    await page.click('[data-act="dp"]')
    await page.wait_for_timeout(150)
    np_ = await page.evaluate("() => document.querySelectorAll('#wzStages .stg:nth-child(3) .mc').length")
    await page.click('[data-act="d2"]')
    await page.wait_for_timeout(180)
    await page.click('[data-act="t2"]')
    await page.wait_for_timeout(200)
    nr2 = await page.evaluate("() => document.querySelectorAll('#wzStages .stg:nth-child(4) .mc').length")
    await page.click('[data-act="t2"]')
    await page.wait_for_timeout(120)
    return {"n16": n16, "n16b": n16b, "rerollOff": reroll_off, "nextra": nx, "npit": np_, "nr2": nr2,
            "grades": grades16}


async def create_club(page, name="한강 청룡", abbr="HOT", logo="logos/logo_12"):
    await page.click('[data-act="rname"]')
    await page.wait_for_timeout(120)
    rnd = await page.evaluate("() => [document.getElementById('cwName').value, document.getElementById('cwAbbr').value]")
    await page.fill("#cwName", name)
    await page.fill("#cwAbbr", abbr)
    await page.click(f'[data-logo="{logo}"]')
    await page.click('[data-color="#a82430"]')
    await page.wait_for_timeout(120)
    await page.click('[data-act="next"]')
    await page.wait_for_timeout(250)
    dr = await draw_all(page)
    cnt = await page.evaluate("() => window.__G.wizard.count")
    await page.click('[data-act="make"]')
    await page.wait_for_timeout(600)
    return rnd, dr, cnt


async def balance(page):
    return await page.evaluate("""() => {
      const a = __G.clubLevel(1), b = __G.clubLevel(2);
      const avg = x => Math.round(x.reduce((s, p) => s + p.ovr, 0) / x.length * 10) / 10;
      const pots = b.map(p => p.pot);
      return { n1: a.length, n2: b.length, avg1: avg(a), avg2: avg(b),
        min1: Math.min(...a.map(p => p.ovr)), max1: Math.max(...a.map(p => p.ovr)),
        min2: Math.min(...b.map(p => p.ovr)), max2: Math.max(...b.map(p => p.ovr)),
        stars: a.filter(p => p.ovr >= 64).length,
        potMin: Math.min(...pots), potMax: Math.max(...pots),
        top1: a.slice().sort((x, y) => y.ovr - x.ovr).slice(0, 2).map(p => [p.name, p.ovr]) };
    }""")


LEAGUE_PROBE = """() => Object.entries(__G.teams).filter(([k]) => k !== 'me').map(([k, t]) => {
  const all = t.lineup.concat(t.bench, t.rotation, t.bullpen);
  return [k, Math.round(all.reduce((s, p) => s + p.ovr, 0) / all.length * 10) / 10];
})"""

GRADE_PROBE = """() => {
  const bad = [], seen = [];
  const check = (root, sel) => {
    [...document.querySelectorAll(root + ' ' + sel)].forEach(el => {
      const ov = el.querySelector('.ov b, .r1 b, .ovr');
      const g = el.querySelector('.grd');
      if (!ov || !g) { bad.push((ov ? ov.textContent : '?') + ':nograde'); return; }
      const want = __G.ovrGrade(Number(ov.textContent.replace(/[^0-9]/g, '')));
      if (g.textContent !== want) bad.push(ov.textContent + ':' + g.textContent + '!' + want);
      seen.push(g.textContent);
    });
  };
  check('#hubBody', '.lkRow');
  return { bad: bad.slice(0, 6), n: seen.length, kinds: [...new Set(seen)].sort() };
}"""


def roster_names(cls):
    return [p["name"] for p in cls]


async def main_pass(browser, target, errs, failed, bad_resp):
    ctx, page = await new_page(browser, target, VW, VH, errs, failed, bad_resp)
    ok = {}

    # ── 0. v10 지연 로딩 — 부팅에는 얼굴 칩(120)+로고만 받고 초상화는 0장
    boot = await page.evaluate("""() => {
      const e = performance.getEntriesByType('resource').filter(x => x.name.includes('/assets/'));
      const MB = a => Math.round(a.reduce((s, x) => s + (x.transferSize || x.decodedBodySize || 0), 0) / 1048576 * 100) / 100;
      const chips = e.filter(x => /\\/players\\/f_/.test(x.name));
      const ports = e.filter(x => /\\/players\\/p_\\d|portrait_/.test(x.name));
      return { bootFiles: __G.arts.bootFiles, bootPortraits: __G.arts.bootPortraits, pending: __G.arts.pending,
               chips: chips.length, ports: ports.length, files: e.length,
               MB: MB(e), chipMB: MB(chips), portMB: MB(ports) };
    }""")
    await page.wait_for_timeout(200)
    print(f"[main] boot lazy {json.dumps(boot)}", flush=True)
    ok["lazyboot"] = (boot["bootPortraits"] == 0 and boot["pending"] == 120 and boot["ports"] == 0
                      and boot["chips"] == 120)

    # ── 1. 창단 1단계
    scr = await page.evaluate(SCREEN_PROBE)
    wiz = await page.evaluate("() => ({step: __G.wizard.step, cells: document.querySelectorAll('.lgCell').length, loaded: [...document.querySelectorAll('.lgCell img')].filter(i => i.naturalWidth > 0).length})")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_create.png"))
    print(f"[main] create screens={scr['screens']} logos={wiz['cells']}/{wiz['loaded']} hanja={scr['hanja']} broken={scr['broken']}", flush=True)
    ok["create"] = (wiz["cells"] == 20 and wiz["loaded"] == 20 and scr["hanja"] == 0
                    and scr["appInside"] and abs(scr["appW"] - VW) <= 1
                    and abs(scr["gapL"]) <= 1 and abs(scr["gapR"]) <= 1
                    and scr["scale"] == 1 and not scr["overflow"] and not scr["broken"])

    # ── 2. 창단 2단계 65명 → 허브(라커룸) 자동 진입
    rnd, dr, cnt = await create_club(page)
    club = await page.evaluate("() => __G.club")
    hub = await page.evaluate(HUB_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_locker.png"))
    print(f"[main] draw {json.dumps(dr, ensure_ascii=False)} count={cnt} random={rnd}", flush=True)
    print(f"[main] hub screens={hub['screens']} tab={hub['hub']['tab']} rows={len(hub['hub']['rows'])} funds={hub['hub']['funds']}", flush=True)
    print(f"[main] header={hub['header']} tabs={hub['tabs']} body={hub['body']}", flush=True)
    ok["draw"] = (dr["n16"] == 16 and dr["n16b"] == 16 and dr["rerollOff"] and dr["nextra"] == 2
                  and dr["npit"] == 10 and dr["nr2"] == 37 and cnt == 65
                  and len(dr["grades"]) == 16 and all(len(g) == 1 for g in dr["grades"]))
    ok["club"] = (club["total"] == 65 and club["r1b"] == 18 and club["r1p"] == 10
                  and club["r2b"] == 20 and club["r2p"] == 17 and len(club["lineup"]) == 9
                  and club["bench"] == 9 and club["bullpen"] == 9 and bool(club["starter"]))
    ok["hub"] = (hub["screens"] == ["hub"] and hub["hub"]["tab"] == "locker" and len(hub["hub"]["rows"]) == 28
                 and hub["hub"]["funds"] == 50 and hub["header"]["inside"] and hub["tabs"]["inside"]
                 and abs(hub["tabs"]["bottom"] - VH) <= 2 and not hub["overflow"] and hub["hanja"] == 0
                 and not hub["broken"] and abs(hub["appW"] - VW) <= 1)
    bgm_hub = await page.evaluate("() => __G.bgm")
    lvl_hub = await bgm_peak(page, n=6)
    print(f"[main] bgm hub={json.dumps(bgm_hub, ensure_ascii=False)} peak={lvl_hub}", flush=True)
    ok["bgmhub"] = (bgm_hub["mode"] == "hub" and bgm_hub["playing"] and bgm_hub["state"] == "running"
                    and bgm_hub["timer"] and lvl_hub > .0004)

    # 라커룸 행 — 나이 · 현재/잠재 · 연봉 · 투타 + 등급 배지
    row0 = hub["hub"]["rows"][0]
    row_txt = await page.evaluate("() => document.querySelector('#hubBody .lkRow').innerText")
    gprobe = await page.evaluate(GRADE_PROBE)
    gcases = await page.evaluate("(cases) => cases.map(([v, want]) => [v, __G.ovrGrade(v), want])",
                                 [[k, v] for k, v in GRADE_CASES.items()])
    print(f"[main] locker row0={json.dumps(row0, ensure_ascii=False)} text={row_txt!r}", flush=True)
    print(f"[main] locker grades {json.dumps(gprobe, ensure_ascii=False)} thresholds {gcases}", flush=True)
    ok["rowdata"] = (all(row0.get(k) is not None for k in ("age", "ovr", "pot", "sal", "bt"))
                     and "세" in row_txt and "억" in row_txt and "투" in row_txt)
    ok["grade"] = (not gprobe["bad"] and gprobe["n"] == 28
                   and all(g == w for _, g, w in gcases))

    # ── 3. 밸런스 (창단 1·2군 · AI 10구단)
    bal = await balance(page)
    league = await page.evaluate(LEAGUE_PROBE)
    print(f"[main] balance {json.dumps(bal, ensure_ascii=False)}", flush=True)
    print(f"[main] league {json.dumps(league)}", flush=True)
    ok["balance"] = (50 <= bal["avg1"] <= 65 and 1 <= bal["stars"] <= 2
                     and bal["min1"] >= 48 and bal["max1"] <= 72
                     and 38 <= bal["avg2"] <= 55 and bal["min2"] >= 36 and bal["max2"] <= 56
                     and 68 <= bal["potMin"] <= 92 and bal["potMax"] <= 92 and bal["potMax"] >= 85)
    lo = min(v for _, v in league)
    hi = max(v for _, v in league)
    ok["league"] = (58 <= lo <= 64 and 68 <= hi <= 76)

    # ── 4. 선수 상세 모달 (야수 행에서) + 등급 배지 2개
    await page.click('[data-f="SS"]')
    await page.wait_for_timeout(250)
    await page.click("#hubBody .lkRow .det")
    await page.wait_for_timeout(400)
    det = await page.evaluate("""() => ({d: __G.detail,
      bars: document.querySelectorAll('.pdBars .pdb').length,
      ov: document.querySelectorAll('.pdOv b').length,
      grades: [...document.querySelectorAll('.pdOv .grd')].map(e => [e.textContent, Math.round(parseFloat(getComputedStyle(e).fontSize) * 10) / 10]),
      season: (document.querySelector('.pdSeason') || {}).innerText || '',
      port: (() => { const i = document.querySelector('.pdPort'); return i ? i.naturalWidth : 0; })(),
      slots: document.querySelectorAll('.pdSlots button').length})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_detail.png"))
    print(f"[main] detail {json.dumps(det, ensure_ascii=False)}", flush=True)
    fnt = await page.evaluate(FONT_PROBE)
    print(f"[main] detail fonts {json.dumps({k: fnt[k] for k in ('pdName','pdOv','pdbLab','grdLg')}, ensure_ascii=False)}", flush=True)
    ok["detail"] = (det["d"]["open"] and det["d"]["tier"] == 1 and det["bars"] == 6 and det["ov"] == 2
                    and "시즌 성적" in det["season"] and det["port"] > 0 and det["slots"] == 9
                    and det["d"]["pot"] >= det["d"]["ovr"] and det["d"]["age"] >= 18
                    and len(det["grades"]) == 2
                    and det["grades"][0][0] == det["d"]["grade"])

    # 모달에서 2군 말소 → 콜업 왕복
    nm = det["d"]["name"]
    await page.click('[data-pd="down"]')
    await page.wait_for_timeout(350)
    d2 = await page.evaluate("() => __G.detail")
    await page.click('[data-pd="up"]')
    await page.wait_for_timeout(350)
    d3 = await page.evaluate("() => __G.detail")
    print(f"[main] detail move {nm}: tier {det['d']['tier']} → {d2['tier']} → {d3['tier']}", flush=True)
    ok["detailmove"] = (d2["tier"] == 2 and d3["tier"] == 1 and d2["pid"] == d3["pid"])

    # 모달에서 타순 지정
    await page.click('[data-pd="slot:2"]')
    await page.wait_for_timeout(300)
    ln = await page.evaluate("() => __G.club.lineupNames")
    await page.click("#mClose")
    await page.wait_for_timeout(200)
    print(f"[main] slot assign → {ln[2]}", flush=True)
    ok["slotset"] = ln[2] == nm
    await page.click('[data-f="all"]')
    await page.wait_for_timeout(200)

    # ── 4b. v9 선수 일러스트 — 70종 로드 · 얼굴 칩 ↔ 초상화 1:1 · 65명 전원 고유
    lazy_before = await page.evaluate("() => ({loaded: __G.arts.loaded, pending: __G.arts.pending})")
    await page.evaluate("() => __G.arts.ensure()")          # 초상화 120장을 모두 받아 본다(404·실패 0 확인)
    await page.wait_for_timeout(300)
    arts = await page.evaluate("() => ({bat: __G.arts.bat, pit: __G.arts.pit, pairs: __G.arts.pairs, missing: __G.arts.missing, loaded: __G.arts.loaded})")
    pair_map = {f: p for f, p in arts["pairs"]}
    pairs_ok = []
    for i in range(6):
        row = page.locator("#hubBody .lkRow").nth(i)
        name_i = (await row.locator(".l1 b").inner_text()).strip()
        chip = (await row.locator("img").get_attribute("src")) or ""
        await row.locator(".det").click()
        await page.wait_for_timeout(330)
        port = await page.evaluate("() => { const i = document.querySelector('.pdPort'); return i ? {src: i.getAttribute('src') || '', w: i.naturalWidth, name: __G.detail.name} : null; }")
        await page.click("#mClose")
        await page.wait_for_timeout(230)
        chip_k = chip.replace("assets/", "").replace(".png", "")
        port_k = (port["src"] if port else "").replace("assets/", "").replace(".png", "")
        pairs_ok.append(pair_map.get(chip_k) == port_k and bool(port) and port["w"] > 0 and port["name"] == name_i)
    chips1 = await page.evaluate("() => [...document.querySelectorAll('#hubBody .lkRow > img')].map(i => i.getAttribute('src'))")
    await page.click('[data-f="P"]')
    await page.wait_for_timeout(300)
    chips_p = await page.evaluate("() => [...document.querySelectorAll('#hubBody .lkRow > img')].map(i => i.getAttribute('src'))")
    await page.click('[data-f="all"]')
    await page.wait_for_timeout(200)
    d1 = len(set(chips1))
    dp = len(set(chips_p))
    pit_keys = [f for f, _ in arts["pairs"][arts["bat"]:]]
    pit_only = all((c or "").replace("assets/", "").replace(".png", "") in pit_keys for c in chips_p)
    # 내 구단 65명(야수 38 · 투수 27) 얼굴이 전부 서로 다른지
    # 야수 풀과 투수 풀은 art 번호가 따로 논다 → 'B:'/'P:' 접두어로 얼굴을 구분해 센다
    clubkeys = await page.evaluate("""() => __G.clubLevel(1,'all').concat(__G.clubLevel(2,'all'))
        .map(p => (p.pos === 'P' ? 'P:' : 'B:') + p.art)""")
    u65 = len(set(clubkeys))
    n_bat = len(await page.evaluate("() => __G.clubLevel(1,'all').concat(__G.clubLevel(2,'all')).filter(p => p.pos !== 'P')"))
    n_pit = len(clubkeys) - n_bat
    print(f"[main] v10 arts bat={arts['bat']} pit={arts['pit']} missing={arts['missing']} pairs={pairs_ok} lazy={json.dumps(lazy_before)} loaded={arts['loaded']}", flush=True)
    print(f"[main] v9 faces locker28 distinct={d1}/28 · pitchers distinct={dp}/10 pool_ok={pit_only}", flush=True)
    print(f"[main] v9 club arts {len(clubkeys)}명(야수 {n_bat}·투수 {n_pit}) 고유 얼굴={u65}", flush=True)
    ok["artpool"] = (arts["bat"] == 66 and arts["pit"] == 54 and len(arts["pairs"]) == 120
                     and not arts["missing"] and arts["loaded"] == 120)
    ok["artmatch"] = all(pairs_ok) and len(pairs_ok) == 6
    ok["artspread"] = (len(chips1) == 28 and d1 == 28 and len(chips_p) == 10 and dp == 10 and pit_only)
    ok["artunique65"] = (len(clubkeys) == 65 and n_bat == 38 and n_pit == 27 and u65 == 65)

    # ── 4c. v10 리그 얼굴 분포 — AI 10구단 180명이 풀(야수 66·투수 54)에 골고루 퍼졌는지
    league = await page.evaluate("""() => {
      const my = __G.state.my;
      const bat = [], pit = [];
      Object.entries(__G.teams).filter(([k]) => k !== my).forEach(([k, t]) =>
        t.lineup.concat(t.bench, t.rotation, t.bullpen).forEach(p => (p.role ? pit : bat).push(p.art)));
      const dist = a => { const c = {}; a.forEach(i => c[i] = (c[i] || 0) + 1); return c; };
      const db = dist(bat), dp = dist(pit);
      return { nBat: bat.length, nPit: pit.length, batKinds: Object.keys(db).length, pitKinds: Object.keys(dp).length,
               batMax: Math.max(...Object.values(db)), pitMax: Math.max(...Object.values(dp)) };
    }""")
    print(f"[main] v10 league faces {json.dumps(league)}", flush=True)
    ok["artleague"] = (league["nBat"] + league["nPit"] == 180 and league["batKinds"] >= 60
                       and league["pitKinds"] >= 50 and league["batMax"] <= 4 and league["pitMax"] <= 3)

    # ── 5. 라커룸 필터 · 정렬 · 1↔2군 교환
    await page.click('[data-lsub="1"]')
    await page.wait_for_timeout(200)
    await page.click('[data-f="P"]')
    await page.wait_for_timeout(250)
    rp = await page.evaluate("() => document.querySelectorAll('#hubBody .lkRow').length")
    await page.click('[data-f="C"]')
    await page.wait_for_timeout(200)
    rc = await page.evaluate("() => document.querySelectorAll('#hubBody .lkRow').length")
    await page.click('[data-f="all"]')
    await page.wait_for_timeout(150)
    await page.click('[data-sort="pot"]')
    await page.wait_for_timeout(250)
    pots = await page.evaluate("() => __G.hub.rows.map(p => p.pot)")
    await page.click('[data-sort="age"]')
    await page.wait_for_timeout(250)
    ages = await page.evaluate("() => __G.hub.rows.map(p => p.age)")
    await page.click('[data-sort="ovr"]')
    await page.wait_for_timeout(200)
    before = await page.evaluate("() => __G.club")
    out_name = before["lineupNames"][3]
    await page.locator("#hubBody .lkRow", has_text=out_name).first.locator(".mv2").click()
    await page.wait_for_timeout(400)
    after = await page.evaluate("() => __G.club")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_swap.png"))
    print(f"[main] filter P={rp} C={rc} pots={pots[:5]} ages={ages[:5]}", flush=True)
    print(f"[main] swap '{out_name}' → {after['lineupNames'][3]} counts=({after['r1b']},{after['r1p']},{after['r2b']},{after['r2p']})", flush=True)
    ok["filters"] = (rp == 10 and rc == 2 and pots == sorted(pots, reverse=True) and ages == sorted(ages))
    ok["swap"] = (out_name in before["lineupNames"] and out_name not in after["lineupNames"]
                  and (after["r1b"], after["r1p"], after["r2b"], after["r2p"]) == (18, 10, 20, 17)
                  and sorted(after["lineup"]) == sorted(["C", "1B", "2B", "3B", "SS", "LF", "CF", "RF", "DH"]))

    # ── 6. 라인업(타순 교체 · ▲▼ · 선발 투수)
    await page.click('[data-lsub="3"]')
    await page.wait_for_timeout(300)
    lnrows = await page.evaluate("() => document.querySelectorAll('#hubBody .lkRow').length")
    l0 = await page.evaluate("() => __G.club.lineupNames")
    await page.locator("#hubBody .lkRow .l1 b[data-pick]").nth(2).click()
    await page.wait_for_timeout(300)
    picker = await page.evaluate("() => document.querySelectorAll('#pickList .lkRow').length")
    target_row = page.locator("#pickList .lkRow").nth(3)
    picked = (await target_row.inner_text()).split("\n")[0].strip()
    await target_row.click()
    await page.wait_for_timeout(350)
    await page.click('[data-mv="0:1"]')
    await page.wait_for_timeout(250)
    arm_before = await page.evaluate("() => __G.club.starter")
    armCell = page.locator("#hubBody .armCell").nth(2)
    arm_pick = (await armCell.inner_text()).split("\n")[0].strip()
    await armCell.click()
    await page.wait_for_timeout(300)
    l1 = await page.evaluate("() => ({names: __G.club.lineupNames, starter: __G.club.starter})")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_lineup.png"))
    print(f"[main] lineup rows={lnrows} pick={picker} '{picked}' → 3번 · move · starter {arm_before} → {l1['starter']}", flush=True)
    print(f"[main] lineup names {l1['names']}", flush=True)
    ok["lineup"] = (lnrows == 9 and picker == 18 and l1["names"][2] == picked
                    and l1["names"][1] == l0[0] and l1["starter"] != arm_before and l1["starter"] == arm_pick)

    # ── 7. 새로고침 → 저장 유지
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=20000)
    await page.wait_for_timeout(700)
    hub2 = await page.evaluate(HUB_PROBE)
    cl2 = await page.evaluate("() => __G.club")
    print(f"[main] reload screens={hub2['screens']} tab={hub2['hub']['tab']} name={cl2['name']} funds={hub2['hub']['funds']} lineup={cl2['lineupNames'][:3]}", flush=True)
    ok["persist"] = (hub2["screens"] == ["hub"] and cl2["name"] == "한강 청룡" and cl2["logo"] == "logos/logo_12"
                     and cl2["lineupNames"] == l1["names"] and cl2["starter"] == l1["starter"]
                     and cl2["total"] == 65 and hub2["hub"]["funds"] == 50)

    # ── 8. 대시보드
    await page.click('[data-tab="dash"]')
    await page.wait_for_timeout(350)
    dash = await page.evaluate("""() => ({tab: __G.hub.tab,
      club: !!document.querySelector('.dClub'), power: document.querySelectorAll('.pw span').length,
      rivals: document.querySelectorAll('.rv').length, play: !!document.querySelector('.hubBody .go'),
      order: document.querySelectorAll('.lbOrder span').length, ranks: document.querySelectorAll('.lbRank .rr').length})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_dash.png"))
    print(f"[main] dash {json.dumps(dash, ensure_ascii=False)}", flush=True)
    fnt = await page.evaluate(FONT_PROBE)
    print(f"[main] dash fonts {json.dumps({k: fnt[k] for k in ('dashNm','lbOrder')}, ensure_ascii=False)}", flush=True)
    ok["dash"] = (dash["tab"] == "dash" and dash["club"] and dash["power"] == 4 and dash["rivals"] == 10
                  and dash["play"] and dash["order"] == 9 and dash["ranks"] == 5)

    # ── 9. 구단운영 — 시설 레벨업(자금 차감)
    await page.click('[data-tab="ops"]')
    await page.wait_for_timeout(350)
    ops = await page.evaluate("""() => ({cards: document.querySelectorAll('.fac').length,
      stars: document.querySelectorAll('.fac .stars').length,
      funds: __G.hub.funds, stad: __G.hub.fac.stad,
      ups: document.querySelectorAll('.fac .up').length,
      menus: document.querySelectorAll('.opsGo .big').length})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_ops.png"))
    await page.click('[data-up="stad"]')
    await page.wait_for_timeout(400)
    ops2 = await page.evaluate("""() => ({funds: __G.hub.funds, stad: __G.hub.fac.stad,
      stored: JSON.parse(localStorage.getItem('kbb5_club_v1')).funds,
      storedStad: JSON.parse(localStorage.getItem('kbb5_club_v1')).fac.stad})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_ops_up.png"))
    print(f"[main] ops {json.dumps(ops, ensure_ascii=False)} → {json.dumps(ops2)}", flush=True)
    fnt = await page.evaluate(FONT_PROBE)
    print(f"[main] ops fonts {json.dumps({k: fnt[k] for k in ('facName','facEff')}, ensure_ascii=False)}", flush=True)
    ok["ops"] = (ops["cards"] == 6 and ops["stars"] == 6 and ops["ups"] == 6 and ops["funds"] == 50
                 and ops["menus"] == 2
                 and ops2["stad"] == ops["stad"] + 1 and ops2["funds"] == 39
                 and ops2["stored"] == 39 and ops2["storedStad"] == ops2["stad"])

    # ── 10. 새로고침 → 시설 저장 유지
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=20000)
    await page.wait_for_timeout(600)
    hub3 = await page.evaluate("() => __G.hub")
    print(f"[main] reload after ops funds={hub3['funds']} stad={hub3['fac']['stad']} tab={hub3['tab']}", flush=True)
    ok["opspersist"] = (hub3["funds"] == 39 and hub3["fac"]["stad"] == 3)

    # ── 11. 이적시장 — FA 자유계약 (검색 · 필터 · 정렬 · 상세 · 영입)
    await page.click('[data-tab="ops"]')
    await page.wait_for_timeout(300)
    await page.click('[data-act="market"]')
    await page.wait_for_timeout(500)
    mk0 = await page.evaluate("() => __G.market")
    fa_n = await page.evaluate("() => document.querySelectorAll('#mkList .mkRow').length")
    fa_names = await page.evaluate("() => __G.faList().map(p => p.name)")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_market_fa.png"))
    fnt = await page.evaluate(FONT_PROBE)
    print(f"[main] market {json.dumps(mk0, ensure_ascii=False)} rows={fa_n} fonts={json.dumps({k: fnt[k] for k in ('mkName','mkMeta','mkOv','mkTb')}, ensure_ascii=False)}", flush=True)
    await page.click('[data-mkp="P"]')
    await page.wait_for_timeout(250)
    fa_p = await page.evaluate("() => document.querySelectorAll('#mkList .mkRow').length")
    await page.click('[data-mkp="all"]')
    await page.wait_for_timeout(150)
    await page.click('[data-mks="val"]')
    await page.wait_for_timeout(250)
    fees = await page.evaluate("() => [...document.querySelectorAll('#mkList .mkRow')].map(r => parseFloat(r.querySelector('.l2 b').textContent))")
    await page.click('[data-mks="ovr"]')
    await page.wait_for_timeout(200)
    await page.fill("#mkQ", fa_names[0])
    await page.wait_for_timeout(300)
    fa_search = await page.evaluate("() => [...document.querySelectorAll('#mkList .mkRow .l1 b')].map(e => e.textContent)")
    await page.fill("#mkQ", "")
    await page.wait_for_timeout(250)
    fa_rows_back = await page.evaluate("() => document.querySelectorAll('#mkList .mkRow').length")
    await page.click("#mkList .mkRow .det")
    await page.wait_for_timeout(400)
    mkdet = await page.evaluate("""() => ({d: __G.detail, ov: document.querySelectorAll('.pdOv .grd').length,
      act: document.querySelectorAll('.pdActs .pdBtn').length})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_market_fa_detail.png"))
    await page.click("#mClose")
    await page.wait_for_timeout(350)
    fa_rows_back2 = await page.evaluate("() => document.querySelectorAll('#mkList .mkRow').length")
    pick_fa = await page.evaluate("""() => { const f = __G.faList().filter(p => p.fee <= __G.market.funds - 1).sort((a, b) => a.fee - b.fee)[0];
      return {fid: f.fid, name: f.name, fee: f.fee, ovr: f.ovr}; }""")
    funds_a = await page.evaluate("() => __G.hub.funds")
    await page.click(f'[data-mkfa="{pick_fa["fid"]}"]')
    await page.wait_for_timeout(400)
    sign_c = await page.evaluate("() => document.querySelectorAll('[data-mksign]').length")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_market_sign.png"))
    await page.click('[data-mksign]')
    await page.wait_for_timeout(600)
    after_fa = await page.evaluate("""() => ({funds: __G.hub.funds, total: __G.rosterTotal(),
      market: __G.market, stored: JSON.parse(localStorage.getItem('kbb5_club_v1')).faTaken.length,
      names: __G.clubLevel(1).concat(__G.clubLevel(2)).map(p => p.name)})""")
    print(f"[main] fa filter P={fa_p} fees_sorted={fees} search={fa_search} back={fa_rows_back}/{fa_rows_back2}", flush=True)
    print(f"[main] fa sign {json.dumps(pick_fa, ensure_ascii=False)} cands={sign_c} → funds {funds_a}→{after_fa['funds']} total={after_fa['total']}", flush=True)
    ok["fa"] = (mk0["tab"] == "fa" and fa_n == 28 and fa_p == 12 and fees == sorted(fees, reverse=True)
                and fa_search == [fa_names[0]] and fa_rows_back == 28 and fa_rows_back2 == 28
                and mkdet["d"]["open"] and mkdet["ov"] == 2 and mkdet["act"] == 0
                and sign_c > 0 and after_fa["total"] == 65
                and abs(after_fa["funds"] - (funds_a - pick_fa["fee"])) < .05
                and after_fa["market"]["faLeft"] == 27 and after_fa["stored"] == 1
                and pick_fa["name"] in after_fa["names"])
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_market_after_fa.png"))

    # ── 12. 이적시장 — 트레이드 (구단 필터 · 가치 게이지 · 현금 · 성사 · 로스터 맞교환)
    await page.click('[data-mk="trade"]')
    await page.wait_for_timeout(500)
    tr_n = await page.evaluate("() => document.querySelectorAll('#mkList .mkRow').length")
    await page.click('[data-mkt="che"]')
    await page.wait_for_timeout(300)
    tr_che = await page.evaluate("() => document.querySelectorAll('#mkList .mkRow').length")
    tr_che_club = await page.evaluate("() => [...new Set([...document.querySelectorAll('#mkList .mkRow .lg2')].map(e => e.textContent))]")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_market_trade.png"))
    await page.click('[data-mkt="all"]')
    await page.wait_for_timeout(300)
    plan = await page.evaluate("""() => {
      const mine = __G.clubLevel(2).map(p => ({name: p.name, pid: p.pid, val: __G.marketValue(p)})).sort((a, b) => b.val - a.val)[0];
      const funds = __G.market.funds;
      const t = __G.tradeList().filter(x => x.ask <= mine.val + Math.min(12, funds - 2)).sort((a, b) => b.ask - a.ask)[0];
      return {mine, t, funds};
    }""")
    print(f"[main] trade rows={tr_n} che={tr_che}/{tr_che_club} plan={json.dumps(plan, ensure_ascii=False)}", flush=True)
    tname = plan["t"]["name"]
    await page.click(f'[data-mktr="{plan["t"]["team"]}:{plan["t"]["name"]}:{plan["t"]["num"]}"]')
    await page.wait_for_timeout(450)
    build = await page.evaluate("""() => ({box: (() => { const r = document.querySelector('.mBox').getBoundingClientRect();
        return r.left >= -0.6 && r.top >= -0.6 && r.right <= innerWidth + 0.6 && r.bottom <= innerHeight + 0.6; })(),
      mine: document.querySelectorAll('#mBody [data-mkmy]').length,
      pct: (document.querySelector('.gTxt .p') || {}).textContent || ''})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_trade_builder.png"))
    await page.click('[data-mklv="2"]')
    await page.wait_for_timeout(250)
    await page.locator("#mBody [data-mkmy]", has_text=plan["mine"]["name"]).first.click()
    await page.wait_for_timeout(300)
    pct0 = await page.evaluate("() => parseInt((document.querySelector('.gTxt .p') || {}).textContent || '0')")
    cash_clicks = 0
    while pct0 < 100 and cash_clicks < 26:
        disabled = await page.evaluate("() => (document.querySelector('[data-mkcash=\"1\"]') || {}).disabled")
        if disabled:
            break
        await page.click('[data-mkcash="1"]')
        await page.wait_for_timeout(140)
        cash_clicks += 1
        pct0 = await page.evaluate("() => parseInt((document.querySelector('.gTxt .p') || {}).textContent || '0')")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_trade_gauge.png"))
    await page.evaluate("() => { const b = document.getElementById('mBody'); if (b) b.scrollTop = 0; }")
    await page.wait_for_timeout(150)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_trade_gauge_top.png"))
    await page.click('[data-mkgo="1"]')
    await page.wait_for_timeout(700)
    res = await page.evaluate("""() => ({title: document.getElementById('mTitle').textContent,
      deal: JSON.parse(localStorage.getItem('kbb5_club_v1')).deals.slice(-1)[0],
      total: __G.rosterTotal(), funds: __G.hub.funds,
      mineNames: __G.clubLevel(1).concat(__G.clubLevel(2)).map(p => p.name)})""")
    ai_names = await page.evaluate("(k) => __G.playersOf(k)", plan["t"]["team"])
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_trade_done.png"))
    print(f"[main] trade builder {json.dumps(build, ensure_ascii=False)} pct0={pct0} cash_clicks={cash_clicks}", flush=True)
    print(f"[main] trade result {json.dumps(res, ensure_ascii=False)[:300]}", flush=True)
    ok["trade"] = (tr_n == 180 and tr_che == 18 and tr_che_club == ["CHE"] and build["mine"] == 65
                   and build["box"] and pct0 >= 100 and "성사" in res["title"]
                   and tname in res["mineNames"] and plan["mine"]["name"] in ai_names
                   and res["total"] == 65
                   and abs(res["funds"] - (plan["funds"] - res["deal"]["cash"])) < .05)

    # ── 13. 새로고침 → FA · 트레이드 유지
    await page.evaluate("() => __G.closeModal()")
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=20000)
    await page.wait_for_timeout(700)
    per = await page.evaluate("""() => ({funds: __G.hub.funds, total: __G.rosterTotal(), market: __G.market,
      names: __G.clubLevel(1).concat(__G.clubLevel(2)).map(p => p.name)})""")
    ai_names2 = await page.evaluate("(k) => __G.playersOf(k)", plan["t"]["team"])
    print(f"[main] persist market funds={per['funds']} total={per['total']} deals={per['market']['deals']} faLeft={per['market']['faLeft']}", flush=True)
    ok["marketpersist"] = (pick_fa["name"] in per["names"] and tname in per["names"]
                           and plan["mine"]["name"] in ai_names2
                           and per["total"] == 65 and per["market"]["deals"] == 2
                           and per["market"]["faLeft"] == 27
                           and abs(per["funds"] - res["funds"]) < .05)

    # ── 14. 신인 드래프트 — 스카우트 연동 풀 · 3라운드 지명 → 2군 합류
    await page.click('[data-tab="ops"]')
    await page.wait_for_timeout(300)
    await page.click('[data-act="draft"]')
    await page.wait_for_timeout(450)
    intro = await page.evaluate("""() => ({title: document.getElementById('mTitle').textContent,
      scout: __G.draft ? __G.draft.scout : __G.facLv('scout'),
      stars: [...document.querySelectorAll('.drHead .stars, .drHead .rn b')].map(e => e.textContent),
      txt: document.querySelector('#mBody').innerText})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_draft_intro.png"))
    await page.click('[data-drstart="1"]')
    await page.wait_for_timeout(600)
    d0 = await page.evaluate("() => __G.draft")
    d_rows = await page.evaluate("() => document.querySelectorAll('#mkList .mkRow').length")
    d_badge = await page.evaluate("""() => ({n: document.querySelectorAll('#mkList .grd').length,
      pot: [...document.querySelectorAll('#mkList .mkRow .ov i')].slice(0, 3).map(e => e.textContent)})""")
    fnt = await page.evaluate(FONT_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_draft.png"))
    print(f"[main] draft intro={json.dumps({k: intro[k] for k in ('title','stars')}, ensure_ascii=False)}", flush=True)
    print(f"[main] draft pool={d0['pool']} elite={d0['elite']} rows={d_rows} badges={json.dumps(d_badge, ensure_ascii=False)} fonts={json.dumps({k: fnt[k] for k in ('drRd','drMeta','mkName')}, ensure_ascii=False)}", flush=True)
    # 상세 → 뒤로
    await page.click("#mkList .mkRow .det")
    await page.wait_for_timeout(400)
    dd = await page.evaluate("() => ({d: __G.detail, ov: document.querySelectorAll('.pdOv .grd').length})")
    await page.click("#mClose")
    await page.wait_for_timeout(450)
    back_draft = await page.evaluate("() => ({title: document.getElementById('mTitle').textContent, rows: document.querySelectorAll('#mkList .mkRow').length})")
    picked = []
    for i in range(3):
        row = await page.evaluate("""() => { const r = document.querySelector('#mkList .mkRow');
          return {did: r.querySelector('[data-drsign]').dataset.drsign, name: r.querySelector('.l1 b').textContent}; }""")
        picked.append(row["name"])
        await page.click(f'[data-drsign="{row["did"]}"]')
        await page.wait_for_timeout(700)
    d1 = await page.evaluate("() => __G.draft")
    draft_txt = await page.evaluate("() => document.querySelector('#mBody').innerText")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_draft_done.png"))
    d_club = await page.evaluate("""() => ({total: __G.rosterTotal(), r2: __G.clubLevel(2).map(p => p.name),
      r2n: __G.clubLevel(2).length, r1n: __G.clubLevel(1).length,
      all: __G.clubLevel(1).concat(__G.clubLevel(2)).map(p => p.name),
      keys: __G.clubLevel(1,'all').concat(__G.clubLevel(2,'all')).map(p => (p.pos === 'P' ? 'P:' : 'B:') + p.art)}) """)
    print(f"[main] draft detail={json.dumps(dd, ensure_ascii=False)} back={json.dumps(back_draft, ensure_ascii=False)}", flush=True)
    print(f"[main] draft result {json.dumps(d1, ensure_ascii=False)}", flush=True)
    print(f"[main] draft club total={d_club['total']} r2={d_club['r2n']} names_ok={[n in d_club['r2'] for n in picked]} 고유 얼굴={len(set(d_club['keys']))}", flush=True)
    # elite(고잠재 85+) 수는 풀 시드에 따라 0일 수도 있다(10%+10%×★) — ★ 연동은 아래 poolPreview로 따로 검사
    ok["draft"] = (intro["title"].startswith("신인 드래프트") and d0["pool"] == 36 and d_rows == 36
                   and d0["elite"] >= 0 and d_badge["n"] >= 36
                   and (intro["scout"] >= 3 or "~" in d_badge["pot"][0])
                   and dd["d"]["open"] and dd["ov"] == 2
                   and "신인" in back_draft["title"] and back_draft["rows"] == 36
                   and d1["done"] and d1["mine"] == 3 and d1["picks"] == 3
                   and all(n in d_club["r2"] for n in picked)
                   and len(set(d_club["keys"])) == 65
                   and d_club["total"] == 65 and d_club["r1n"] == 28
                   and pick_fa["name"] in d_club["all"]
                   and "드래프트 완료" in draft_txt)
    prev = await page.evaluate("() => [1, 3, 5].map(lv => [lv, __G.poolPreview(lv)])")
    print(f"[main] scout pool preview {json.dumps(prev, ensure_ascii=False)}", flush=True)
    ok["scoutlink"] = (prev[0][1]["elite"] < prev[2][1]["elite"]
                       and prev[1][1]["elite"] < prev[2][1]["elite"]
                       and prev[0][1]["high"] <= prev[2][1]["high"])

    # ── 15. 새로고침 → 드래프트 결과 유지
    await page.evaluate("() => __G.closeModal()")
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=20000)
    await page.wait_for_timeout(700)
    dr2 = await page.evaluate("""() => ({d: __G.draft, total: __G.rosterTotal(),
      r2: __G.clubLevel(2).map(p => p.name)})""")
    print(f"[main] draft persist done={dr2['d']['done']} mine={dr2['d']['mine']} total={dr2['total']} names_ok={[n in dr2['r2'] for n in picked]}", flush=True)
    ok["draftpersist"] = (dr2["d"]["done"] and dr2["d"]["mine"] == 3 and dr2["total"] == 65
                          and all(n in dr2["r2"] for n in picked))

    # ── 16. 대시보드에서 상대 선택 → 플레이 볼 → 9이닝
    await page.click('[data-tab="dash"]')
    await page.wait_for_timeout(250)
    await page.click('[data-rival="dae"]')
    await page.wait_for_timeout(200)
    play_txt = await page.evaluate("() => document.querySelector('.hubBody .go').textContent")
    await page.click('.hubBody .go')
    await page.wait_for_timeout(900)
    started = await page.evaluate("() => ({my: __G.state.my, home: __G.state.home, away: __G.state.away, started: __G.state.started, screens: __G.screen})")
    print(f"[main] play '{play_txt}' → {json.dumps(started, ensure_ascii=False)}", flush=True)
    ok["play"] = (started["my"] == "me" and started["home"] == "me" and started["away"] == "dae"
                  and started["started"] and "hub" not in started["screens"] and "대구" in play_txt)

    # ── 16b. v7b 피아식별 — 1회초(내 팀 수비) → 1회말(내 팀 공격) → 2회초(다시 수비)
    await page.evaluate("() => __G.pause(true)")
    await page.wait_for_timeout(200)
    pia_def = await page.evaluate(ID_PROBE)
    ring_def = await page.evaluate("() => __G.ringSample()")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_live_def.png"))
    await page.evaluate("""() => { __G.pause(false);
      for (let i = 0; i < 80; i++) { const s = __G.state; if (s.half === 'bottom' || s.over) break; __G.sim(6); }
      for (let i = 0; i < 600 && __G.phase !== 'idle'; i++) __G.sim(.2); __G.pause(true); }""")
    await page.wait_for_timeout(300)
    pia_atk = await page.evaluate(ID_PROBE)
    ring_atk = await page.evaluate("() => __G.ringSample()")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_live_atk.png"))
    await page.evaluate("""() => { __G.pause(false);
      for (let i = 0; i < 140; i++) { const s = __G.state; if (s.inning >= 2 && s.half === 'top') break; __G.sim(6); }
      for (let i = 0; i < 600 && __G.phase !== 'idle'; i++) __G.sim(.2); __G.pause(true); }""")
    await page.wait_for_timeout(300)
    pia_back = await page.evaluate(ID_PROBE)
    ring_delta = max(abs(a - b) for a, b in zip(ring_def["pit"], ring_atk["pit"]))
    print(f"[main] pia def {json.dumps({k: pia_def[k] for k in ('badge','ptag','btag')}, ensure_ascii=False)} ring={ring_def}", flush=True)
    print(f"[main] pia atk {json.dumps({k: pia_atk[k] for k in ('badge','ptag','btag')}, ensure_ascii=False)} ring={ring_atk} delta={ring_delta}", flush=True)
    print(f"[main] pia back {pia_back['st']['inning']}회{pia_back['st']['half']} badge='{pia_back['badge']['text']}' legend={json.dumps(pia_back['legend'], ensure_ascii=False)}", flush=True)
    ok["iddef"] = (pia_def["st"]["half"] == "top" and pia_def["badge"]["text"] == "내 팀 수비"
                   and pia_def["st"]["badgeDef"] is True
                   and pia_def["st"]["pitSide"] == "mine" and pia_def["st"]["batSide"] == "rival"
                   and pia_def["ptag"]["text"].startswith("내 팀") and pia_def["btag"]["text"].startswith("상대")
                   and pia_def["st"]["pitCardMine"] and pia_def["st"]["batCardRival"]
                   and not pia_def["st"]["batCardMine"] and not pia_def["st"]["pitCardRival"]
                   and rgb(pia_def["badge"]["color"])[2] > 200 and rgb(pia_def["ptag"]["color"])[0] < 90
                   and rgb(pia_def["btag"]["color"])[0] > 180
                   and pia_def["cardPit"]["border"] != pia_def["cardBat"]["border"]
                   and pia_def["legend"] and "내 팀" in pia_def["legend"]["text"]
                   and "상대" in pia_def["legend"]["text"] and pia_def["legend"]["inside"]
                   and ring_def["pitMine"] and not ring_def["batMine"]
                   and goldish(ring_def["pit"]) and grayish(ring_def["bat"]))
    ok["idatk"] = (pia_atk["st"]["half"] == "bottom" and pia_atk["badge"]["text"] == "내 팀 공격"
                   and pia_atk["st"]["badgeDef"] is False
                   and pia_atk["st"]["batSide"] == "mine" and pia_atk["st"]["pitSide"] == "rival"
                   and pia_atk["ptag"]["text"].startswith("상대") and pia_atk["btag"]["text"].startswith("내 팀")
                   and pia_atk["st"]["batCardMine"] and pia_atk["st"]["pitCardRival"]
                   and not pia_atk["st"]["pitCardMine"] and not pia_atk["st"]["batCardRival"]
                   and rgb(pia_atk["badge"]["color"])[0] < 90
                   and ring_atk["batMine"] and goldish(ring_atk["bat"]) and grayish(ring_atk["pit"])
                   and ring_delta >= 40)
    ok["idback"] = (pia_back["st"]["half"] == "top" and pia_back["st"]["inning"] >= 2
                   and pia_back["badge"]["text"] == "내 팀 수비" and pia_back["st"]["pitSide"] == "mine")

    # ── 16c. v7b BGM — 경기 모드 출력 · ♪ 토글(BGM만) · 🔊 음소거(BGM+효과음)
    bgm_game = await page.evaluate("() => __G.bgm")
    lvl_game = await bgm_peak(page)
    await page.click('#btnBgm')
    await page.wait_for_timeout(400)
    b_off = await page.evaluate("() => ({b: __G.bgm, a: __G.audio})")
    lvl_off = await bgm_peak(page, n=4)
    await page.click('#btnBgm')
    await page.wait_for_timeout(700)
    b_on = await page.evaluate("() => ({b: __G.bgm, a: __G.audio})")
    lvl_on = await bgm_peak(page)
    await page.click('#btnMute')
    await page.wait_for_timeout(500)
    m_on = await page.evaluate("() => ({b: __G.bgm, a: __G.audio})")
    lvl_m = await bgm_peak(page, n=4)
    await page.click('#btnMute')
    await page.wait_for_timeout(800)
    m_off = await page.evaluate("() => ({b: __G.bgm, a: __G.audio})")
    lvl_u = await bgm_peak(page)
    print(f"[main] bgm game={json.dumps(bgm_game, ensure_ascii=False)} peak={lvl_game}", flush=True)
    print(f"[main] bgm ♪off={json.dumps({k: b_off['b'][k] for k in ('on','playing','mode')})} peak={lvl_off} · ♪on peak={lvl_on}", flush=True)
    print(f"[main] bgm mute={json.dumps({'a': m_on['a'], 'b': {k: m_on['b'][k] for k in ('on','playing')}}, ensure_ascii=False)} peak={lvl_m} · unmute peak={lvl_u}", flush=True)
    ok["bgmgame"] = (bgm_game["playing"] and bgm_game["mode"] == "game" and bgm_game["state"] == "running"
                     and bgm_game["timer"] and lvl_game > .0004)
    # ♪ 로 끈 직후에도 마지막 음의 잔향이 0.0001~0.001 정도 남는다 — 0 단정 대신 잔향 허용
    ok["bgmtoggle"] = (b_off["b"]["on"] is False and b_off["b"]["playing"] is False and b_off["b"]["timer"] is False
                       and lvl_off <= .0015 and lvl_off * 8 < lvl_on and b_off["a"]["muted"] is False
                       and b_on["b"]["on"] is True and b_on["b"]["playing"] is True and lvl_on > .0004)
    ok["bgmmute"] = (m_on["a"]["muted"] is True and m_on["a"]["master"] == 0
                     and m_on["b"]["playing"] is False and lvl_m == 0
                     and m_off["a"]["muted"] is False and m_off["a"]["master"] == .5
                     and m_off["b"]["playing"] is True and lvl_u > .0004)

    # 카메라 · 불펜 · 대타 · 순위 · 리플레이 · 음소거 (v4~v6 회귀) + 경기 카드 등급 배지
    cam = await page.evaluate("""() => {
      __G.pause(false);
      for (let i = 0; i < 400 && __G.phase !== 'idle'; i++) __G.sim(.05);
      __G.pitch('fast');
      let best = __G.camGoal();
      for (let i = 0; i < 20; i++) { __G.sim(.05); const c = __G.camGoal(); if (c.z > best.z) best = c; }
      __G.pause(true); return best; }""")
    await page.wait_for_timeout(200)
    cardg = await page.evaluate("""() => [...document.querySelectorAll('#cards .grd')].map(e => [e.textContent, Math.round(parseFloat(getComputedStyle(e).fontSize) * 10) / 10]);
      """)
    cardart = await page.evaluate("""() => {
      const s = __G.idState;
      const p = document.getElementById('pPort'), b = document.getElementById('bPort');
      const want = (nm, isP) => 'assets/' + __G.arts.of(nm, isP).p + '.png';
      return {pit: [s.pitName, p.getAttribute('src'), want(s.pitName, true), p.naturalWidth],
              bat: [s.batName, b.getAttribute('src'), want(s.batName, false), b.naturalWidth]};
    }""")
    print(f"[main] v8 card art {json.dumps(cardart, ensure_ascii=False)}", flush=True)
    ok["artcard"] = (cardart["pit"][1] == cardart["pit"][2] and cardart["bat"][1] == cardart["bat"][2]
                     and cardart["pit"][3] > 0 and cardart["bat"][3] > 0)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_live.png"))
    await page.evaluate("() => { __G.pause(false); for(let i=0;i<600 && __G.phase!=='idle';i++) __G.sim(.2); __G.pause(true); }")
    sub = await page.evaluate("() => ({p: document.getElementById('sPitch').textContent, h: document.getElementById('sHit').textContent})")
    await page.click("#mPitch")
    await page.wait_for_timeout(350)
    arm_rows = await page.evaluate("() => document.querySelectorAll('#mBody .prow2').length")
    arm_g = await page.evaluate("() => document.querySelectorAll('#mBody .prow2 .grd').length")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_bullpen.png"))
    a0 = await page.evaluate("() => __G.state.pit[__G.state.my].p.name")
    await page.evaluate("() => __G.pickArm(0)")
    a1 = await page.evaluate("() => __G.state.pit[__G.state.my].p.name")
    await page.evaluate("""() => { __G.pause(false);
      for (let i=0;i<40;i++){ const s=__G.state; if (s.half === 'bottom' || s.over) break; __G.sim(20); }
      for (let i=0;i<600 && __G.phase!=='idle';i++) __G.sim(.2); __G.pause(true); }""")
    await page.click("#mHit")
    await page.wait_for_timeout(350)
    bench_rows = await page.evaluate("() => document.querySelectorAll('#mBody .prow2').length")
    bench_g = await page.evaluate("() => document.querySelectorAll('#mBody .prow2 .grd').length")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_bench.png"))
    b0 = await page.evaluate("() => { const s=__G.state,r=s.roster[s.my]; return r.lineup[s.batIdx[s.my]%9].name; }")
    await page.evaluate("() => __G.pickBat(0)")
    b1 = await page.evaluate("() => { const s=__G.state,r=s.roster[s.my]; return r.lineup[s.batIdx[s.my]%9].name; }")
    await page.click("#btnStandings")
    await page.wait_for_timeout(400)
    stand = await page.evaluate("""() => ({rows: document.querySelectorAll('#mBody .stand tbody tr').length,
      me: !!document.querySelector('#mBody .stand tr.me')})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_standings.png"))
    await page.evaluate("() => __G.closeModal()")
    await page.evaluate("() => __G.forceReplay('test', '주요 장면')")
    await page.wait_for_timeout(600)
    rp = await page.evaluate("""() => ({on: __G.replay.on, n: __G.replay.n,
      badge: document.querySelector('.rpBadge').textContent.trim(), skip: document.getElementById('rpSkip').textContent})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_replay.png"))
    await page.click("#rpSkip")
    await page.wait_for_timeout(150)
    am0 = await page.evaluate("() => __G.audio.muted")
    await page.click("#btnMute")
    await page.wait_for_timeout(120)
    am1 = await page.evaluate("() => __G.audio.muted")
    await page.click("#btnMute")
    await page.wait_for_timeout(120)
    print(f"[main] camera z={cam['z']} sub={json.dumps(sub, ensure_ascii=False)} bullpen {a0}→{a1}({arm_rows}/{arm_g}) bench {b0}→{b1}({bench_rows}/{bench_g})", flush=True)
    print(f"[main] card grades={cardg} standings {json.dumps(stand)} replay {json.dumps(rp, ensure_ascii=False)} mute {am0}→{am1}", flush=True)
    ok["game"] = (arm_rows == 9 and bench_rows == 9 and arm_g == 9 and bench_g == 9
                  and a0 != a1 and b0 != b1 and len(cardg) == 2 and all(g for g, _ in cardg)
                  and sub["p"].endswith("9명") and sub["h"].endswith("9명")
                  and cam["z"] > 1.02 and rp["on"] and "REPLAY" in rp["badge"]
                  and am0 is False and am1 is True and stand["rows"] == 11 and stand["me"])

    # ── 17. 9이닝 완주 · 종료 오버레이 · 자금 증가
    funds0 = await page.evaluate("() => __G.hub.funds")
    await page.evaluate("() => { __G.pause(false); __G.auto(true); for (let i=0;i<18 && !__G.state.over;i++) __G.sim(400); }")
    await page.wait_for_timeout(600)
    end = await page.evaluate(HUB_PROBE)
    ov = await page.evaluate("""() => ({title: document.getElementById('ovTitle').textContent,
      score: document.getElementById('ovScore').textContent, text: document.getElementById('ovText').textContent,
      inside: (() => { const r = document.querySelector('.ovbox').getBoundingClientRect();
        return r.left >= -0.6 && r.top >= -0.6 && r.right <= innerWidth + 0.6 && r.bottom <= innerHeight + 0.6; })()})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_end.png"))
    print(f"[main] game {json.dumps(end['game'], ensure_ascii=False)}", flush=True)
    print(f"[main] overlay {json.dumps(ov, ensure_ascii=False)}", flush=True)
    print(f"[main] page {json.dumps({k: end[k] for k in ('title','scrollW','scrollH','innerW','innerH','overflow','hanja')}, ensure_ascii=False)}", flush=True)
    ok["end"] = (end["game"]["over"] and end["game"]["inning"] >= 9 and ov["inside"]
                 and end["hanja"] == 0 and not end["broken"] and not end["overflow"]
                 and end["scrollW"] <= VW and end["scrollH"] <= VH and TAG in end["title"]
                 and end["game"]["income"] and round(end["hub"]["funds"], 1) == round(funds0 + end["game"]["income"]["total"], 1))

    fnt = await page.evaluate(FONT_PROBE)
    ffail = font_fail(fnt)
    print(f"[main] live fonts {json.dumps({k: fnt[k] for k in ('teamName','score','cardName','booth','actionLb','cardGrd')}, ensure_ascii=False)}", flush=True)
    ok["readable"] = not ffail
    if ffail:
        print(f"[main] FONT FAIL {json.dumps(ffail)}", flush=True)
    ok["fill"] = (abs(end["appW"] - VW) <= 1 and abs(end["gapL"]) <= 1 and abs(end["gapR"]) <= 1)

    # 오버레이 → 구단 허브 복귀
    await page.click("#btnTeams2")
    await page.wait_for_timeout(400)
    back = await page.evaluate("() => ({screens: __G.screen, funds: __G.hub.funds, tab: __G.hub.tab, bgm: __G.bgm})")
    print(f"[main] back to hub {json.dumps(back, ensure_ascii=False)}", flush=True)
    ok["hubback"] = (back["screens"] == ["hub"] and abs(back["funds"] - end["hub"]["funds"]) < .05
                     and back["bgm"]["mode"] == "hub" and back["bgm"]["playing"])

    # ── 18. v10 — 시즌 탭(22라운드) · 로테이션
    await page.click('[data-tab="season"]')
    await page.wait_for_timeout(450)
    se = await page.evaluate("""() => ({ tab: __G.hub.tab, next: __G.next(), st: __G.seasonState(),
        rows: document.querySelectorAll('#hubBody .sMini:not(.hd)').length,
        arms: document.querySelectorAll('#hubBody .armChip').length,
        cut: !!document.querySelector('#hubBody .sMini.cut'),
        btn: (document.querySelector('#hubBody [data-act=szplay]') || {}).textContent || '',
        overflow: [...document.querySelectorAll('#app *')].filter(el => { const r = el.getBoundingClientRect();
          const a = document.getElementById('app').getBoundingClientRect();
          return r.width > 0 && (r.left < a.left - 0.6 || r.right > a.right + 0.6); }).length }) """)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_season.png"))
    print(f"[main] season tab={se['tab']} rows={se['rows']} arms={se['arms']} cut={se['cut']} round={se['st']['round']}/{se['st']['rounds']} next={json.dumps(se['next'], ensure_ascii=False)}", flush=True)
    # 선발 변경(휴식 아닌 두 번째 투수)
    arms0 = await page.evaluate("() => [...document.querySelectorAll('#hubBody .armChip')].map(b => [b.dataset.szarm, b.className])")
    pick_i = next((i for i, (nm, cls) in enumerate(arms0) if "tired" not in cls and i > 0), 1)
    await page.click(f"#hubBody .armChip:nth-of-type({pick_i + 1})")
    await page.wait_for_timeout(350)
    arms1 = await page.evaluate("() => ({ pick: __G.seasonState() ? (__G.next() || {}).label : '', starter: (__G.next(), document.querySelector('#hubBody .szRow .tg.r .t span') ? document.querySelector('#hubBody .szRow .tg.r .t span').innerText : '') })")
    hb = await page.evaluate("() => document.querySelector('#hubBody').innerText")
    ok["season"] = (se["tab"] == "season" and se["rows"] == 11 and se["arms"] == 5 and se["cut"]
                    and se["st"] and se["st"]["rounds"] == 22 and se["next"] and se["next"]["type"] == "reg"
                    and "플레이 볼" in se["btn"] and se["overflow"] == 0
                    and arms0[pick_i][0] in hb)

    # ── 19. 시즌 경기 — 스트라이크존 · 고의사구 · 규칙 · MVP/박스
    await page.click('#hubBody [data-act="szplay"]')
    await page.wait_for_timeout(900)
    sg = await page.evaluate("() => ({ season: __G.state.season, my: __G.state.my, away: __G.state.away, hub: __G.screen })")
    zone = await page.evaluate("""() => { __G.pause(false); __G.auto(false);
        for (let i = 0; i < 800 && __G.phase !== 'idle'; i++) __G.sim(.05);
        __G.pitch('slider'); __G.sim(1.5);
        const r = document.getElementById('zoneMini').getBoundingClientRect();
        const f = document.getElementById('fieldWrap').getBoundingClientRect();
        return { res: document.getElementById('zRes').textContent, type: document.getElementById('zType').textContent,
          kmh: document.getElementById('zKmh').textContent, z: __G.zoneInfo(),
          inside: r.left >= f.left && r.right <= f.right && r.top >= f.top && r.bottom <= f.bottom,
          size: [Math.round(r.width), Math.round(r.height)], cls: document.getElementById('zRes').className }; }""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_zone.png"))
    print(f"[main] season game {json.dumps(sg, ensure_ascii=False)}", flush=True)
    print(f"[main] zone {json.dumps(zone, ensure_ascii=False)}", flush=True)
    # 고의사구 — 1회초(내 팀 수비)
    await page.evaluate("""() => { __G.pause(false); __G.auto(false);
        for (let i = 0; i < 60 && __G.state.half !== 'top'; i++) __G.sim(20);
        for (let i = 0; i < 800 && __G.phase !== 'idle'; i++) __G.sim(.05); __G.pause(true); }""")
    await page.click("#mOrder")
    await page.wait_for_timeout(250)
    ibm = await page.evaluate("""() => ({ open: !document.getElementById('menu').classList.contains('hidden'),
        ibb: !!document.querySelector('#menu [data-act=ibb]'),
        txt: document.getElementById('menu').innerText.replace(/\\n/g, ' ') })""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_menu.png"))
    if ibm["ibb"]:
        await page.click('#menu [data-act="ibb"]')
        await page.wait_for_timeout(350)
    ibb = await page.evaluate("() => ({ n: __G.state.cnt.ibb, bases: __G.state.bases.map(b => b && b.name), sub: document.getElementById('sOrder').textContent })")
    rules = await page.evaluate("() => __G.ruleTest()")
    print(f"[main] ibb menu {json.dumps(ibm, ensure_ascii=False)} → {json.dumps(ibb, ensure_ascii=False)}", flush=True)
    print(f"[main] rules {json.dumps(rules, ensure_ascii=False)}", flush=True)

    # 9이닝 완주 → 오늘의 MVP · 박스스코어
    await page.evaluate("() => { __G.pause(false); __G.auto(true); for (let i=0;i<18 && !__G.state.over;i++) __G.sim(400); }")
    await page.wait_for_timeout(700)
    box = await page.evaluate("""() => ({ title: document.getElementById('ovTitle').textContent,
        mvp: document.getElementById('ovMvp').innerText.replace(/\\n/g, ' '),
        mvpImg: (() => { const i = document.querySelector('#ovMvp img'); return i ? i.naturalWidth : 0; })(),
        batRows: document.querySelectorAll('#ovBody .bxR').length,
        tabOn: [...document.querySelectorAll('.ovtab.on')].map(b => b.textContent),
        next: document.getElementById('btnRestart').textContent,
        blocks: document.querySelectorAll('#ovBody .bxBlock').length,
        inside: (() => { const r = document.querySelector('.ovbox').getBoundingClientRect();
          return r.left >= -0.6 && r.top >= -0.6 && r.right <= innerWidth + 0.6 && r.bottom <= innerHeight + 0.6; })(),
        round: __G.seasonState().round, results: __G.seasonState().results }) """)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_mvp.png"))
    await page.click("#tabPit")
    await page.wait_for_timeout(250)
    pit = await page.evaluate("""() => ({ rows: document.querySelectorAll('#ovBody .bxR').length,
        head: document.querySelector('#ovBody .bxH').innerText.replace(/\\n/g, ' '),
        tabOn: [...document.querySelectorAll('.ovtab.on')].map(b => b.textContent) })""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_box_pit.png"))
    print(f"[main] box {json.dumps(box, ensure_ascii=False)}", flush=True)
    print(f"[main] box pit {json.dumps(pit, ensure_ascii=False)}", flush=True)
    ok["zone"] = (zone["z"] and zone["z"]["key"] == "slider" and "슬라이더" in zone["type"]
                  and "km" in zone["kmh"] and zone["res"] != "—" and zone["inside"]
                  and zone["size"][0] >= 70 and zone["size"][1] >= 60)
    ok["ibb"] = (ibm["open"] and ibm["ibb"] and "고의사구" in ibm["txt"] and ibb["n"] >= 1
                 and len([b for b in ibb["bases"] if b]) >= 1)
    ok["rules"] = (rules["dp"]["runners"] == 0 and rules["dp"]["runs"] == 0 and rules["sf"]["runs"] == 1)
    ok["box"] = (box["mvp"].startswith("오늘의 MVP") and box["mvpImg"] > 0 and box["batRows"] >= 16
                 and box["blocks"] == 2 and box["tabOn"] == ["타자"] and box["next"] == "다음 경기"
                 and box["round"] >= 2 and box["results"] >= 1 and box["inside"]
                 and pit["rows"] >= 2 and "IP" in pit["head"] and pit["tabOn"] == ["투수"])

    # ── 20. 시즌 저장(새로고침) · 가을야구 · 우승 트로피
    await page.click("#btnTeams2")
    await page.wait_for_timeout(400)
    await page.click('[data-tab="season"]')
    await page.wait_for_timeout(350)
    sv = await page.evaluate("""() => ({ round: __G.seasonState().round, results: __G.seasonState().results,
        stored: (() => { const d = JSON.parse(localStorage.getItem('kbb5_season_v1') || 'null');
          return d ? { round: d.round, results: d.results.length } : null; })() })""")
    po = await page.evaluate("() => __G.autoSeasonToPo()")
    await page.wait_for_timeout(400)
    pst = await page.evaluate("""() => ({ phase: __G.seasonState().phase, po: __G.seasonState().po,
        bkt: document.querySelectorAll('#hubBody .bkt').length,
        mine: document.querySelectorAll('#hubBody .bkt.me').length,
        txt: document.querySelector('#hubBody .szTop .ph') ? document.querySelector('#hubBody .szTop .ph').innerText.replace(/\\n/g, ' ') : '' }) """)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_po.png"))
    print(f"[main] season save {json.dumps(sv, ensure_ascii=False)} po={json.dumps(po, ensure_ascii=False)}", flush=True)
    print(f"[main] postseason {json.dumps(pst, ensure_ascii=False)}", flush=True)
    ok["seasonsave"] = (sv["stored"] and sv["stored"]["round"] == sv["round"] and sv["results"] >= 1)
    ok["postseason"] = (po and po["po"] and pst["bkt"] == 3 and len(pst["po"]["seeds"]) == 4
                        and (pst["phase"] == "po" or pst["phase"] == "done" or pst["phase"] == "reg")
                        and (pst["mine"] >= 1 or pst["phase"] == "done"))

    # ── 20b. 한국시리즈 진입 — 내 팀 KS 3차전 (시리즈 1:1)
    ks = await page.evaluate("""() => { const m = __G.forceKS(); __G.hubTab('season');
        return { next: m, st: __G.seasonState() }; }""")
    await page.wait_for_timeout(400)
    ksh = await page.evaluate("""() => ({ phase: document.getElementById('hubBody').innerText.replace(/\\n/g, ' | ').slice(0, 160),
        tags: [...document.querySelectorAll('#hubBody .szCard .mh .tag')].map(e => e.textContent) }) """)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_ks_hub.png"))
    await page.click('#hubBody [data-act="szplay"]')
    await page.wait_for_timeout(900)
    ksg = await page.evaluate("() => ({ season: __G.state.season, away: __G.state.away, my: __G.state.my })")
    await page.evaluate("() => { __G.pause(false); __G.auto(true); for (let i=0;i<18 && !__G.state.over;i++) __G.sim(400); }")
    await page.wait_for_timeout(700)
    kso = await page.evaluate("""() => ({ text: document.getElementById('ovText').textContent,
        series: __G.seasonState().po ? __G.seasonState().po.ks : null,
        next: document.getElementById('btnRestart').textContent }) """)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_ks.png"))
    print(f"[main] ks hub {json.dumps(ksh, ensure_ascii=False)}", flush=True)
    print(f"[main] ks game {json.dumps(ksg, ensure_ascii=False)}", flush=True)
    print(f"[main] ks over {json.dumps(kso, ensure_ascii=False)}", flush=True)
    ok["koreanseries"] = (ks["next"] and ks["next"]["type"] == "po" and ks["next"]["stage"] == "ks"
                          and "한국시리즈" in ks["next"]["label"]
                          and any("1:1" in t for t in ksh["tags"])
                          and ksg["season"] and ksg["season"]["stage"] == "ks"
                          and "한국시리즈" in kso["text"] and kso["series"]
                          and kso["series"][2] + kso["series"][3] >= 2)

    # ── 20c. 시즌 종료 · 우승 트로피
    await page.click("#btnTeams2")
    await page.wait_for_timeout(400)
    fin = await page.evaluate("""() => { __G.forceSeasonEnd(); __G.hubTab('season');
        const s = __G.seasonState(); return { phase: s.phase, champion: s.champion, ks: s.po ? s.po.ks : null }; }""")
    print(f"[main] season finish {json.dumps(fin, ensure_ascii=False)}", flush=True)
    tr = await page.evaluate("""() => { __G.trophy();
        return { open: !document.getElementById('trophy').classList.contains('hidden'),
          team: document.getElementById('trTeam').textContent,
          sub: document.getElementById('trSub').innerText.replace(/\\n/g, ' '),
          confetti: document.querySelectorAll('#confetti i').length,
          inside: (() => { const r = document.querySelector('.trBox').getBoundingClientRect();
            return r.left >= -0.6 && r.top >= -0.6 && r.right <= innerWidth + 0.6 && r.bottom <= innerHeight + 0.6; })() }; }""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_trophy.png"))
    await page.click("#btnTrophyOk")
    await page.wait_for_timeout(400)
    trb = await page.evaluate("""() => ({ screen: __G.screen, phase: __G.seasonState().phase,
        btn: (document.querySelector('#hubBody [data-act=szplay]') || {}).textContent || '' })""")
    print(f"[main] trophy {json.dumps(tr, ensure_ascii=False)} back={json.dumps(trb, ensure_ascii=False)}", flush=True)
    ok["trophy"] = (fin["phase"] == "done" and fin["champion"] == "me" and fin["ks"]
                    and (fin["ks"][2] == 3 or fin["ks"][3] == 3) and fin["ks"][4] is True
                    and tr["open"] and tr["team"] and "한국시리즈" in tr["sub"]
                    and tr["confetti"] >= 20 and tr["inside"]
                    and trb["screen"] == ["hub"] and trb["phase"] == "done" and "시즌 결과" in trb["btn"])

    # 새로고침 후 시즌 유지
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=20000)
    await page.wait_for_timeout(900)
    rl = await page.evaluate("""() => ({ phase: __G.seasonState() ? __G.seasonState().phase : null,
        champion: __G.seasonState() ? __G.seasonState().champion : null, screen: __G.screen,
        round: __G.seasonState() ? __G.seasonState().round : null })""")
    print(f"[main] reload {json.dumps(rl, ensure_ascii=False)}", flush=True)
    ok["seasonreload"] = (rl["phase"] == "done" and rl["champion"] == "me" and rl["round"] == 22)

    # ── 21. 폰 세로 390×680 — 시즌 탭
    await page.set_viewport_size({"width": PHONE_W, "height": PHONE_H})
    await page.wait_for_timeout(600)
    await page.click('[data-tab="season"]')
    await page.wait_for_timeout(400)
    ph = await page.evaluate("""() => { const a = document.getElementById('app').getBoundingClientRect();
        const bad = []; for (const el of document.querySelectorAll('#app *')) { const r = el.getBoundingClientRect();
          if (r.width <= 0 || r.height <= 0) continue;
          if (r.left < a.left - 0.6 || r.right > a.right + 0.6) bad.push(el.id || el.className); }
        const btn = document.querySelector('#hubBody [data-act=szplay]');
        return { appW: Math.round(a.width), rows: document.querySelectorAll('#hubBody .sMini:not(.hd)').length,
          overflow: bad.slice(0, 5), scrollW: document.documentElement.scrollWidth,
          btn: btn ? btn.textContent : '', tabs: document.querySelectorAll('#hubTabs button').length }; }""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_season.png"))
    print(f"[main] phone season {json.dumps(ph, ensure_ascii=False)}", flush=True)
    ok["phoneseason"] = (ph["rows"] == 11 and not ph["overflow"] and ph["scrollW"] <= PHONE_W
                         and ph["tabs"] == 4 and "시즌 결과" in ph["btn"])
    await ctx.close()
    return ok


async def phone_pass(browser, target, errs, failed, bad_resp):
    """390×680 — 실제 폰 세로. 허브 3탭 · 상세 · 이적시장/드래프트 · 9이닝까지 잘림 0."""
    ctx, page = await new_page(browser, target, PHONE_W, PHONE_H, errs, failed, bad_resp)
    scr = await page.evaluate(SCREEN_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_create.png"))
    rnd, dr, cnt = await create_club(page, "목동 청룡", "MOK", "logos/logo_17")
    hub = await page.evaluate(HUB_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_locker.png"))
    print(f"[phone] create scale={scr['scale']} app={scr['appRect']} inside={scr['appInside']}", flush=True)
    print(f"[phone] hub screens={hub['screens']} rows={len(hub['hub']['rows'])} header={hub['header']} tabs={hub['tabs']} body={hub['body']}", flush=True)

    # 상세 모달이 화면 안에
    await page.click("#hubBody .lkRow .det")
    await page.wait_for_timeout(400)
    dbox = await page.evaluate("""() => { const r = document.querySelector('.mBox').getBoundingClientRect();
      return {inside: r.left >= -0.6 && r.top >= -0.6 && r.right <= innerWidth + 0.6 && r.bottom <= innerHeight + 0.6,
        h: Math.round(r.height), tier: __G.detail.tier, bars: document.querySelectorAll('.pdBars .pdb').length,
        grades: document.querySelectorAll('.pdOv .grd').length}; }""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_detail.png"))
    await page.click("#mClose")
    await page.wait_for_timeout(200)
    print(f"[phone] detail {json.dumps(dbox, ensure_ascii=False)}", flush=True)

    # 라인업 탭 · 구단운영 강화
    await page.click('[data-lsub="3"]')
    await page.wait_for_timeout(300)
    lnrows = await page.evaluate("() => document.querySelectorAll('#hubBody .lkRow').length")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_lineup.png"))
    await page.click('[data-tab="ops"]')
    await page.wait_for_timeout(300)
    await page.click('[data-up="train"]')
    await page.wait_for_timeout(350)
    ops = await page.evaluate("() => ({funds: __G.hub.funds, train: __G.hub.fac.train, cards: document.querySelectorAll('.fac').length})")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_ops.png"))
    print(f"[phone] lineup={lnrows} ops={json.dumps(ops)}", flush=True)

    # 이적시장 FA · 트레이드 협상 · 드래프트 — 모달이 화면 안
    await page.click('[data-act="market"]')
    await page.wait_for_timeout(500)
    mkt = await page.evaluate("""() => { const r = document.querySelector('.mBox').getBoundingClientRect();
      return {inside: r.left >= -0.6 && r.top >= -0.6 && r.right <= innerWidth + 0.6 && r.bottom <= innerHeight + 0.6,
        h: Math.round(r.height), rows: document.querySelectorAll('#mkList .mkRow').length,
        ovf: document.documentElement.scrollWidth <= innerWidth}; }""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_market.png"))
    fid = await page.evaluate("() => __G.faList().filter(p => p.fee <= 20).sort((a, b) => a.fee - b.fee)[0].fid")
    await page.click(f'[data-mkfa="{fid}"]')
    await page.wait_for_timeout(400)
    sign_box = await page.evaluate("""() => { const r = document.querySelector('.mBox').getBoundingClientRect();
      return {inside: r.bottom <= innerHeight + 0.6, cands: document.querySelectorAll('[data-mksign]').length}; }""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_sign.png"))
    await page.click('[data-mksign]')
    await page.wait_for_timeout(600)
    fa_ok = await page.evaluate("() => ({total: __G.rosterTotal(), faLeft: __G.market.faLeft})")
    await page.click('[data-mk="trade"]')
    await page.wait_for_timeout(400)
    tgt = await page.evaluate("() => { const l = __G.tradeList().slice().sort((a, b) => a.ask - b.ask)[0]; return l; }")
    await page.click(f'[data-mktr="{tgt["team"]}:{tgt["name"]}:{tgt["num"]}"]')
    await page.wait_for_timeout(450)
    tb = await page.evaluate("""() => { const r = document.querySelector('.mBox').getBoundingClientRect();
      return {inside: r.left >= -0.6 && r.top >= -0.6 && r.right <= innerWidth + 0.6 && r.bottom <= innerHeight + 0.6,
        mine: document.querySelectorAll('#mBody [data-mkmy]').length,
        gauge: !!document.querySelector('.gauge')}; }""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_trade.png"))
    await page.evaluate("() => __G.closeModal()")
    await page.wait_for_timeout(300)
    await page.evaluate("() => __G.openDraft()")
    await page.wait_for_timeout(400)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_draft_intro.png"))
    await page.click('[data-drstart="1"]')
    await page.wait_for_timeout(600)
    drop = await page.evaluate("""() => { const r = document.querySelector('.mBox').getBoundingClientRect();
      return {inside: r.left >= -0.6 && r.top >= -0.6 && r.right <= innerWidth + 0.6 && r.bottom <= innerHeight + 0.6,
        rows: document.querySelectorAll('#mkList .mkRow').length,
        ovf: document.documentElement.scrollWidth <= innerWidth,
        overflow: (() => { const bad = []; const ar = document.getElementById('app').getBoundingClientRect();
          for (const el of document.getElementById('app').querySelectorAll('*')) { const q = el.getBoundingClientRect();
            if (q.width <= 0 || q.height <= 0) continue;
            if (q.left < ar.left - 0.6 || q.right > ar.right + 0.6) bad.push(el.id || el.className); }
          return bad.slice(0, 5); })()}; }""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_draft.png"))
    await page.evaluate("() => { const b = document.querySelector('[data-drsign]'); if (b) b.click(); }")
    await page.wait_for_timeout(700)
    dres = await page.evaluate("() => __G.draft")
    print(f"[phone] market {json.dumps(mkt)} sign {json.dumps(sign_box)} fa {json.dumps(fa_ok)} trade {json.dumps(tb)}", flush=True)
    print(f"[phone] draft {json.dumps(drop)} mine={dres['mine']}", flush=True)

    # 대시보드 → 플레이 볼 → 9이닝
    await page.evaluate("() => __G.closeModal()")
    await page.wait_for_timeout(300)
    await page.click('[data-tab="dash"]')
    await page.wait_for_timeout(300)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_dash.png"))
    await page.click('[data-rival="goc"]')
    await page.wait_for_timeout(150)
    await page.click('.hubBody .go')
    await page.wait_for_timeout(800)
    await page.evaluate("() => __G.pause(true)")
    await page.wait_for_timeout(200)
    p_def = await page.evaluate(ID_PROBE)
    r_def = await page.evaluate("() => __G.ringSample()")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_live_def.png"))
    await page.evaluate("() => { __G.pause(false); __G.sim(26); for(let i=0;i<400 && __G.phase!=='idle';i++) __G.sim(.1); __G.pause(true); }")
    await page.wait_for_timeout(300)
    live = await page.evaluate(HUB_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_live.png"))
    await page.evaluate("""() => { __G.pause(false);
      for (let i = 0; i < 90; i++) { const s = __G.state; if (s.half === 'bottom' || s.over) break; __G.sim(6); }
      for (let i = 0; i < 600 && __G.phase !== 'idle'; i++) __G.sim(.2); __G.pause(true); }""")
    await page.wait_for_timeout(250)
    p_atk = await page.evaluate(ID_PROBE)
    r_atk = await page.evaluate("() => __G.ringSample()")
    bgm_phone = await page.evaluate("() => __G.bgm")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_live_atk.png"))
    print(f"[phone] pia def='{p_def['badge']['text']}' atk='{p_atk['badge']['text']}' ring_def={r_def} ring_atk={r_atk}", flush=True)
    print(f"[phone] bgm={json.dumps(bgm_phone, ensure_ascii=False)} card={json.dumps(p_def['st']['pitTag'], ensure_ascii=False)}/{json.dumps(p_atk['st']['batTag'], ensure_ascii=False)}", flush=True)
    await page.evaluate("() => { __G.pause(false); __G.auto(true); for (let i=0;i<18 && !__G.state.over;i++) __G.sim(400); }")
    await page.wait_for_timeout(500)
    end = await page.evaluate(HUB_PROBE)
    ov = await page.evaluate("""() => { const r = document.querySelector('.ovbox').getBoundingClientRect();
      return {inside: r.left >= -0.6 && r.top >= -0.6 && r.right <= innerWidth + 0.6 && r.bottom <= innerHeight + 0.6,
        title: document.getElementById('ovTitle').textContent}; }""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_end.png"))
    print(f"[phone] live body={live['body']} game={json.dumps(live['game'], ensure_ascii=False)}", flush=True)
    print(f"[phone] end game={json.dumps(end['game'], ensure_ascii=False)} ov={json.dumps(ov, ensure_ascii=False)} hanja={end['hanja']} overflow={end['overflow']}", flush=True)

    ok = (scr["appInside"] and scr["hanja"] == 0 and not scr["overflow"]
          and abs(scr["appW"] - PHONE_W) <= 1 and abs(scr["gapL"]) <= 1 and abs(scr["gapR"]) <= 1
          and cnt == 65 and hub["screens"] == [hub["screens"][0]] and hub["screens"] == ["hub"]
          and len(hub["hub"]["rows"]) == 28
          and hub["header"]["inside"] and hub["tabs"]["inside"] and abs(hub["tabs"]["bottom"] - PHONE_H) <= 2
          and hub["body"]["h"] > 380 and not hub["overflow"]
          and dbox["inside"] and dbox["bars"] == 6 and dbox["grades"] == 2
          and lnrows == 9 and ops["cards"] == 6 and ops["train"] == 3 and ops["funds"] == 39
          and mkt["inside"] and mkt["rows"] == 28 and mkt["ovf"]
          and sign_box["inside"] and sign_box["cands"] > 0 and fa_ok["total"] == 65 and fa_ok["faLeft"] == 27
          and tb["inside"] and tb["mine"] == 65 and tb["gauge"]
          and drop["inside"] and drop["rows"] == 36 and drop["ovf"] and not drop["overflow"]
          and dres["mine"] == 1
          and end["game"]["over"] and end["game"]["inning"] >= 9 and ov["inside"]
          and p_def["badge"]["text"] == "내 팀 수비" and p_def["st"]["pitSide"] == "mine"
          and p_atk["badge"]["text"] == "내 팀 공격" and p_atk["st"]["batSide"] == "mine"
          and p_def["ptag"]["text"].startswith("내 팀") and p_atk["btag"]["text"].startswith("내 팀")
          and p_def["st"]["pitCardMine"] and p_atk["st"]["batCardMine"]
          and goldish(r_def["pit"]) and grayish(r_def["bat"])
          and goldish(r_atk["bat"]) and grayish(r_atk["pit"])
          and bgm_phone["mode"] == "game" and bgm_phone["playing"]
          and not end["broken"] and not end["overflow"]
          and end["scrollW"] <= PHONE_W and end["scrollH"] <= PHONE_H)
    await ctx.close()
    return ok


async def migrate_pass(browser, target, errs, failed, bad_resp):
    """구버전(v7b) 세이브 호환 — art 필드가 없는 세이브를 읽어도 65명 전원이
    일러스트를 배정받고(중복 0) 라커룸이 정상으로 뜨는지."""
    ctx, page = await new_page(browser, target, VW, VH, errs, failed, bad_resp)
    await create_club(page, "마포 청룡", "MAP", "logos/logo_05")
    strip = await page.evaluate("""() => {
      const raw = JSON.parse(localStorage.getItem('kbb5_club_v1'));
      let n = 0;
      [raw.r1.bat, raw.r1.pit, raw.r2.bat, raw.r2.pit].forEach(a => a.forEach(p => { if ('art' in p) { delete p.art; n++; } }));
      raw.v = 7;                       // v7b 시절 세이브로 되돌린다
      delete raw.keep;
      localStorage.setItem('kbb5_club_v1', JSON.stringify(raw));
      return { stripped: n, total: raw.r1.bat.length + raw.r1.pit.length + raw.r2.bat.length + raw.r2.pit.length };
    }""")
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=20000)
    await page.wait_for_timeout(800)
    mig = await page.evaluate("""() => {
      const all = __G.clubLevel(1).concat(__G.clubLevel(2));
      const withArt = all.filter(p => typeof p.art === 'number');
      const chips = [...document.querySelectorAll('#hubBody .lkRow > img')].map(i => i.getAttribute('src'));
      const stored = JSON.parse(localStorage.getItem('kbb5_club_v1'));
      const kept = [stored.r1.bat, stored.r1.pit, stored.r2.bat, stored.r2.pit].flat().filter(p => typeof p.art === 'number').length;
      return { total: all.length, withArt: withArt.length, chips: chips.length, distinct: new Set(chips).size,
        stored: stored.v, storedArt: kept, screens: __G.screen, title: document.title,
        missing: __G.arts.missing, broken: [...document.images].filter(i => i.getAttribute('src') && (!i.complete || i.naturalWidth === 0)).length };
    }""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_migrate_locker.png"))
    print(f"[migrate] strip={json.dumps(strip)} → {json.dumps(mig, ensure_ascii=False)}", flush=True)
    ok = (strip["stripped"] == 65 and mig["total"] == 65 and mig["withArt"] == 65
          and mig["storedArt"] == 65 and mig["stored"] == 10
          and mig["screens"] == ["hub"] and mig["chips"] == 28 and mig["distinct"] == 28
          and not mig["missing"] and mig["broken"] == 0 and TAG in mig["title"])
    await ctx.close()
    return ok


async def main():
    os.makedirs(OUT, exist_ok=True)
    target = sys.argv[1] if len(sys.argv) > 1 else None
    srv = None
    if not target:
        srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                               cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
        target = f"http://127.0.0.1:{PORT}/index.html?v=11"
    src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    src_hanja = sorted(set(HANJA.findall(src)))
    print(f"[src] hanja={src_hanja}", flush=True)
    try:
        errs, failed, bad_resp = [], [], []
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ok_phone = await phone_pass(b, target, errs, failed, bad_resp)
            ok_main = await main_pass(b, target, errs, failed, bad_resp)
            ok_mig = await migrate_pass(b, target, errs, failed, bad_resp)
            await b.close()
        print(f"[all] consoleErrors={len(errs)} {json.dumps(errs[:8], ensure_ascii=False)}", flush=True)
        print(f"[all] requestFailed={len(failed)} {json.dumps(failed[:8], ensure_ascii=False)}", flush=True)
        print(f"[all] http>=400={len(bad_resp)} {json.dumps(bad_resp[:8], ensure_ascii=False)}", flush=True)
        for k, v in ok_main.items():
            print(f"[check] {k}={'PASS' if v else 'FAIL'}", flush=True)
        print(f"[check] phone={'PASS' if ok_phone else 'FAIL'}", flush=True)
        print(f"[check] migrate={'PASS' if ok_mig else 'FAIL'}", flush=True)
        ok = (all(ok_main.values()) and ok_phone and ok_mig and not src_hanja
              and not errs and not failed and not bad_resp)
        print("RESULT", "PASS" if ok else "FAIL", target,
              "phone=" + str(ok_phone), "main=" + str(all(ok_main.values())), "migrate=" + str(ok_mig), flush=True)
        return 0 if ok else 1
    finally:
        if srv:
            srv.terminate()


sys.exit(asyncio.run(main()))
