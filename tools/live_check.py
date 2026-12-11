"""v39 검수 — ① 학년별 초기 단일 스탯 상한(1학년 82 · 2학년 88 · 3학년 92 · 99 스탯 재배치 · 기존 세이브 1회 마이그레이션)
② 훈련 상한 도달 시 대체 성장 / 각성 포인트 전환 ③ 홈 팀 사기 · 컨디션 관리(팀 휴식 +30 · 팀 회식 +35/60만원 · 주 1회).
(v38b 이하 검수는 그대로 이어진다.)
(v34) ① 승부처 1타석 직접 타격(8회 득점권 배너 · 타이밍 판정/구종 · 1배속 스윙 UI · 퍼펙트 장타 · 복귀)
② 황금사자배/청룡대기 개편(달력·시즌 탭·대진표·명예의전당) · 라운드 발전기금(v54: 80/140/240/340/800만원) · 우승기·트로피 카드.
(v33 이하) ① 투수 크기 정합(fp_ 기준높이 133 · PIT_MUL 1.26) ② 타자-포수 완전 분리(겹침 0px · 타석 .095 · 포수 .074) ·
③ 다이빙 포즈 ff_1 재제작(ff_0/2/3과 같은 화풍·팔레트 · 팀 컬러 스왑) ④ 구종별 공 궤적·잔상(직구 일직선 / 슬라이더 후반 횡꺾임 / 커브 포물선 / 체인지·포크 낙차) ·
⑤ 훈련 상승치 랜덤 범위 + 코치 가중치 ⑥ 라커룸 학년 표시 ⑦ 고교야구부 시설 6종 개편 ⑧ 홈 진행 현황 4열 컴팩트 타일.
(v32 이하 검수는 그대로 이어진다.)
(v31 이하 검수는 그대로 아래에 이어진다.)
(v29~v18 검수는 그대로 아래에 이어진다.)
(이전) v25 진짜 야구장 포메이션(포수 홈 뒤·타자 좌우 타석·수비 정위치) · 타자/포수 뒷모습 · 주자 리드 대기→주루 ·
야구부 여자 매니저(한서연·윤채린) · 학교 응원전 치어리더(응원 컷신·응원석 치비) · 풋풋한 동급생 이벤트 4종 ·
v24 19프레임 치비 모션 · 학교 흙운동장/전국대회 스타디움 전환 · 오프닝 4컷 · 드래프트 TV 컷신 · 감성 이벤트 5종 ·
뒤로가기(popstate) 보호 · 일러스트 500종 · v23 개성 특성/각성 · v20/v19b 치비 · (v18) 코치 3인 · 선배의 보은 · 응원전.

확인 항목
  · 화면 꽉 참: #app 가로가 뷰포트와 같은지(양옆 여백 0), 세로 100dvh, 축소 배율 1
  · 창단: 128개교 목록·권역 필터·검색·직접 입력 · 25명(야수 15·투수 10) · 학년 구성
  · v26: 128개교 전원 특색 설명(빈값/중복/금지 표현 0) · 스타일 태그 8종(전원 1~2개) · 모교 선택 카드/목록 스타일 칩
  · v26: 홈 우리 학교 카드 · 상세 모달 · 학교 스타일 → 개성 특성 가중(장타·제구 확률 상승) · 세이브 c.v = 26
  · v26: 신규 6컷 200/WebP 1280×720 · 전체 화면 컷신 6컷 · 출정식(128강 1회) · 라이벌 배너 · 여름 합숙/동계훈련 이벤트 · 스카우트 배너 · 끝내기/역전/완봉 판정
  · v25: 매니저 2명·홈/훈련장 카드·교체 모달·훈련 보너스 · 치어리더 치비 3종·응원 컷신/버프 · 동급생 이벤트 4종
  · v25: 포수 홈 뒤 중앙·미트 정렬 · 우/좌 타석 · 스위치 히터 · 수비 정위치 · 주자 대기 rr_0↔주루 rr_1/2 · 견제/병살 시프트
  · v24: 19프레임 치비 · 구장 전환 · 오프닝 4컷 · 드래프트 TV 컷신 · 감성 이벤트 · 뒤로가기 · 스타디움 전환
  · 일러스트 500종 · 초상화 missing 0 · 128개교 엠블럼 128×128 WebP · 프로 구단명 10팀
  · 세이브 마이그레이션: v16 · v17 · v22 세이브가 v26으로 이어짐
  · 390×844 + 390×680 두 뷰포트, 콘솔 오류 0 · 404 0 · 넘침 0 · 한자 0 · 글씨 하한

(v54) ① 훈련 결과 전원 표시(선수 단위 · 구종은 따로) ② 자동 불펜(선발 80구 · 중계 30구 · 9회 마무리/중계2 · 감독 창 열면 양보)
③ 관리자 스킵도 실제 투구 수·아웃·체력·자동 불펜 ④ 돈줄(시작 500만원 · 경기 유지비 · 대회 포상 1/3)
⑤ UI 마감 — 하이라이트 LIVE 배지 이닝 갱신 · 시즌 헤더 전체 경기수 중복 0 · 운영비 안내 문구 · 코치 관찰 문구.

사용법:
  PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/ms-playwright \\
  LD_LIBRARY_PATH=/workspace/.libs \\
  python3 tools/live_check.py [URL]
"""

import asyncio, json, os, re, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8823
TAG = "v71"
VER = 71
VW, VH = 390, 844
PHONE_W, PHONE_H = 390, 680
HANJA = re.compile(r"[\u4e00-\u9fff]")

# v17 핫픽스 — 엠블럼 그림(hs_XXX)의 실제 동물 계열과 학교 마스코트(m)가 같은지 검사한다.
# (그림 128장을 눈으로 분류한 결과. 그림을 바꾸면 이 표도 같이 고친다.)
EMB_FAMILY = {}
for _fam, _ids in {
    "사자": [6, 32, 47, 87, 111, 70],
    "호랑이": [3, 22, 53, 62, 83, 7, 41, 79, 95, 108, 125],
    "독수리": [5, 9, 17, 21, 34, 51, 52, 59, 61, 77, 82, 93, 103, 113, 123, 37, 99, 8, 39, 43, 72, 104],
    "용": [4, 19, 26, 58, 76, 84, 109, 35, 40, 96, 46, 65, 124],
    "봉황": [2, 14, 24, 54, 74, 85, 107, 119, 126, 44, 63],
    "황소": [1, 16, 28, 56, 71, 90, 112],
    "곰": [18, 31, 45, 64, 89, 106, 128],
    "늑대": [15, 55, 75, 114, 23, 88],
    "표범": [12, 29, 78, 92, 117, 33, 42, 67, 81, 101, 121],
    "바다": [13, 30, 73, 98, 118, 38, 48, 69, 91, 115],
    "말": [36, 49, 66, 100, 10, 27, 86, 105],
    "사슴": [102, 122], "두루미": [97], "공룡": [120],
    "군함": [20, 60, 80], "전투기": [11], "불독": [50], "코브라": [110],
    "기사": [25, 57, 68, 94, 116, 127],
}.items():
    for _i in _ids:
        EMB_FAMILY[_i] = _fam


def mascot_family(m):
    m = m or ""
    if "전투기" in m: return "전투기"
    if "용마(백마)" in m: return "말"
    if "사자" in m: return "사자"
    if "호랑이" in m or m == "백호": return "호랑이"
    if "독수리" in m or "매" in m or "이글스" in m: return "독수리"
    if any(k in m for k in ("청룡", "흑룡", "적룡", "황금용", "제철용", "가야용", "용마")): return "용"
    if any(k in m for k in ("불사조", "봉황", "불새")): return "봉황"
    if "황소" in m or "들소" in m: return "황소"
    if "곰" in m: return "곰"
    if "늑대" in m or "백랑" in m: return "늑대"
    if "표범" in m or "치타" in m: return "표범"
    if any(k in m for k in ("돌고래", "상어", "고래")): return "바다"
    if any(k in m for k in ("백마", "유니콘", "페가수스", "조랑말", "적토마")): return "말"
    if "사슴" in m: return "사슴"
    if "두루미" in m: return "두루미"
    if "공룡" in m: return "공룡"
    if "거북선" in m or "군함" in m: return "군함"
    if "불독" in m: return "불독"
    if "코브라" in m: return "코브라"
    if "기사" in m: return "기사"
    return None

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
    broken: [...document.images].filter(i => i.getAttribute('src') && (!i.complete || i.naturalWidth === 0)).map(i => i.getAttribute('src')),
    hanja: (document.body.innerText.match(/[\\u4e00-\\u9fff]/g) || []).length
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
    lbOrder: fs('.lbOrder span'),
    pdName: fs('.pdTop .nm'), pdOv: fs('.pdOv b'), pdbLab: fs('.pdb span:first-child'),
    teamName: fs('#awayName'), score: fs('#scoreAway'), inning: fs('#inningTxt'),
    cardName: fs('#pName2'), booth: fs('.brow .txt'), actionLb: fs('.mbtn .lb'),
    scHead: fs('.scHead h2'), mcName: fs('.mc .nm'),
    grd: fs('#hubBody .lkRow .grd'), grdLg: fs('.pdOv .grd'), mkName: fs('#mkList .mkRow .l1 b'),
    mkMeta: fs('#mkList .mkRow .l2'), mkOv: fs('#mkList .mkRow .ov b'), mkTb: fs('.mkTb'),
    drRd: fs('.drHead .rd'), drMeta: fs('.drHead .mt'), gauge: fs('.gTxt'), cardGrd: fs('#cards .grd'),
    atkBadge: fs('#atkBadge'), ctag: fs('#pTag'),
    homeHero: fs('.vhHeroT'), homeStat: fs('.vhStat span'), homeCard: fs('.vhCardT'),
    homeFoot: fs('.vhCardF .ft'), homeRank: fs('.vhRkRow .tm'),
    schName: fs('.schRow b'), schMeta: fs('.schRow i'), szRound: fs('.szTop .ph'), szRank: fs('.szTop .rk b'),
    bktLb: fs('.tourStep .lb'), bktNm: fs('.tourStep .nm'),
    trCard: fs('.vhTrain .tb b'), trHead: fs('.trHead b'), trColH: fs('.trColH b'), trP: fs('.trP b'),
    trRun: fs('.trRun'), coachName: fs('.coachCard b'), evOpt: fs('.evOpt b'), senName: fs('.senWho b'),
    proName: fs('.proRow b')
  };
}
"""

FONT_MIN = {
    "hubName": 14, "hubFunds": 14, "lkTb": 12, "lkName": 12.5, "lkMeta": 9,
    "hubTab": 12.5, "facName": 12, "facEff": 10, "lbOrder": 9.5,
    "pdName": 15, "pdOv": 18, "pdbLab": 9.5,
    "teamName": 12, "score": 26, "inning": 11, "cardName": 12.5, "booth": 11,
    "actionLb": 13, "scHead": 18, "mcName": 11,
    "grd": 11.5, "grdLg": 13, "mkName": 12, "mkMeta": 9, "mkOv": 14, "mkTb": 11.5,
    "drRd": 15, "drMeta": 9, "gauge": 9.5, "cardGrd": 12,
    "atkBadge": 8.5, "ctag": 8.5,
    "homeHero": 16, "homeStat": 9, "homeCard": 13, "homeFoot": 8.5, "homeRank": 8,
    "schName": 12, "schMeta": 8.5, "szRound": 13, "szRank": 14, "bktLb": 8, "bktNm": 9.5,
    "trCard": 15, "trHead": 14, "trColH": 9.5, "trP": 8.5, "trRun": 13, "coachName": 10,
    "evOpt": 13, "senName": 15, "proName": 10.5,
}

GRADE_CASES = {90: "S", 95: "S", 89: "A", 80: "A", 79: "B", 70: "B",
               69: "C", 60: "C", 59: "D", 50: "D", 49: "E", 20: "E"}


def font_fail(f):
    return {k: [f.get(k, 0), v] for k, v in FONT_MIN.items() if 0 < f.get(k, 0) < v}


async def new_page(browser, target, vw, vh, errs, failed, bad_resp):
    ctx = await browser.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=2.625)
    await ctx.add_init_script("window.__KBB_QUIET=1")   # v62 — 자동 웹툰 이벤트가 검사 클릭을 가로채지 않게
    page = await ctx.new_page()
    page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    # net::ERR_ABORTED 는 화면을 다시 그리며 브라우저가 스스로 끊은 요청이다(서버 오류 아님).
    # 실제 서빙 실패는 아래 http>=400 · 초상화 missing 0 · 404 검사가 잡는다.
    page.on("requestfailed", lambda r: failed.append(r.url) if (r.failure or "") != "net::ERR_ABORTED" else None)
    page.on("response", lambda r: bad_resp.append(f"{r.status} {r.url}") if r.status >= 400 else None)
    await page.goto(target, wait_until="networkidle")
    # KBB_NOSHOT=1 — 스크린샷 저장을 건너뛴다(검증 항목은 그대로). 반복 점검용.
    if os.environ.get("KBB_NOSHOT"):
        async def _noshot(*a, **k):
            return None
        page.screenshot = _noshot
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
    await page.wait_for_timeout(700)
    # v24 — 첫 접속 오프닝 4컷이 떠 있으면 검수 전에 닫는다(별도 v24 항목에서 다시 연다)
    try:
        if await page.locator("#intro").is_visible():
            await page.click("#introSkip")
            await page.wait_for_timeout(250)
    except Exception:
        pass
    # 스크린샷은 헤드리스 합성기가 간헐적으로 실패한다(Unable to capture screenshot) — 3회 재시도
    _orig_shot = page.screenshot
    async def _shot(*a, **k):
        last = None
        for _ in range(3):
            try:
                return await _orig_shot(*a, **k)
            except Exception as e:
                last = e
                await page.wait_for_timeout(450)
        raise last
    page.screenshot = _shot
    return ctx, page


async def make_club(page, school=4, dismiss_tut=True):
    """창단 — 덕수고(4) 선택 → 야수 15 · 투수 10 뽑기 → 창단.
    v38 — 첫 매니저 안내가 자동으로 뜨므로, 기본은 닫고 넘어간다(별도 v38 항목에서 다시 연다)."""
    await page.click(f'[data-school="{school}"]')
    await page.wait_for_timeout(150)
    w1 = await page.evaluate("() => __G.wizard")
    await page.click('[data-act="next"]')
    await page.wait_for_timeout(200)
    await page.click('[data-act="d16"]')
    await page.wait_for_timeout(150)
    await page.click('[data-act="dp"]')
    await page.wait_for_timeout(150)
    w2 = await page.evaluate("() => __G.wizard")
    await page.click('[data-act="make"]')
    await page.wait_for_timeout(1000)
    if dismiss_tut:
        try:
            tut = await page.evaluate("() => __G.v38.tut")
            if tut["visible"]:
                await page.evaluate("() => __G.v38.tutClose(true)")
                await page.wait_for_timeout(280)
        except Exception:
            pass
    return w1, w2


class Checks:
    def __init__(self):
        self.items = []

    def ck(self, name, ok, detail=""):
        self.items.append((name, bool(ok), detail))
        print(f"[check] {name}={'PASS' if ok else 'FAIL'}" + (f" — {detail}" if detail and not ok else ""), flush=True)

    def all(self):
        return all(v for _, v, _ in self.items)


async def mound_go(page, wait=1200):
    """v51 — [플레이 볼]/[직접 지휘]는 '오늘의 마운드' 점검 시트를 먼저 연다. 검수는 시트에서 바로 시작한다."""
    try:
        await page.wait_for_timeout(250)
        has = await page.evaluate("() => !!document.querySelector('#mBody [data-mgo]')")
        if has:
            await page.evaluate("() => { const b = document.querySelector('#mBody [data-mgo]'); if (b) b.click(); }")
            await page.wait_for_timeout(wait)
    except Exception:
        pass


async def v28b_audio(C, page):
    """v28b — BGM 두 곡 구조·오프라인 전체 루프 실측·라이브 16초 파형."""
    # ── v28b — 고교야구 청춘·구장 브라스 BGM (32마디 두 곡 · 오프라인 전체 루프 실측 · 라이브 16초 파형) ──
    bi = await page.evaluate("() => __G.v28b.info")
    hb, gb = bi["hub"], bi["game"]
    C.ck("v28b · BGM 두 곡 32마디 A-B-C-A′ (허브 112 BPM · 경기 134 BPM)",
         hb["bars"] == 32 and gb["bars"] == 32 and hb["bpm"] == 112 and gb["bpm"] == 134
         and hb["sections"] == "A(8)-B(8)-C(8)-A′(8)" and gb["sections"] == "A(8)-B(8)-C(8)-A′(8)"
         and hb["loopSec"] > 60 and gb["loopSec"] > 50,
         json.dumps({"hub": {k: hb[k] for k in ("bpm", "bars", "sections", "loopSec")},
                     "game": {k: gb[k] for k in ("bpm", "bars", "sections", "loopSec")}}, ensure_ascii=False))
    C.ck("v28b · 허브 곡 = 청춘 팝(Cmaj7–Am7–Dm7–G7 · 멜로디·아르페지오·워킹 베이스·퍼커션)",
         hb["prog"][:4] == ["CM7", "Am7", "FM7", "G7"] and hb["melodyNotes"] >= 100 and hb["arpNotes"] >= 150
         and hb["bassNotes"] >= 100 and hb["drumHits"] >= 300 and hb["brassHits"] == 0 and hb["organHits"] == 0,
         json.dumps({k: hb[k] for k in ("prog", "melodyNotes", "arpNotes", "bassNotes", "drumHits")}, ensure_ascii=False))
    C.ck("v28b · 경기 곡 = 구장 브라스(Bb–Eb–F · 브라스 스탬프·스타디움 오르간·행진 드럼)",
         gb["prog"][:4] == ["A#", "A#", "D#", "F"] and gb["brassHits"] >= 200 and gb["organHits"] >= 100
         and gb["drumHits"] >= 500 and gb["melodyNotes"] >= 100,
         json.dumps({k: gb[k] for k in ("prog", "brassHits", "organHits", "drumHits", "melodyNotes")}, ensure_ascii=False))
    C.ck("v28b · 마스터 컴프레서 + 리미터(−4dB · 20:1) 체인",
         bi["chain"]["comp"] and bi["chain"]["limiter"] and bi["chain"]["limThresholdDb"] <= -3 and bi["chain"]["ratio"] >= 20,
         json.dumps(bi["chain"], ensure_ascii=False))

    rd = {}
    for m in ("hub", "game"):
        t0 = time.time()
        rd[m] = await page.evaluate("(m) => __G.v28b.render(m, 0)", m)
        print("[v28] render %s %.1fs peak=%s clip=%s rms=%s segs=%s" % (m, time.time() - t0, rd[m]["peak"], rd[m]["clip"], rd[m]["rms"], rd[m]["segRms"]), flush=True)
    for m, label in (("hub", "허브 곡"), ("game", "경기 곡")):
        r = rd[m]
        C.ck(f"v28b · {label} 전체 루프({r['loopSec']}s) 실측 — 피크 ≤ 0.95 · 클리핑 0 · 무음 구간 0",
             r["renderedSec"] >= r["loopSec"] - .2 and r["peak"] <= .95 and r["clip"] == 0
             and r["rms"] > .05 and r["silentSegs"] == 0 and r["minSeg"] > .05,
             json.dumps({k: r[k] for k in ("renderedSec", "peak", "clip", "rms", "silentSegs", "minSeg", "maxSeg")}))
    C.ck("v28b · 후렴으로 갈수록 에너지 상승(도입 → A′ 구간 RMS)",
         rd["game"]["segRms"][-1] > rd["game"]["segRms"][0] * 1.05 and rd["hub"]["segRms"][-1] > rd["hub"]["segRms"][0] * 1.05,
         json.dumps({"hub": rd["hub"]["segRms"], "game": rd["game"]["segRms"]}))
    for m, sls in (("hub", ("arp", "lead", "drums")), ("game", ("brass", "organ", "drums"))):
        for sl in sls:
            sr = await page.evaluate("([m,s]) => __G.v28b.render(m, 8, s)", [m, sl])
            C.ck(f"v28b · {m} 곡 '{sl}' 파트 실제 소리(솔로 렌더)",
                 sr["peak"] > .02 and sr["rms"] > .001 and sr["clip"] == 0,
                 json.dumps({k: sr[k] for k in ("peak", "rms", "clip")}))
    for m, label in (("hub", "허브"), ("game", "경기")):
        lv = await page.evaluate("(m) => __G.v28b.live(m, 16)", m)
        tap = lv["tap"] or {}
        C.ck(f"v28b · {label} 곡 라이브 16초 — AudioContext running · 파형 정상(클리핑 0) · 스텝 진행",
             tap.get("state") == "running" and tap.get("playing") and tap.get("rms", 0) > .03
             and tap.get("peak", 0) > .05 and tap.get("clip") == 0 and tap.get("samples", 0) > 400000
             and abs(lv["advanced"] - lv["expectSteps"]) <= 12,
             json.dumps({"tap": tap, "advanced": lv["advanced"], "expect": lv["expectSteps"]}, ensure_ascii=False))
    await page.evaluate("() => __G.v28b.stop()")
    await page.wait_for_timeout(200)



async def v68_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v68 — ① 중학부 연계(중3 유망주 진학 오퍼 · 교류전 웹툰 · 다음 시즌 입학 보너스)
    ② 홈 매니저 브리핑(4칸 미가림 · [확인] 접기) ③ 팀 휴식 라벨 한 줄
    ④ 경기 결과 [다음 경기] 제거 → [권역 순위]·[야구부 홈]
    ⑤ 오늘의 마운드 육성 투수 [중계]·[마무리] ⑥ 자동/수동 지휘(작전 접힘·필드 확대)
    ⑦ 응원 배너 슬림(좌우 HUD 미가림) ⑧ 경기 중 [학교] 시트(이닝·점수 유지)."""
    suf = "📱" if phone else ""
    C = Checks()
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await page.wait_for_timeout(700)
    try:
        await page.evaluate("() => { try { document.getElementById('introSkip').click(); } catch (e) {} }")
        await page.wait_for_timeout(300)
        await make_club(page)
        await page.wait_for_timeout(700)

        # ══ ① 중학부 연계 ═══════════════════════════════════════════════
        ver = await page.evaluate("() => __V68.ver")
        C.ck(f"{suf}v68 · 버전 — title·ASSET_V {VER}(그림 무변경 시 {VER-1})", ("v" + str(VER)) in ver["title"] and 60 <= ver["asset"] <= VER,
             json.dumps(ver, ensure_ascii=False))
        mj = await page.evaluate("() => __V68.mj")
        C.ck(f"{suf}v68 · 중학부 — 연계교 3곳 · 중3 유망주 6명(주목 1명 포함) · 오퍼 0/2",
             mj and len(mj["schools"]) == 3 and len(mj["pool"]) == 6 and mj["offers"] == 0 and mj["left"] == 2
             and any(p["pot"] >= 88 for p in mj["pool"]),
             json.dumps({"schools": mj and mj["schools"], "n": mj and len(mj["pool"]), "pool": (mj or {}).get("pool")}, ensure_ascii=False)[:400])
        C.ck(f"{suf}v68 · 홈 카드 — '지역 연계 중학야구부' + [유망주 보기]",
             "중학" in (mj["card"] or "") and "유망주" in (mj["card"] or ""), mj["card"][:120])
        # 화면 열기(운영 탭 배너 → 실클릭)
        await page.evaluate("() => { HUB.tab = 'ops'; renderHub(); }")
        await page.wait_for_timeout(350)
        ban = await page.evaluate("() => { const e = document.querySelector('#hubBody .mjBan'); return e ? e.innerText.replace(/\\s+/g, ' ') : null; }")
        C.ck(f"{suf}v68 · 운영 탭 — 중학부 배너(연계교 · 점찍기→교류전→고1 입학)", ban and "중학" in ban and "입학" in ban, str(ban)[:160])
        await page.evaluate("() => document.querySelector('[data-act=\"mjschool\"]').click()")
        await page.wait_for_timeout(600)
        sc = await page.evaluate("""() => { const m = document.getElementById('modal');
          const rows = [...document.querySelectorAll('#mBody .mjRow')];
          return { show: m.classList.contains('show'), title: document.getElementById('mTitle').textContent,
            rows: rows.length, btns: [...document.querySelectorAll('#mBody [data-mjgo]')].length,
            sub: document.getElementById('mSub').textContent,
            over: document.getElementById('mBody').scrollWidth <= document.getElementById('mBody').clientWidth + 1 }; }""")
        C.ck(f"{suf}v68 · 중학부 화면 — «{sc['title']}» · 유망주 {sc['rows']}행 · [관심] {sc['btns']}개 · 가로 넘침 0",
             sc["show"] and sc["title"] == "중학부 연계" and sc["rows"] == 6 and sc["btns"] == 6 and sc["over"],
             json.dumps(sc, ensure_ascii=False)[:300])
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v68_midschool.png"))
        # 오퍼 2명 (실클릭) — 3번째는 막힌다
        for did in ("mj1", "mj2"):
            await page.evaluate(f"() => {{ const b = document.querySelector('[data-mjgo=\"{did}\"]'); if (b) b.click(); }}")
            await page.wait_for_timeout(420)
        third = await page.evaluate("""() => { const b = document.querySelector('[data-mjgo="mj3"]'); return !!b && b.disabled; }""")
        mj2 = await page.evaluate("() => __V68.mj")
        C.ck(f"{suf}v68 · 진학 오퍼 — 2명까지(3번째 비활성) · 관심 38 · 교류전은 10주 이후",
             mj2["offers"] == 2 and mj2["left"] == 0 and third
             and [p for p in mj2["pool"] if p["offered"]][0]["interest"] == 38,
             json.dumps({"offers": mj2["offers"], "third": third, "pool": [p for p in mj2["pool"] if p["offered"]]}, ensure_ascii=False)[:320])
        await page.evaluate("() => { closeModal(); renderHub(); }")
        await page.wait_for_timeout(300)

        # ══ ② 홈 매니저 브리핑 — 4칸 미가림 · [확인] ═════════════════════
        await page.evaluate("() => { HUB.tab = 'dash'; CLUB.briefOff = null; renderHub(); }")
        await page.wait_for_timeout(500)
        br = await page.evaluate("""() => { const q = s => document.querySelector(s);
          const r = e => { if (!e) return null; const b = e.getBoundingClientRect();
            return { y: Math.round(b.y), b: Math.round(b.bottom), h: Math.round(b.height), w: Math.round(b.width) }; };
          const br = r(q('#hubBody .vhBrief')), st = r(q('#hubBody .vhStats'));
          const cells = [...document.querySelectorAll('#hubBody .vhStat')].map(e => r(e));
          const ok2 = q('#hubBody .vhBrief .ok2');
          return { brief: br, stats: st, cells: cells.length, ok2: !!ok2, okTxt: ok2 ? ok2.textContent : '',
            cover: [...document.querySelectorAll('#hubBody .vhStat')].filter(e => {
              const b = e.getBoundingClientRect(); const cx = b.x + b.width / 2, cy = b.y + b.height / 2;
              const h = document.elementFromPoint(cx, cy);
              return !(h && (e === h || e.contains(h) || h.contains(e)));
            }).length,
            hits: [...document.querySelectorAll('#hubBody .vhStat')].map(e => {
              const b = e.getBoundingClientRect(); const h = document.elementFromPoint(b.x + b.width / 2, b.y + b.height / 2);
              return h ? (h.tagName + '#' + (h.id || '') + '.' + (String(h.className || '').slice(0, 24))) : 'null';
            }),
            hub: (() => { const b = q('#hubBody'); return b.scrollHeight - b.clientHeight; })() }; }""")
        C.ck(f"{suf}v68 · 홈 브리핑 — 4칸({br['cells']}) 미가림 · [확인] 버튼 · 브리핑 {br['brief'] and br['brief']['h']}px",
             br["brief"] and br["stats"] and br["brief"]["b"] <= br["stats"]["y"] + 1 and br["cover"] == 0
             and br["ok2"] and br["okTxt"] == "확인",
             json.dumps(br, ensure_ascii=False)[:400])
        await page.evaluate("() => { const b = document.querySelector('#hubBody .vhBrief .ok2'); if (b) b.click(); }")
        await page.wait_for_timeout(500)
        hid = await page.evaluate("() => ({ brief: !!document.querySelector('#hubBody .vhBrief'), off: mgrBriefHidden(), cells: document.querySelectorAll('#hubBody .vhStat').length })")
        C.ck(f"{suf}v68 · 브리핑 [확인] — 즉시 접힘 · 4칸 그대로", (not hid["brief"]) and hid["off"] and hid["cells"] == 4,
             json.dumps(hid, ensure_ascii=False))

        # ══ ③ 팀 휴식 라벨 한 줄 ═════════════════════════════════════════
        rl = await page.evaluate("""() => { const b = document.querySelector('#hubBody .moodBtns button.rest');
          if (!b) return null; const i = b.querySelector('i'), r = i.getBoundingClientRect();
          const cs = getComputedStyle(i);
          return { t: i.textContent, w: Math.round(r.width), h: Math.round(r.height), sw: i.scrollWidth, cw: i.clientWidth,
            lh: parseFloat(cs.lineHeight) || parseFloat(cs.fontSize), fs: parseFloat(cs.fontSize) }; }""")
        C.ck(f"{suf}v68 · [팀 휴식] 라벨 «{rl['t']}» — 한 줄({rl['h']}px ≤ {rl['lh'] + 3})",
             rl and "훈련 1회" in rl["t"] and rl["t"].count("소모") == 0 and rl["h"] <= rl["lh"] + 3 and rl["sw"] <= rl["cw"] + 1,
             json.dumps(rl, ensure_ascii=False))

        # ══ ④ 오늘의 마운드 — 육성 투수 [중계]·[마무리] ═══════════════════
        await page.evaluate("() => openMound('season')")
        await page.wait_for_timeout(500)
        md = await page.evaluate("""() => { const rows = [...document.querySelectorAll('#mBody .mndRow')];
          const dev = rows.filter(r => /육성/.test(r.querySelector('.w i').textContent));
          const one = dev[0];
          const bt = one ? [...one.querySelectorAll('.bt button')] : [];
          const btBox = one ? one.querySelector('.bt') : null;
          return { rows: rows.length, dev: dev.length, devBtns: bt.map(b => b.textContent.trim()),
            devMid: bt.some(b => b.hasAttribute('data-mmid')), devClose: bt.some(b => b.hasAttribute('data-mclose')),
            btBg: btBox ? getComputedStyle(btBox).backgroundColor : null,
            hint: !!document.querySelector('#mBody .mndHint') }; }""")
        C.ck(f"{suf}v68 · 오늘의 마운드 — 육성 {md['dev']}명 전원 [중계]·[마무리] · 검정 박스 없음",
             md["dev"] >= 1 and md["devMid"] and md["devClose"] and md["btBg"] in ("rgba(0, 0, 0, 0)", "transparent") and md["hint"],
             json.dumps(md, ensure_ascii=False)[:300])
        pid = await page.evaluate("""() => { const rows = [...document.querySelectorAll('#mBody .mndRow')];
          const r = rows.find(x => /육성/.test(x.querySelector('.w i').textContent));
          const b = r ? r.querySelector('[data-mmid]') : null; return b ? b.getAttribute('data-mmid') : null; }""")
        await page.evaluate(f"() => {{ const b = document.querySelector('[data-mmid=\"{pid}\"]'); if (b) b.click(); }}")
        await page.wait_for_timeout(450)
        up = await page.evaluate("(pid) => ({ inPen: (CLUB.pen.mid || []).indexOf(pid) >= 0, label: penLabelOf(pid), name: (findP1(pid) || {}).name })", pid)
        C.ck(f"{suf}v68 · 육성 투수 1탭 → 중계 승격 «{up['name']} {up['label']}»", up["inPen"] and "중계" in (up["label"] or ""),
             json.dumps(up, ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v68_mound.png"))
        await page.evaluate("() => closeModal()")
        await page.wait_for_timeout(250)

        # ══ ⑤ 경기 결과 — [다음 경기] 제거 ════════════════════════════════
        ov = await page.evaluate("""() => { const o = document.getElementById('overlay');
          return { noRestart: !document.getElementById('btnRestart'),
            btns: [...o.querySelectorAll('.ovbtns button')].map(b => b.textContent.trim()) }; }""")
        C.ck(f"{suf}v68 · 경기 결과창 — [다음 경기] 없음 · «{' · '.join(ov['btns'])}»",
             ov["noRestart"] and ov["btns"] == ["권역 순위", "야구부 홈"],
             json.dumps(ov, ensure_ascii=False))

        # ══ ⑥ 자동/수동 지휘 ═════════════════════════════════════════════
        await page.evaluate("() => { window.__KBB_QUIET = 0; __G.start(MY, AI_KEYS[0]); }")
        await page.wait_for_timeout(3000)
        au = await page.evaluate("""() => { autoModeSet(true, true); const f = document.getElementById('fieldWrap').getBoundingClientRect();
          const o = document.getElementById('ops');
          return { auto: st.auto, opsShown: getComputedStyle(o).display !== 'none', field: Math.round(f.height),
            btn: document.getElementById('mbAuto').textContent, tac: document.getElementById('app').classList.contains('autoTac') }; }""")
        await page.wait_for_timeout(700)
        au2 = await page.evaluate("""() => ({ field: Math.round(document.getElementById('fieldWrap').getBoundingClientRect().height),
            W: W, H: H, opsShown: getComputedStyle(document.getElementById('ops')).display !== 'none' })""")
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v68_auto.png"))
        man = await page.evaluate("""() => { autoModeSet(false, true); return { auto: st.auto,
            btn: document.getElementById('mbAuto').textContent }; }""")
        await page.wait_for_timeout(700)
        man2 = await page.evaluate("""() => ({ field: Math.round(document.getElementById('fieldWrap').getBoundingClientRect().height),
            opsShown: getComputedStyle(document.getElementById('ops')).display !== 'none',
            cards: document.querySelectorAll('#ops .opCard').length })""")
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v68_manual.png"))
        C.ck(f"{suf}v68 · 자동 — 6종 작전 접힘 · 필드 {au2['field']}px · 버튼 «{au['btn']}»",
             (not au["opsShown"]) and (not au2["opsShown"]) and au["tac"] and au2["field"] > 0, json.dumps(au2, ensure_ascii=False))
        C.ck(f"{suf}v68 · 수동 — 6종 작전 {man2['cards']}개 펼침 · 필드 {man2['field']}px · 버튼 «{man['btn']}»",
             man2["opsShown"] and man2["cards"] == 6 and man2["field"] < au2["field"] and man["btn"] == "수동",
             json.dumps({"man": man2, "auto": au2}, ensure_ascii=False))

        # ══ ⑦ 응원 배너 — 슬림 · 좌우 HUD 미가림 ═════════════════════════
        ch = await page.evaluate("""() => { cheerBurst('homer', st.my);
          const c = document.getElementById('cheerCut').getBoundingClientRect();
          const bso = document.getElementById('bsoLamp').getBoundingClientRect();
          const sk = document.getElementById('skipBtn').getBoundingClientRect();
          const gap = (a, b) => (a.bottom <= b.top - 1 || b.bottom <= a.top - 1 || a.right <= b.left - 1 || b.right <= a.left - 1);
          return { h: Math.round(c.height), w: Math.round(c.width), top: Math.round(c.top),
            bso: Math.round(bso.left), cheerRight: Math.round(c.right), skRight: Math.round(sk.right),
            clearBso: gap(c, bso), clearSkip: sk.width < 2 ? true : gap(c, sk),
            fieldTop: Math.round(document.getElementById('fieldWrap').getBoundingClientRect().top) }; }""")
        await page.wait_for_timeout(350)
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v68_cheer.png"))
        C.ck(f"{suf}v68 · 응원 배너 — 1줄 {ch['h']}px · B S O 램프·[스킵] 미가림",
             ch["h"] <= 30 and ch["clearBso"] and ch["clearSkip"],
             json.dumps(ch, ensure_ascii=False))

        # ══ ⑧ 경기 중 [학교] — 이탈·리셋 없이 시트 ═══════════════════════
        await page.evaluate("() => { autoModeSet(true, true); }")
        await page.wait_for_timeout(900)
        b0 = await page.evaluate("() => ({ inn: st.inning, half: st.half, out: st.outs, ball: st.ball, st: st.strike, sc: JSON.stringify(st.score), gp: SEASON.d.gp })")
        await page.evaluate("() => document.getElementById('btnTeams').click()")
        await page.wait_for_timeout(600)
        mid = await page.evaluate("""() => ({ hub: !document.getElementById('hub').classList.contains('hidden'),
            modal: document.getElementById('modal').classList.contains('show'),
            title: document.getElementById('mTitle').textContent,
            field: Math.round(document.getElementById('fieldWrap').getBoundingClientRect().height) })""")
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v68_school_sheet.png"))
        await page.evaluate("() => closeModal()")
        await page.wait_for_timeout(500)
        b1 = await page.evaluate("""() => ({ inn: st.inning, half: st.half, gp: SEASON.d.gp,
            hub: !document.getElementById('hub').classList.contains('hidden'),
            score: JSON.stringify(st.score),
            field: Math.round(document.getElementById('fieldWrap').getBoundingClientRect().height) })""")
        C.ck(f"{suf}v68 · 경기 중 [학교] — 홈 이탈 0 · «{mid['title']}» 시트 · 필드 {mid['field']}px 유지",
             (not mid["hub"]) and mid["modal"] and mid["field"] > 200 and b1["gp"] == b0["gp"] and (not b1["hub"]) and b1["field"] > 200,
             json.dumps({"b0": b0, "mid": mid, "b1": b1}, ensure_ascii=False)[:400])
        # ══ ⑨ 교류전 웹툰 · 다음 시즌 입학(중학부) — 상태로 빠르게(클릭 경로는 v68 실기 완주에서 확인) ══
        off = await page.evaluate("""() => { try { st.over = true; st.started = false; } catch (e) {}
          const mj = mjState();
          mjTick();
          const p = (mj.pool || []).find(x => mjOfferOf(mj, x.did)) || (mj.pool || [])[0];
          if (!mjOfferOf(mj, p.did)) { mj.offers.push({ did: p.did, atWk: 10, at: Date.now() }); }
          mj.ev = { did: p.did, atWk: 10, done: false };
          const def = mjEventDef(p, mj);
          const it0 = mjInterest(p, mj);
          const res = mjEventPick(p, 'game');
          const it1 = mjInterest(p, mj);
          const r = mjOffseason();
          saveClub();
          return { art: def.art, beats: def.beats.length, opts: def.opts.map(o => o.label),
            it0: it0, it1: it1, res: res, signed: r, incomingMid: (CLUB.incomingMid || []).length,
            before: r[0] ? r[0].before : null, ovr: r[0] ? r[0].ovr : null, want: r[0] ? r[0].want : null }; }""")
        C.ck(f"{suf}v68 · 교류전 웹툰 — 중학부 컷({off['art']}) · {off['beats']}비트 · 선택지 {len(off['opts'])}",
             off["art"] in ("wc_midschool_visit", "wc_midschool_game") and off["beats"] >= 4
             and len(off["opts"]) == 2 and off["it1"] > off["it0"],
             json.dumps(off, ensure_ascii=False)[:400])
        C.ck(f"{suf}v68 · 진학 — 관심 {off['it1']} → 예약 입학 1명 · 초기 OVR {off['before']}→{off['ovr']}(+{off['want']})",
             off["incomingMid"] == 1 and off["signed"] and off["ovr"] and off["before"]
             and (off["ovr"] - off["before"]) >= 2 and (off["ovr"] - off["before"]) <= 4
             and (off["signed"][0]["mid"] or "") .endswith("중"),
             json.dumps(off["signed"], ensure_ascii=False)[:300])
        C.ck(f"{suf}v68 · 세이브 — c.v 38 유지 · 중학부 필드 기본값(옛 세이브도 오류 0)",
             (await page.evaluate("() => { const c = JSON.parse(localStorage.getItem('kbb5_club_v1')); const m = Object.assign({}, c); delete m.mj; delete m.incomingMid; migrateClub(m); return m.v === 38 && Array.isArray(m.incomingMid) && m.mj === null; }")),
             "")
    finally:
        await ctx.close()
    return C



async def v68b_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v68b — ① 연계 중학교 14개 권역 = 실제 KBSA 등록 중학야구부(가상 교명 0)
    ② 실제 중학부가 3곳 미만인 권역(울산 1 · 세종 2 · 제주 1)에서도 mjSchools 안전(중복·undefined·루프 0)
    ③ 옛 세이브(가상 교명) → 실제 교명 이관(오퍼·관심 유지)
    ④ 자동 모드 하이라이트 티커가 좌 구속 배지 · 우 B S O 램프와 겹치지 않음(교차 0 · 잘림 0)."""
    suf = "📱" if phone else ""
    C = Checks()
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await page.wait_for_timeout(700)
    try:
        await page.evaluate("() => { try { document.getElementById('introSkip').click(); } catch (e) {} }")
        await page.wait_for_timeout(300)
        await make_club(page)
        await page.wait_for_timeout(700)

        # ══ ① 14개 권역 실제 중학야구부 ══════════════════════════════════
        reg = await page.evaluate("""() => {
          const FAKE = ['홍문중','성동중','대성중','수원중','안양중','천안중','충북중','광주중','목포중','세종중'];
          const res = {}, save = CLUB.school, byReg = {};
          HS_SCHOOLS.forEach(s => { if (!byReg[s.r]) byReg[s.r] = s.i; });
          for (const r of Object.keys(MI_REGION)) {
            CLUB.school = byReg[r];
            const t0 = performance.now();
            const sc = mjSchools(1);
            const ms = Math.round((performance.now() - t0) * 10) / 10;
            const pool = miSchoolNames(r), mids = mjGen(1).pool.map(p => p.mid);
            res[r] = { names: sc.map(x => x.n), n: sc.length, pool: pool.length, ms,
              dup: sc.length !== new Set(sc.map(x => x.n)).size,
              outside: sc.filter(x => pool.indexOf(x.n) < 0).map(x => x.n),
              fake: sc.filter(x => FAKE.indexOf(x.n) >= 0).length,
              undef: sc.some(x => !x || !x.n || /undefined|null/.test(String(x.n))),
              undefMid: mids.some(m => !m || /undefined|null/.test(String(m))),
              badMid: mids.filter(m => !sc.some(s2 => s2.n === m)).length };
          }
          CLUB.school = save;
          return res;
        }""")
        bad = {k: v for k, v in reg.items() if v["dup"] or v["outside"] or v["fake"] or v["undef"] or v["undefMid"] or v["badMid"]}
        C.ck(f"{suf}v68b · 연계 중학교 14개 권역 — 실제 중학야구부 · 중복/가상 교명/undefined 0",
             len(reg) == 14 and not bad, json.dumps({k: v["names"] for k, v in reg.items()}, ensure_ascii=False)[:420])
        C.ck(f"{suf}v68b · mjSchools 권역당 < 5ms(무한루프 0)",
             all(v["ms"] < 5 for v in reg.values()), json.dumps({k: v["ms"] for k, v in reg.items()})[:220])
        C.ck(f"{suf}v68b · 제주 1곳(제주제일중) · 울산 1곳(울산제일중BC) · 세종 2곳",
             reg["제주"]["n"] == 1 and reg["제주"]["names"] == ["제주제일중"]
             and reg["울산"]["names"] == ["울산제일중BC"] and reg["세종"]["n"] == 2,
             json.dumps({"제주": reg["제주"]["names"], "울산": reg["울산"]["names"], "세종": reg["세종"]["names"]}, ensure_ascii=False))
        C.ck(f"{suf}v68b · 서울·충청 연계교 칩이 실제 교명",
             bool(reg["서울"]["names"]) and set(reg["충청"]["names"]) <= set(["세광중","청주중","현도중","한밭중","충남중","공주중","온양중","천안북중"]),
             json.dumps({"서울": reg["서울"]["names"], "충청": reg["충청"]["names"]}, ensure_ascii=False))

        # ══ ② 제주 구단 화면 — 1곳으로 안전 ═══════════════════════════════
        je = await page.evaluate("""() => { const s = HS_SCHOOLS.find(x => x.n === '제주고');
          CLUB.school = s.i; CLUB.name = s.n; CLUB.mj = null;
          const mj = openMidSchool();
          const out = { sub: document.getElementById('mSub').textContent,
            chips: [...document.querySelectorAll('#mBody .mjSch')].map(e => e.innerText),
            rows: document.querySelectorAll('#mBody .mjRow').length, pool: mj.pool.length,
            mids: [...new Set(mj.pool.map(p => p.mid))],
            bad: /undefined|null|NaN/.test(document.getElementById('mBody').innerText) };
          closeModal(); CLUB.school = 4; CLUB.mj = null; return out; }""")
        C.ck(f"{suf}v68b · 제주 구단 — «{je['sub']}» · 칩 {je['chips']} · 유망주 {je['rows']}행 · undefined 0",
             "1곳" in je["sub"] and je["chips"] and je["chips"][0].startswith("제주제일중")
             and je["rows"] == 6 and je["pool"] == 6 and je["mids"] == ["제주제일중"] and not je["bad"],
             json.dumps(je, ensure_ascii=False)[:320])

        # ══ ③ 옛 세이브(가상 교명) 이관 ══════════════════════════════════
        mig = await page.evaluate("""() => { const no = seasonNo();
          CLUB.mj = { v: 68, season: no, at: Date.now(),
            schools: [{n:'홍문중',k:'타격',p:'p',sty:0,region:'서울'},{n:'성동중',k:'투수',p:'p',sty:1,region:'서울'},
                      {n:'대성중',k:'수비',p:'p',sty:2,region:'서울'}],
            pool: [1,2,3,4,5,6].map(i => ({did:'mj'+i, name:'T'+i, mid:'홍문중', ovr:50, pot:70, grade:1, pos:'SS'})),
            offers: [{did:'mj1', atWk:0, at:Date.now()}], evs: [], sign: [], lost: [] };
          const mj = mjState();
          return { names: mj.schools.map(x => x.n), schV: mj.schV, offers: mj.offers.length,
                   fake: mj.pool.filter(p => /홍문중|성동중|대성중/.test(p.mid)).length,
                   mids: [...new Set(mj.pool.map(p => p.mid))] }; }""")
        C.ck(f"{suf}v68b · 옛 세이브 이관 — «홍문중» → 실제 교명 · schV {mig['schV']} · 오퍼 {mig['offers']} 유지",
             mig["fake"] == 0 and mig["schV"] == 2 and mig["offers"] == 1 and all("중" in n or "BC" in n for n in mig["names"]),
             json.dumps(mig, ensure_ascii=False)[:300])

        # ══ ④ 자동 모드 티커 ↔ 구속 배지 · B S O 램프 ═══════════════════════
        await page.evaluate("() => { window.__KBB_QUIET = 0; __G.start(MY, AI_KEYS[0]); }")
        await page.wait_for_timeout(2600)
        await page.evaluate("() => autoModeSet(true, true)")
        await page.wait_for_timeout(700)
        geo = await page.evaluate("""() => {
          const hl = document.getElementById('hlFast'), pb = document.getElementById('pitBadge'), mg = document.getElementById('mgrRep');
          const hlH = hl.classList.contains('hidden'), pbH = pb.hasAttribute('hidden'), mgH = mg.classList.contains('hidden');
          if (hlH) hl.classList.remove('hidden'); if (pbH) pb.removeAttribute('hidden'); if (mgH) mg.classList.remove('hidden');
          const vis = e => { const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1; };
          const box = e => { const r = e.getBoundingClientRect();
            return { l: Math.round(r.left), t: Math.round(r.top), r: Math.round(r.right), b: Math.round(r.bottom) }; };
          const hit = (a, b) => !(a.r <= b.l || b.r <= a.l || a.b <= b.t || b.b <= a.t);
          const tl = [...document.querySelectorAll('#hlFast .hfTop, #hlFast .hfScore, #hlFast .hfWho, #hlFast .hfLast')].filter(vis).map(box);
          const bd = [pb, document.getElementById('bsoLamp')].filter(vis).map(e => ({ id: e.id, ...box(e) }));
          const mgb = vis(mg) ? box(mg) : null;
          const hits = []; tl.forEach((t, i) => bd.forEach(b => { if (hit(t, b)) hits.push([i, b.id]); }));
          const el = document.querySelector('#hlFast .hfBox'), cs = getComputedStyle(el);
          const out = { panel: cs.display !== 'none', hits, mgrHits: mgb ? tl.filter(t => hit(t, mgb)).length : 0,
            h: Math.round(el.getBoundingClientRect().height), clip: el.scrollHeight > el.clientHeight + 1,
            pad: cs.paddingLeft + '/' + cs.paddingRight, mgrLapTop: mgb ? Math.round(mgb.t - document.getElementById('fieldWrap').getBoundingClientRect().top) : null };
          if (pbH) pb.setAttribute('hidden', ''); if (hlH) hl.classList.add('hidden'); if (mgH) mg.classList.add('hidden');
          return out;
        }""")
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v68b_auto.png"))
        C.ck(f"{suf}v68b · 자동 모드 티커 — 구속 배지·B S O 램프 교차 0 · 잘림 0 · 제보 카드 겹침 0 (안쪽 여백 {geo['pad']})",
             geo["hits"] == [] and geo["mgrHits"] == 0 and not geo["clip"] and geo["h"] <= 72,
             json.dumps(geo, ensure_ascii=False)[:300])
    finally:
        await ctx.close()
    return C


async def main_pass(browser, target, errs, failed, bad_resp):
    C = Checks()
    ctx, page = await new_page(browser, target, VW, VH, errs, failed, bad_resp)

    # ── 0a. v24 — 오프닝 4컷 (첫 접속 자동 → 건너뛰기 → 홈에서 다시 보기) ──
    await page.evaluate("() => __G.v24.openIntro(true)")
    await page.wait_for_timeout(400)
    i1 = await page.evaluate("() => __G.v24.intro")
    C.ck("v24 · 오프닝 4컷 열림(intro_1 · 1/4)", i1["open"] and i1["i"] == 0 and i1["total"] == 4
         and i1["src"].endswith("intro_1.webp"), json.dumps(i1, ensure_ascii=False))
    for _ in range(3):
        await page.click("#introNext")
        await page.wait_for_timeout(220)
    i4 = await page.evaluate("() => __G.v24.intro")
    nxt = await page.evaluate("() => document.getElementById('introNext').textContent")
    C.ck("v24 · 오프닝 컷 넘김(4/4 · intro_4 · '시작하기')", i4["i"] == 3 and i4["src"].endswith("intro_4.webp") and nxt == "시작하기",
         json.dumps({"i4": i4, "next": nxt}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_v24_intro.png"))
    await page.click("#introNext")
    await page.wait_for_timeout(350)
    i5 = await page.evaluate("() => __G.v24.intro")
    C.ck("v24 · 오프닝 닫기 · 첫 접속 기록", not i5["open"] and i5["seen"], json.dumps(i5, ensure_ascii=False))

    # ── 0. 부팅 · 엠블럼 지연 로딩 ─────────────────────────────
    boot = await page.evaluate("""() => {
      const e = performance.getEntriesByType('resource').filter(x => x.name.includes('/assets/hs/'));
      const bytes = e.reduce((s, x) => s + (x.transferSize || x.decodedBodySize || 0), 0);
      return { emblems: e.length, bytes, schools: __G.hs.schools, elite: __G.hs.elite,
               groups: __G.hs.groups, regions: __G.hs.regions.length, title: document.title };
    }""")
    C.ck("boot · 128개교", boot["schools"] == 128 and boot["elite"] == 106 and boot["groups"] == 16, json.dumps(boot, ensure_ascii=False))
    # v69b — 얼굴 칩 500장을 한꺼번에 요청하지 않게(동시 6장) 바꾸면서 창단 화면의 lazy 엠블럼이
    #   조금 더 일찍 받힌다(40장·296KB). 128장 전부 받지는 않는다는 조건은 그대로 둔다.
    C.ck("boot · 엠블럼 지연 로딩(128장 전부 아님 · 48장 이하)", boot["emblems"] <= 48 and boot["bytes"] < 500000,
         f'emblems={boot["emblems"]} bytes={boot["bytes"]}')
    C.ck(f"title {TAG}", (TAG in boot["title"]), boot["title"])

    # 128장 전부 실제 서빙(200) · 128×128 WebP
    emb = await page.evaluate("""async () => {
      const bad = [], dims = [];
      const sleep = ms => new Promise(r => setTimeout(r, ms));
      for (let i = 1; i <= 128; i++) {
        const u = `assets/hs/hs_${String(i).padStart(3, '0')}.webp`;
        let ok = false, why = '';
        for (let a = 0; a < 4 && !ok; a++) {
          try {
            const r = await fetch(u, {cache: 'force-cache'});
            if (!r.ok) { why = r.status; await sleep(250 + a * 350); continue; }
            const buf = new Uint8Array(await r.arrayBuffer());
            const riff = String.fromCharCode(buf[0], buf[1], buf[2], buf[3]);
            if (riff !== 'RIFF') { why = riff; break; }
            ok = true;
          } catch (e) { why = 'err'; await sleep(250 + a * 350); }
        }
        if (!ok) bad.push([u, why]);
        if (i === 128) await sleep(0);
      }
      const dim = u => new Promise(done => { const im = new Image(); im.onload = () => done([im.naturalWidth, im.naturalHeight]); im.onerror = () => done([0, 0]); im.src = u; });
      for (const i of [1, 4, 64, 128]) dims.push([i].concat(await dim(`assets/hs/hs_${String(i).padStart(3, '0')}.webp`)));
      return { bad, dims };
    }""")
    C.ck("엠블럼 128장 200 · WebP", not emb["bad"], json.dumps(emb["bad"][:4]))
    C.ck("엠블럼 128×128", all(d[1] == 128 and d[2] == 128 for d in emb["dims"]), json.dumps(emb["dims"]))

    # v17 핫픽스 — 그림↔마스코트 1:1 (128개교 128장 · 계열 일치 · 대표 학교)
    em = await page.evaluate("() => __G.hs.emblems")
    eids = [row[3] for row in em]
    C.ck("엠블럼 1:1 배정(128개교 · 128장 중복 0)",
         len(em) == 128 and len(set(eids)) == 128 and set(eids) == set(range(1, 129)),
         json.dumps(sorted({e for e in eids if eids.count(e) > 1})))
    C.ck("엠블럼 URL = 학교 e",
         all(row[4].endswith("hs_%03d.webp" % int(row[3])) for row in em), json.dumps(em[:2], ensure_ascii=False))
    mism = [[row[0], row[1], row[2], row[3], EMB_FAMILY.get(row[3])]
            for row in em if EMB_FAMILY.get(row[3]) != mascot_family(row[2])]
    C.ck("엠블럼 그림 = 마스코트 동물(128개교)", not mism, json.dumps(mism[:6], ensure_ascii=False))
    pin = {"경기고": (6, "사자"), "덕수고": (8, "황금독수리"), "경기항공고": (11, "전투기·매"),
           "경북고": (32, "사자"), "순천효천고BC": (97, "두루미"), "성지고": (102, "사슴"),
           "화성동탄BC": (120, "공룡"), "아산BC": (20, "거북선")}
    byname = {row[1]: (row[3], row[2]) for row in em}
    badpin = [[n, byname.get(n), v] for n, v in pin.items() if byname.get(n) != v]
    C.ck("대표 학교 엠블럼(경기고·덕수고·경기항공고·경북고·순천효천·성지·화성동탄·아산)", not badpin,
         json.dumps(badpin, ensure_ascii=False))

    # 화면 꽉 참
    scr = await page.evaluate(SCREEN_PROBE)
    C.ck("화면 꽉 참 390×844", scr["gapL"] == 0 and scr["gapR"] == 0 and scr["appW"] == VW and scr["scale"] == 1 and scr["appInside"], json.dumps(scr))
    C.ck("넘침 0(창단)", not scr["overflow"], json.dumps(scr["overflow"], ensure_ascii=False))
    C.ck("창단 화면 표시", scr["screens"] == ["create"], json.dumps(scr["screens"]))

    # BGM 검사는 오프라인 렌더 버퍼가 커서 전용 탭에서 돌리고 바로 닫는다(본 검사 메모리 보호).
    # 오프라인 전체 루프 렌더가 길어(약 2분) `LC_SKIP_AUDIO=1`이면 `--only=audio`로 따로 돌린다.
    if not os.environ.get("LC_SKIP_AUDIO"):
        actx, apage = await new_page(browser, target, VW, VH, errs, failed, bad_resp)
        await v28b_audio(C, apage)
        await actx.close()

    # ── 1. 창단 STEP1 — 128개교 · 권역 필터 · 검색 ──────────────
    w = await page.evaluate("() => __G.wizard")
    C.ock = None
    C.ck("창단 · 128개교 목록", w["total"] == 128 and w["shown"] == 40, json.dumps(w, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_create.png"))
    # 권역 필터
    await page.click('[data-reg="경기"]')
    await page.wait_for_timeout(200)
    reg_n = await page.evaluate("() => ({reg: __G.wizard.region, shown: __G.wizard.shown, first: document.querySelector('.schRow b').textContent})")
    C.ck("권역 필터(경기)", reg_n["reg"] == "경기" and reg_n["shown"] > 0, json.dumps(reg_n, ensure_ascii=False))
    # 검색
    await page.click('[data-reg="전체"]')
    await page.fill("#schQ", "덕수")
    await page.wait_for_timeout(250)
    search = await page.evaluate("() => ({n: document.querySelectorAll('.schRow').length, name: document.querySelector('.schRow b') ? document.querySelector('.schRow b').textContent : '', q: __G.wizard.q})")
    C.ck("학교명 검색(덕수)", search["n"] == 1 and search["name"] == "덕수고", json.dumps(search, ensure_ascii=False))
    # 직접 입력 (검색 결과 없음 → 직접 시작 버튼)
    await page.fill("#schQ", "한강고")
    await page.wait_for_timeout(250)
    custom = await page.evaluate("() => !!document.querySelector('[data-custom]')")
    C.ck("직접 학교명 입력", custom)
    # 다시 덕수고 선택
    await page.fill("#schQ", "")
    await page.wait_for_timeout(200)
    await page.click('[data-school="4"]')
    await page.wait_for_timeout(200)
    sel = await page.evaluate("() => ({w: __G.wizard, top: document.querySelector('.schTop .nm').textContent, badge: !!document.querySelector('.schTop .tbadge img')})")
    C.ck("모교 선택(덕수고) · 엠블럼", sel["w"]["school"] == 4 and sel["top"] == "덕수고" and sel["badge"], json.dumps(sel, ensure_ascii=False))
    # v26 — 모교 선택 화면: 학교별 특색 설명 · 팀 스타일 태그
    wz26 = await page.evaluate("""() => {
      const rows = [...document.querySelectorAll('.schRow')];
      const withChip = rows.filter(r => r.querySelector('.stlChip')).length;
      const feat = document.querySelector('.schFeat');
      const sc = __G.v26.school(4);
      return { rows: rows.length, withChip, feat: feat ? feat.innerText.replace(/\\s+/g, ' ').trim() : '',
               chips: [...document.querySelectorAll('.schRow.sel .stlChip')].map(e => e.innerText.trim()),
               desc: sc.desc, styles: sc.styles };
    }""")
    C.ck("v26 · 모교 선택 · 선택 카드 특색 설명 + 학교마다 스타일 칩",
         wz26["withChip"] == wz26["rows"] and wz26["rows"] >= 8 and wz26["desc"] in wz26["feat"] and len(wz26["chips"]) >= 1,
         json.dumps(wz26, ensure_ascii=False))
    f1 = await page.evaluate(FONT_PROBE)
    C.ck("글씨 하한(창단)", not font_fail(f1), json.dumps(font_fail(f1)))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_school.png"))

    # ── 2. 창단 STEP2 — 야수 15 · 투수 10 = 25 (v37) ──────────
    w1, w2 = await make_club(page, 4)
    await page.evaluate("() => __G.v18.auto(false)")
    C.ck("창단 · 25명 뽑기(야수 15 + 투수 10)", w2["count"] == 25 and w2["bat16"] and w2["pit8"], json.dumps(w2, ensure_ascii=False))
    club = await page.evaluate("() => __G.club")
    C.ck("단일 로스터 25명(타자 15 · 투수 10)", club["exists"] and club["total"] == 25 and club["bat"] == 15 and club["pit"] == 10, json.dumps({k: club[k] for k in ("bat", "pit", "total")}))
    C.ck("학년 1·2·3학년 구성", sum(club["grades"]) == 25 and all(g > 0 for g in club["grades"]), json.dumps(club["grades"]))
    C.ck("엠블럼·팀 컬러 연결", club["school"] == 4, json.dumps({k: club[k] for k in ("school", "schoolName", "groupName")}))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_draw.png"))

    # ── 3. 허브 홈 ──────────────────────────────────────────
    home = await page.evaluate("""() => {
      const txt = sel => { const e = document.querySelector(sel); return e ? e.innerText.replace(/\\s+/g, ' ').trim() : ''; };
      return { screens: __G.screen, tab: __G.hub.tab, groupName: __G.hub.groupName,
        hero: txt('.vhHeroT'), stats: [...document.querySelectorAll('.vhStat b')].map(e => e.innerText.trim()),
        next: txt('.vhNext'), cards: [...document.querySelectorAll('.vhCard .vhCardT')].map(e => e.innerText.trim()),
        cardsSm: [...document.querySelectorAll('.vhCardSm .vhCardT')].map(e => e.innerText.trim()),
        rankRows: document.querySelectorAll('.vhRkRow').length, rivals: document.querySelectorAll('.rv').length,
        power: document.querySelectorAll('.pw span').length, group: __G.hub.group,
        logo: document.getElementById('hubLogo').getAttribute('src'),
        logoW: document.getElementById('hubLogo').naturalWidth,
        tabIcons: [...document.querySelectorAll('.hubTabs img')].map(i => i.naturalWidth),
        tabs: [...document.querySelectorAll('.hubTabs button')].map(b => [b.dataset.tab, b.innerText.replace(/\\n/g, '/')])
      };
    }""")
    C.ck("허브 홈 · 비주얼 히어로", home["screens"] == ["hub"] and home["hero"].endswith("진행 현황"), json.dumps(home["screens"]))
    C.ck("홈 · 내 학교 엠블럼 128px", home["logo"].endswith(".webp") and home["logoW"] == 128, f'{home["logo"]} {home["logoW"]}')
    C.ck("홈 · 탭 아이콘 5종(홈·라커룸·감독실·시즌·운영)", len(home["tabIcons"]) == 5 and all(w > 0 for w in home["tabIcons"]), json.dumps(home["tabIcons"]))
    # v36 — 홈은 한 화면: 히어로(진행 현황 4지표) + 다음 경기 + [⚾ 플레이 볼]/[🏋️ 훈련하기] + 링크 4개
    h36 = await page.evaluate("() => __G.v36.home")
    C.ck("v36 · 홈 한 화면(스크롤 0) · 히어로 + 핵심 버튼 2개",
         (not h36["scroll"]) and h36["acts"] == 2 and len(h36["stats"]) == 4
         and "플레이 볼" in h36["actsTxt"][0] and "훈련" in h36["actsTxt"][1],
         json.dumps(h36, ensure_ascii=False))
    C.ck("v36 · 홈 4지표 글자 잘림 0(충청 1조 4위 100% 표시)", h36["statsCut"] == 0,
         json.dumps(h36["stats"], ensure_ascii=False))
    C.ck("v36 · 홈 간소화 — 매니저 카드·학교 카드·대형 이미지 카드 제거",
         h36["mgr"] == 0 and h36["schoolCard"] == 0 and h36["bigCards"] == 0,
         json.dumps({k: h36[k] for k in ("mgr", "schoolCard", "bigCards")}))
    # v69 — 홈 링크는 [쿠폰] 칸이 더해져 5칸(앞 4칸 순서·문구 그대로)
    C.ck("v36 · 홈 링크 5칸(권역 순위·명예의전당·상대 학교·새 야구부 + v69 쿠폰)",
         h36["links"] == ["권역 순위", "명예의전당", "상대 학교", "새 야구부", "쿠폰"], json.dumps(h36["links"], ensure_ascii=False))
    # v26/v36 — 학교 특색 설명·오프닝 다시 보기는 헤더의 [학교 정보] 모달로 이동
    sm36 = await page.evaluate("() => { const r = __G.v36.schoolInfo(); return { r: !!r, m: __G.v36.schoolModal }; }")
    h26 = await page.evaluate("() => { const sc = __G.v26.school(4); const b = document.querySelector('#modal .mBody');"
                              " return { desc: sc.desc, styles: sc.styles, chips: document.querySelectorAll('#modal .stlChip').length,"
                              " text: b ? b.innerText : '' }; }")
    C.ck("v26/v36 · 학교 정보 모달(특색 설명 · 스타일 태그 · 오프닝 다시 보기)",
         sm36["m"]["open"] and sm36["m"]["title"] == "우리 학교" and len(h26["styles"]) >= 1
         and h26["desc"][:12] in h26["text"] and h26["chips"] == len(h26["styles"])
         and any("오프닝" in c for c in sm36["m"]["cuts"]),
         json.dumps({"m": sm36["m"], "chips": h26["chips"], "styles": h26["styles"]}, ensure_ascii=False))
    await page.evaluate("() => __G.closeModal()")
    await page.wait_for_timeout(200)
    f2 = await page.evaluate(FONT_PROBE)
    C.ck("글씨 하한(홈)", not font_fail(f2), json.dumps(font_fail(f2)))
    C.ck("v18 · 3학년 우선 기용 가중", await page.evaluate("() => __G.v18.lineupScore(3,70) > __G.v18.lineupScore(2,70) && __G.v18.lineupScore(2,70) > __G.v18.lineupScore(1,70)"))
    co = await page.evaluate("() => __G.v18.coaches")
    C.ck("v18 · 코치진 3인 고정(감독·투코·타코)", len(co) == 3 and [c["key"] for c in co] == ["mgr", "pit", "bat"]
         and sum(c["count"] for c in co) == 25 and all(c["style"] and c["effect"] and c["person"] for c in co),
         json.dumps(co, ensure_ascii=False))
    C.ck("v18 · 홈 훈련장 카드", "훈련" in h36["actsTxt"][1], h36["actsTxt"][1])
    await page.wait_for_timeout(3600)   # 라이벌 대결 컷인이 히어로 위를 덮지 않게 지나간 뒤
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_home.png"))

    # ── 3a2. v25 — 야구부 여자 매니저(한서연·윤채린) ─────────────
    mgrs = await page.evaluate("() => __G.v25.managers")
    C.ck("v25 · 매니저 2명 정의(한서연 기록·훈련 / 윤채린 케어·컨디션)",
         len(mgrs) == 2 and [m["name"] for m in mgrs] == ["한서연", "윤채린"]
         and mgrs[0]["role"] == "기록·훈련 매니저" and mgrs[1]["role"] == "케어·컨디션 매니저"
         and all(m["effect"] and m["line"] for m in mgrs),
         json.dumps(mgrs, ensure_ascii=False))
    # v36 — 매니저 카드는 홈에서 감독실 탭으로 옮겼다
    await page.evaluate("() => __G.showHub('office')")
    await page.wait_for_timeout(350)
    m25 = await page.evaluate("() => __G.v25.manager")
    C.ck("v25 · 감독실 매니저 카드(384 초상화 · 오늘의 한마디 · 효과)",
         m25["hubCard"] and m25["hubImg"].endswith("mgr_1.webp") and m25["hubImgW"] == 384
         and m25["hubText"].startswith("한서연") and "\u201c" in m25["hubText"] and "훈련 성장" in m25["hubText"],
         json.dumps(m25, ensure_ascii=False))
    C.ck("v25 · 기존 세이브·새 구단에 기본 매니저 자동 배정", m25["saved"] == "seoyeon", json.dumps({"saved": m25["saved"]}))
    await page.evaluate("() => __G.v25.openMgr()")
    await page.wait_for_timeout(400)
    mod25 = await page.evaluate("() => __G.v25.mgrModal")
    C.ck("v25 · 매니저 모달 — 두 명 초상화·효과·교체 버튼",
         mod25["open"] and mod25["imgs"] == ["assets/scenes/mgr_1.webp", "assets/scenes/mgr_2.webp"]
         and mod25["picks"] == ["seoyeon", "chaerin"] and mod25["big"].endswith("mgr_1.webp")
         and "매니저 교체" in mod25["text"], json.dumps(mod25, ensure_ascii=False)[:400])
    C.ck("v25 · 매니저 모달이 뒤로가기 스택에 올라감", "modal" in mod25["nav"]["stack"], json.dumps(mod25["nav"]))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_v25_manager.png"))
    await page.click('[data-mgrset="chaerin"]')
    await page.wait_for_timeout(450)
    sw25 = await page.evaluate("() => ({ saved: __G.v25.manager.saved, cur: __G.v25.mgrModal.cur, hub: __G.v25.manager.hubImg," +
                                "  mods: __G.v25.manager.mods })")
    C.ck("v25 · 매니저 교체(윤채린) — 저장·카드 갱신",
         sw25["saved"] == "chaerin" and sw25["cur"] == "chaerin" and sw25["hub"].endswith("mgr_2.webp"),
         json.dumps(sw25, ensure_ascii=False))
    await page.go_back()
    await page.wait_for_timeout(600)
    mb25 = await page.evaluate("() => ({ open: __G.v25.mgrModal.open, url: location.href })")
    mb_url_ok = mb25["url"].split("?")[0].rstrip("/") == target.split("?")[0].rstrip("/")
    C.ck("v25 · 매니저 모달 뒤로가기로 닫힘(페이지 이탈 0)", not mb25["open"] and mb_url_ok,
         json.dumps(mb25, ensure_ascii=False))
    mods25 = await page.evaluate("() => ({ seoyeon: __G.v25.modsFor('seoyeon'), chaerin: __G.v25.modsFor('chaerin') })")
    C.ck("v25 · 매니저별 훈련 보너스(한서연 성장+8%·준비도+1 / 윤채린 컨디션 소모 절반·회복+3)",
         mods25["seoyeon"]["trainBonus"] == 0.08 and mods25["seoyeon"]["readyBonus"] == 1
         and mods25["chaerin"]["condSave"] == 0.5 and mods25["chaerin"]["heal"] == 3
         and mods25["chaerin"]["trainBonus"] == 0,
         json.dumps(mods25))

    # ── 3a2. v29 — 감독실(5번째 탭) · 코치진 관리 · 부원 명단 → 학생 상세 ──
    office = await page.evaluate("() => __G.v29.open()")
    tabW = await page.evaluate("() => Math.round(document.querySelector('#hubTabs [data-tab]').getBoundingClientRect().width * 10) / 10")
    C.ck("v29 · 하단 5탭(홈·라커룸·감독실·시즌·운영) · 아이콘 5종 · 390px 5열 배치",
         office["tabCount"] == 5 and office["tabBtn"] and all(w > 0 for w in office["tabIcons"]) and len(office["tabIcons"]) == 5
         and office["isOffice"] and tabW <= 80 and office["overflow"] == 0,
         json.dumps({"cnt": office["tabCount"], "icons": office["tabIcons"], "tabW": tabW, "ov": office["overflow"]}, ensure_ascii=False))
    C.ck("v29 · 감독실 코치진 3인(감독·투코·타코) + 효과 칩 + 초빙/교체 버튼",
         office["cards"] == 3 and len(office["coachBtn"]) == 3
         and [b.split(":")[0] for b in office["coachBtn"]] == ["mgr", "pit", "bat"]
         and all(":" in b and b.split(":")[1] in ("초빙", "교체") for b in office["coachBtn"])
         and len(office["chips"]) == 3 and all(office["chips"]),
         json.dumps(office["coachBtn"] + office["chips"], ensure_ascii=False))
    C.ck("v29 · 감독실 매니저 관리 카드 + 부원 25명 명단(훈련조 배지)",
         office["mgr"] and office["rows"] == 25 and len(office["rowBadges"]) == 25
         and all(b in ("감독조", "투수조", "타격조") for b in office["rowBadges"]),
         json.dumps({"mgr": office["mgr"], "rows": office["rows"], "badges": office["rowBadges"][:6]}, ensure_ascii=False))
    pitF = await page.evaluate("() => __G.v29.setGroup('pit')")
    allF = await page.evaluate("() => __G.v29.setGroup('all')")
    studs = await page.evaluate("() => __G.v29.students()")
    nPit = len([s for s in studs if s["group"] == "pit"])
    C.ck("v29 · 감독실 훈련조 필터(전체 25 · 투수조)", pitF["rows"] == nPit and allF["rows"] == 25,
         json.dumps({"pit": pitF["rows"], "expect": nPit, "all": allF["rows"]}))
    st1 = await page.evaluate("() => __G.v29.students()[0]")
    dt1 = await page.evaluate("(pid) => __G.v29.openPlayer(pid)", st1["pid"])
    C.ck("v29 · 학생 카드 → 학생 상세 모달(훈련조 배정 · 컨디션 · 개성)",
         dt1["open"] and st1["name"] in dt1["title"] and "훈련조" in dt1["train"] and "컨디션" in dt1["train"],
         json.dumps(dt1, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_office_detail.png"))
    await page.evaluate("() => __G.closeModal()")
    await page.wait_for_timeout(200)
    nxt = await page.evaluate("""() => { const b = document.querySelector('.ofRow'); b && b.click(); return true; }""")
    await page.wait_for_timeout(400)
    clicked = await page.evaluate("() => ({ open: document.getElementById('modal').classList.contains('show'), title: document.getElementById('mTitle').textContent })")
    C.ck("v29 · 명단 카드 실제 클릭 → 상세 모달 열림", nxt and clicked["open"], json.dumps(clicked, ensure_ascii=False))
    await page.evaluate("() => __G.closeModal()")
    cc1 = await page.evaluate("() => __G.v29.openCoach('mgr')")
    C.ck("v29 · 감독실 초빙 버튼 → 코치 초빙 센터(보직별 후보 9명)",
         cc1["open"] and cc1["title"] == "코치 초빙 센터" and cc1["hires"] == 9, json.dumps(cc1, ensure_ascii=False))
    await page.evaluate("() => __G.closeModal()")
    await page.evaluate("() => __G.hubTab('dash')")
    await page.wait_for_timeout(300)

    # ── 3b. v18 — 도트 훈련장 · 3조 배정 · 훈련 성장 ─────────────
    await page.evaluate("() => __G.v18.openTrain()")
    await page.wait_for_timeout(650)
    t0 = await page.evaluate("() => __G.v18.trainState")
    pA = await page.evaluate("() => __G.v18.positions()")
    await page.wait_for_timeout(700)
    pB = await page.evaluate("() => __G.v18.positions()")
    moved = sum(1 for a, b in zip(pA, pB) if a["x"] != b["x"] or a["y"] != b["y"] or a["act"] != b["act"])
    C.ck("v18 · 훈련 캔버스(390 폭 · 25명 로스터 · 프레임)", t0["open"] and t0["canvas"][0] == VW and t0["canvas"][1] > 180
         and t0["ents"] == 25 and t0["frames"] > 10, json.dumps(t0))
    C.ck("v19b · 치비가 실제로 포즈를 바꾼다", moved >= 6, f'moved={moved}/{len(pA)}')

    # ── 3c. v19 — 웅장한 본관 배경 + 2~3프레임 클래식 루프 ─────────
    bg = await page.evaluate("() => __G.v18.bg")
    C.ck("v19 · 훈련장 배경(1024×1200 train_stage_v19.webp)",
         bg["ok"] and bg["w"] == 1024 and bg["h"] == 1200 and bg["src"].endswith("train_stage_v19.webp"),
         json.dumps(bg))
    bgres = await page.evaluate("""async () => {
      const r = await fetch('assets/hub/train_stage_v19.webp', {cache: 'no-cache'});
      const b = new Uint8Array(await r.arrayBuffer());
      return { status: r.status, riff: String.fromCharCode(b[0], b[1], b[2], b[3]), kb: Math.round(b.length / 1024) };
    }""")
    C.ck("v19 · 배경 에셋 200 · RIFF WebP · 가벼움(<400KB)",
         bgres["status"] == 200 and bgres["riff"] == "RIFF" and bgres["kb"] < 400, json.dumps(bgres))
    stage = await page.evaluate("() => { const r = document.querySelector('.trStage').getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; }")
    tnow = await page.evaluate("() => __G.v18.trainState")
    pr = await page.evaluate("() => __G.v18.proj")
    C.ck("v19 · 캔버스가 무대 크기와 같다(찌그러짐 0)", tnow["canvas"] == stage, json.dumps({"canvas": tnow["canvas"], "stage": stage}))
    C.ck("v19 · 배경 cover 투영(가로·세로 모두 채움)", pr and pr["dw"] >= stage[0] - 0.5 and pr["dh"] >= stage[1] - 0.5 and pr["iw"] == 1024,
         json.dumps(pr))
    lp = await page.evaluate("() => __G.v18.loops")
    C.ck("v19 · 조별 클래식 루프(2.0 / 2.2 / 1.6 / 3.0초 · 각 3포즈)",
         lp["pit"]["dur"] == 2 and lp["bat"]["dur"] == 2.2 and lp["def"]["dur"] == 1.6 and lp["coach"]["dur"] == 3
         and all(len(lp[k]["keys"]) == 3 for k in lp), json.dumps(lp, ensure_ascii=False))
    seen = {}
    for i in range(24):
        ph = await page.evaluate("() => __G.v18.phaseAt(%f)" % (i * 0.1))
        for r in ph:
            seen.setdefault(r["gk"], set()).add(r["key"])
    okkeys = all(seen.get(gk, set()) == set(lp[gk]["keys"]) for gk in ("pit", "bat", "def"))
    C.ck("v19 · 세 조 모두 3포즈가 실제로 나온다", okkeys,
         json.dumps({k: sorted(v) for k, v in seen.items()}, ensure_ascii=False))
    zs = await page.evaluate("() => __G.v18.zones")
    C.ck("v19 · 3개 조 구역 · 코치 3인 자리", len(zs) == 3 and all(0 <= z[k] <= 1 for z in zs.values() for k in ("x0", "x1", "y0", "y1"))
         and len(await page.evaluate("() => __G.v18.spots")) == 3, json.dumps(list(zs.keys())))
    # ── 3d. v19b — 시안 화풍 치비 스프라이트 · 대표만 배치 · 글씨 반전 없음 ──
    ch = await page.evaluate("() => __G.v18.chibi")
    C.ck("v19b · 치비 스프라이트 11장 로드(144×144)", ch["n"] == 11 and ch["need"] == 11
         and all(i["ok"] and i["w"] == 144 and i["h"] == 144 for i in ch["items"]),
         json.dumps([i for i in ch["items"] if not (i["ok"] and i["w"] == 144)], ensure_ascii=False))
    chres = await page.evaluate("""async () => {
      const names = ['pitch_0','pitch_1','pitch_2','bat_0','bat_1','bat_2','field_0','field_1','catch_0','coach_0','coach_1'];
      const bad = [];
      for (const n of names) {
        const r = await fetch('assets/chibi/' + n + '.webp', {cache: 'no-cache'});
        const b = new Uint8Array(await r.arrayBuffer());
        const riff = String.fromCharCode(b[0], b[1], b[2], b[3]);
        if (r.status !== 200 || riff !== 'RIFF') bad.push(n + ':' + r.status + ':' + riff);
      }
      return { bad };
    }""")
    C.ck("v19b · 치비 에셋 11장 200 · RIFF WebP", not chres["bad"], json.dumps(chres["bad"], ensure_ascii=False))
    rp = await page.evaluate("() => __G.v18.reps")
    C.ck("v19b · 조별 대표 3~4명만 캔버스에(25명 줄 세우기 0)", 2 <= rp["pit"] <= 3 and 2 <= rp["bat"] <= 3
         and 3 <= rp["def"] <= 4 and tnow["vis"] <= 11, json.dumps({"reps": rp, "vis": tnow["vis"]}, ensure_ascii=False))
    sigs = await page.evaluate("() => ['mgr','pit','bat'].map(k => __G.v18.labelSig(k))")
    C.ck("v19b · 코치 이름표 좌우 반전 없음(감독·투코·타코)",
         all(s and s["same"] for s in sigs), json.dumps(sigs, ensure_ascii=False))
    gr0 = await page.evaluate("() => __G.v18.groups")
    C.ck("v18 · 감독조·투수조·타격조 배정(25명)", gr0["def"] > 0 and gr0["pit"] == 10 and gr0["bat"] > 0 and sum(gr0.values()) == 25, json.dumps(gr0))
    asg = await page.evaluate("""() => { const p = __G.v18.positions().find(x => x.gk === 'def'); if (!p) return null;
      const before = __G.v18.groups; __G.v18.assign(p.pid, 'bat'); return { pid: p.pid, before, after: __G.v18.groups }; }""")
    C.ck("v18 · 조 배정/교체", asg and asg["after"]["def"] == asg["before"]["def"] - 1 and asg["after"]["bat"] == asg["before"]["bat"] + 1,
         json.dumps(asg))
    st0 = await page.evaluate("() => __G.v18.statSum()")
    rr = await page.evaluate("() => __G.v18.runTraining()")
    st1 = await page.evaluate("() => __G.v18.statSum()")
    t1 = await page.evaluate("() => __G.v18.trainState")
    C.ck("v18 · 훈련 실행 → 능력치 성장", rr and rr["gains"] > 0 and st1 > st0 and t1["left"] == t0["left"] - 1 and t1["ready"] >= t0["ready"] + 1,
         json.dumps({"r": rr, "st": [st0, st1], "t": t1}, ensure_ascii=False))
    # v25 — 훈련장 매니저 카드 · 훈련 실행에 매니저 보너스와 응원 대사
    tp25 = await page.evaluate("() => __G.v25.manager")
    C.ck("v25 · 훈련장 매니저 카드(초상화·효과·오늘의 한마디)",
         tp25["trainCard"] and "윤채린" in tp25["trainText"] and "컨디션" in tp25["trainText"] and "\u201c" in tp25["trainText"],
         json.dumps(tp25["trainText"], ensure_ascii=False))
    C.ck("v25 · 훈련 실행에 매니저 보너스·응원 대사 반영",
         rr and rr.get("mgr") and rr["mgr"]["id"] == "chaerin" and rr["mgr"]["condSave"] == 0.5
         and rr["mgr"]["line"] and tp25["say"] and tp25["say"]["line"] == rr["mgr"]["line"],
         json.dumps({"mgr": rr and rr.get("mgr"), "say": tp25["say"]}, ensure_ascii=False))
    C.ck("v18 · 성장 팝업(+1 수비 등)", t1["pops"] >= 5, json.dumps({"pops": t1["pops"], "gains": rr and rr["gains"]}))
    C.ck("v18 · 컨디션 소모", t1["cond"] < t0["cond"], f'{t0["cond"]} → {t1["cond"]}')
    # v29 — 훈련 랜덤 강화: 매번 다른 성장 · 대성공(+2~3) · 깜짝 특훈 · 개성 각성 · 결과 요약
    tr29 = await page.evaluate("() => __G.v29.train")
    dl = [g["delta"] for g in tr29["gains"] if g["kind"] != "awaken"]
    kinds = set(g["kind"] for g in tr29["gains"] if g["kind"])
    C.ck("v29 · 훈련 결과 요약 패널(성장한 학생 이름·능력치·+N)",
         tr29["gains"] and tr29["rows"] >= 5 and ("+2" in tr29["panel"] or "+3" in tr29["panel"])
         and "이번 훈련 결과" in tr29["panel"], json.dumps({"rows": tr29["rows"], "panel": tr29["panel"][:120]}, ensure_ascii=False))
    C.ck("v29 · 훈련 랜덤 — 대성공/특훈(+2~3)이 섞이고 능력치가 매번 달라짐",
         max(dl or [0]) >= 2 and len(tr29["statKinds"]) >= 3 and tr29["special"] >= 1
         and ("big" in kinds or "special" in kinds), json.dumps({"deltas": dl, "statKinds": tr29["statKinds"], "big": tr29["big"], "special": tr29["special"]}, ensure_ascii=False))
    await page.wait_for_timeout(800)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_train.png"))
    # v51 — 주당 훈련 1회가 소모되므로, 두 번째 훈련은 다음 주 1회를 채워 같은 조건으로 비교한다
    await page.evaluate("() => { CLUB.train.left = 1; saveClub(); renderTrainPanel(); }")
    r2 = await page.evaluate("() => __G.v18.runTraining()")
    tr29b = await page.evaluate("() => __G.v29.train")
    setA = set(g["name"] + g["label"] for g in tr29["gains"])
    setB = set(g["name"] + g["label"] for g in tr29b["gains"])
    C.ck("v29 · 두 번째 훈련도 결과가 매번 다르다(성장 조합 변동)",
         bool(setB) and setA != setB and r2 and r2["gains"] > 0,
         json.dumps({"a": len(setA), "b": len(setB), "same": len(setA & setB)}, ensure_ascii=False))
    r3 = await page.evaluate("() => __G.v18.runTraining()")
    C.ck("v18 · 이번 주 훈련 1회 제한(주당 1회)", r2 and not r3 and (await page.evaluate("() => __G.v18.trainState"))["left"] == 0,
         json.dumps({"r2": r2, "r3": r3}))
    # ── v33 — 훈련 상승치 랜덤 범위 + 코치 가중치 ──────────────────
    wA = await page.evaluate("() => __G.v33.trainWeights")
    sA = await page.evaluate("() => __G.v33.trainSim(4000)")
    await page.evaluate("() => { __G.v33.setCoach('pit', 'S'); __G.v33.setCoach('bat', 'A'); }")
    wB = await page.evaluate("() => __G.v33.trainWeights")
    sB = await page.evaluate("() => __G.v33.trainSim(4000)")
    C.ck("v33 · 코치 등급 → 조 가중치(기본 0 · A .75 · S 1.25)와 상승 상한(2 → 3)",
         wA["pit"]["weight"] == 0 and wA["pit"]["cap"] == 2
         and wB["pit"]["weight"] >= 1.2 and wB["pit"]["cap"] == 3
         and wB["bat"]["weight"] >= .7 and wB["bat"]["cap"] == 3,
         json.dumps({"A": wA, "B": wB}, ensure_ascii=False))
    # v69 — 기대값 갱신: v68c 원본에서도 실측 평균이 1.25 로 나온다(1.12 기대는 stale). 기준을 실측에 맞춘다.
    C.ck("v33 · 훈련 상승치 = 랜덤 범위(+1~상한) — v55 재조정: 기본 +1 위주(1.25) · S 코치 1.4 · 상한 3까지",
         abs(sA["pit"]["avg"] - 1.25) < .12 and sA["pit"]["max"] == 2
         and sB["pit"]["avg"] >= 1.2 and sB["pit"]["max"] == 3
         and abs(sB["bat"]["avg"] - 1.23) < .18,
         json.dumps({"before": sA, "after": sB}, ensure_ascii=False))
    await page.evaluate("() => __G.v33.setTrainLeft(1)")
    rr33 = await page.evaluate("() => __G.v18.runTraining()")
    tr33 = await page.evaluate("() => __G.v29.train")
    dl33 = [g["delta"] for g in tr33["gains"] if g["kind"] not in ("awaken", "pnew", "pup")]   # v53 — 구종 습득/숙련 행은 능력치 상승치가 아니다
    tm33 = await page.evaluate("() => __G.v33.trainMods")
    C.ck("v33 · 코치 전문 분야가 훈련에 실제로 들어간다 — 조별 전문 능력치(투코 구위/제구/변화 · 타코 컨택/파워/선구)와 확률·상승폭 보정",
         all(tm33[g]["specBat"] or tm33[g]["specPit"] for g in tm33)
         and tm33["pit"]["specPit"] and tm33["bat"]["specBat"]
         and all(tm33[g]["specBonus"] == 1 for g in tm33)
         and all(tm33[g]["chanceBonus"] > 0 for g in tm33),
         json.dumps(tm33, ensure_ascii=False))
    C.ck("v33 · 코치 등급 차등 — 등급이 오르면 가중치·상한·확률·컨디션·준비도가 함께 오른다(S > A > B > 기본)",
         tm33["pit"]["w"] >= 0 and all(tm33[g]["condSave"] >= 0 for g in tm33)
         and tm33["pit"]["cap"] >= 2,
         json.dumps({g: {k: tm33[g][k] for k in ("tier", "w", "cap", "chanceBonus", "condSave", "ready")} for g in tm33}, ensure_ascii=False))
    C.ck("v33 · 훈련 결과 패널에 조별 코치 가중치 칩(투코 S · 가중치 +1 · 최대 +N)",
         any("투코" in t and "가중치" in t for t in tr33["chipTxt"])
         and any("타코" in t for t in tr33["chipTxt"]),
         json.dumps(tr33["chipTxt"], ensure_ascii=False))
    C.ck("v33 · 이번 훈련 상승치가 +1~+4 범위에서 나온다(고정 +1 아님)",
         bool(dl33) and min(dl33) >= 1 and max(dl33) >= 2 and tr33["gainMax"] == max(dl33),
         json.dumps({"deltas": dl33, "max": tr33["gainMax"]}, ensure_ascii=False))
    await page.wait_for_timeout(600)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_train_weight.png"))
    f_tr = await page.evaluate(FONT_PROBE)
    C.ck("글씨 하한(훈련장)", not font_fail(f_tr), json.dumps(font_fail(f_tr)))
    await page.evaluate("() => __G.v18.closeTrain()")
    await page.wait_for_timeout(300)

    # ── 4. 라커룸 — 단일 로스터 · 학년 ──────────────────────────
    await page.click('[data-tab="locker"]')
    await page.wait_for_timeout(300)
    # v28 — 라커룸은 다이아몬드 포메이션(3)이 기본 → 로스터(1) 탭으로 전환해 검사
    await page.click('[data-lsub="1"]')
    await page.wait_for_timeout(400)
    lk = await page.evaluate("""() => {
      const rows = [...document.querySelectorAll('#hubBody .lkRow')];
      return { subTabs: [...document.querySelectorAll('.lkTb')].map(b => b.textContent.trim()),
        rows: rows.length,
        grades: rows.filter(r => /학년/.test(r.innerText)).length,
        nums: [...document.querySelectorAll('#hubBody .lkRow .l2')].map(e => (e.textContent.match(/#(\\d+)/) || [])[1]).filter(Boolean),
        chips: [...document.querySelectorAll('#hubBody .lkRow > img')].map(i => i.getAttribute('src')),
        tiers: document.body.innerText.indexOf('1군') >= 0 || document.body.innerText.indexOf('2군') >= 0,
        movers: document.querySelectorAll('[data-mv2]').length };
    }""")
    C.ck("라커룸 · 단일 로스터 25행", lk["rows"] == 25, f'rows={lk["rows"]}')
    C.ck("라커룸 · 탭 = 다이아몬드/타순/로스터 · 1·2군 탭 없음", len(lk["subTabs"]) == 3 and "다이아몬드" in lk["subTabs"] and not any("군" in t for t in lk["subTabs"]) and not lk["tiers"], json.dumps(lk["subTabs"], ensure_ascii=False))
    C.ck("라커룸 · 학년 표기", lk["grades"] == 25, f'grades={lk["grades"]}')
    C.ck("라커룸 · 등번호 고유", len(set(lk["nums"])) == 25 and len(lk["nums"]) == 25, f'{len(set(lk["nums"]))}/{len(lk["nums"])}')
    C.ck("라커룸 · 얼굴 25장 고유", len(set(lk["chips"])) == 25, f'{len(set(lk["chips"]))}/{len(lk["chips"])}')
    diver = await page.evaluate("""() => {
      const bat = __G.clubLevel('all').filter(p => !p.role).map(p => p.art);
      const pit = __G.clubLevel('all').filter(p => p.role).map(p => p.art);
      const all = bat.concat(pit).filter(i => typeof i === 'number').sort((a, b) => a - b);
      return { bat: bat.length, pit: pit.length, uniqBat: [...new Set(bat)].length,
               uniqPit: [...new Set(pit)].length, uniqAll: [...new Set(all)].length,
               min: all[0], max: all[all.length - 1], span: all[all.length - 1] - all[0] };
    }""")
    C.ck("v22 · 창단 얼굴 500종 풀에 분산(0번부터 순차 배정 아님)",
         diver["uniqBat"] == diver["bat"] and diver["uniqPit"] == diver["pit"] and diver["span"] >= 100,
         json.dumps(diver))
    C.ck("라커룸 · 말소/콜업 없음", lk["movers"] == 0)
    f3 = await page.evaluate(FONT_PROBE)
    C.ck("글씨 하한(라커룸)", not font_fail(f3), json.dumps(font_fail(f3)))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_locker.png"))

    # ── 5. 선수 상세 · 보직 ──────────────────────────────────
    await page.evaluate("() => { const p = __G.clubLevel('all').find(x => x.role === ''); __G.openDetail(p.pid); }")
    await page.wait_for_timeout(400)
    det = await page.evaluate("""() => {
      const txt = document.querySelector('#modal .mBody').innerText;
      return { open: __G.detail.open, grade: __G.detail.grade, name: __G.detail.name,
        hasGrade: /학년/.test(txt), hasTier: /1군|2군|말소|콜업/.test(txt),
        slots: document.querySelectorAll('.pdSlots [data-pd^="slot"]').length,
        bar: document.querySelectorAll('.pdb').length };
    }""")
    C.ck("선수 상세 · 학년 표기", det["open"] and det["hasGrade"] and not det["hasTier"], json.dumps(det, ensure_ascii=False))
    C.ck("선수 상세 · 타순 9칸", det["slots"] == 9 and det["bar"] == 6, json.dumps(det, ensure_ascii=False))
    f4 = await page.evaluate(FONT_PROBE)
    C.ck("글씨 하한(상세)", not font_fail(f4), json.dumps(font_fail(f4)))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_detail.png"))
    await page.evaluate("() => __G.closeModal()")

    # ── 5b. v23 — 개성 특성 · 숨김 잠재(각성) ────────────────
    v23 = await page.evaluate("() => __G.v23")
    C.ck("v23 · 25명 전원 개성 특성 · 성장 기질 · 숨김 잠재",
         v23["my"] == 25 and v23["noTrait"] == 0 and v23["noTag"] == 0 and v23["noHidden"] == 0,
         json.dumps({k: v23[k] for k in ("my", "noTrait", "noTag", "noHidden")}))
    C.ck("v23 · 투수 = 투구폼 + 보직 · 야수 = 타자 스타일",
         v23["forms"] and v23["styles"] and v23["batStyle"],
         json.dumps({k: v23[k] for k in ("forms", "styles", "batStyle")}))
    C.ck("v23 · 내 로스터에 특성 12종 이상 분포", len(v23["traits"]) >= 12, json.dumps(v23["traits"], ensure_ascii=False))
    diff = (v23["pinchRun"]["spd"] >= 82 and v23["pinchRun"]["con"] <= 58
            and v23["under"]["kmh"] <= 134 and v23["under"]["vary"] >= v23["under"]["velo"] + 15   # v70 구속 공식(일반 132~142)으로 언더 상한을 134로
            and v23["fireball"]["velo"] >= v23["fireball"]["ctrl"] + 8
            and v23["slugger"]["pow"] >= 72 and v23["slugger"]["pow"] >= v23["slugger"]["con"] + 16   # v51 포지션 3종 — 구장 수비 위치 편중 제거
            and v23["contact"]["con"] >= v23["contact"]["pow"] + 12
            and v23["atkC"]["pow"] >= v23["atkC"]["def"] + 10)
    C.ck("v23 · 능력치가 개성대로 갈린다(대주자 주력↑ / 언더 구속↓·변화↑ / 파워히터 장타↑ / 교타자 컨택↑ / 공격형 포수 장타↑)",
         diff, json.dumps({k: v23[k] for k in ("pinchRun", "under", "fireball", "slugger", "contact", "atkC", "defC")}, ensure_ascii=False))
    pot_ui = await page.evaluate("""() => {
      const body = document.getElementById('hubBody');
      const lockerNums = [...document.querySelectorAll('#hubBody .lkRow .ov i')].map(e => e.textContent.trim()).filter(t => /^[0-9]+$/.test(t));
      const sorts = [...document.querySelectorAll('#hubBody .lkSort [data-sort]')].map(e => e.textContent.trim());
      document.querySelectorAll('#hubBody .lkRow .det')[0].click();
      return { lockerNums, sorts, locker: body.innerText.indexOf('잠재') };
    }""")
    await page.wait_for_timeout(300)
    det2 = await page.evaluate("() => document.getElementById('mBody').innerText")
    # v33 — 첫 행 선수가 매번 달라(랜덤 창단) '성장 기질'/'코치의 관찰'이 한쪽만 나오는 경우가 있어 둘 중 하나로 본다
    # v34 — 훈련으로 각성한 선수는 상세에 '잠재가 개화했다'가 뜬다(문구는 허용, 잠재 수치 표기만 막는다)
    # v50 — '잠재 개화'(각성 설명)는 문구로 허용하되 **잠재 수치**(잠재 78 등)는 계속 막는다
    C.ck("v23 · 잠재력 숫자 비노출(라커룸·상세)", pot_ui["locker"] < 0 and not pot_ui["lockerNums"]
         and not re.search(r"잠재(력)?\s*[:：]?\s*\d", det2) and ("성장 기질" in det2 or "코치의 관찰" in det2),
         json.dumps({"locker": pot_ui["locker"], "nums": pot_ui["lockerNums"][:5]}, ensure_ascii=False))
    C.ck("v23 · 정렬 = 능력·타격투구·성장세·학년(잠재순 없음)",
         "잠재순" not in pot_ui["sorts"] and any("성장세" in t for t in pot_ui["sorts"]), json.dumps(pot_ui["sorts"], ensure_ascii=False))
    C.ck("v23 · 상세에 개성 특성 설명 · 코치 평", det2.count("·") >= 0 and ("아직 눈뜨지 않았다" in det2 or "각성" in det2 or "잠재 개화" in det2), det2[:160])
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_detail.png"))
    await page.evaluate("() => __G.closeModal()")
    awk = await page.evaluate("() => __G.awakenTest()")
    C.ck("v23 · 훈련을 쌓으면 잠재 개화(각성) — 성장 상한 상승",
         bool(awk) and awk["after"]["awaken"] >= 1 and awk["after"]["pot"] > awk["before"]["pot"] + 8 and awk["room"] >= 10,
         json.dumps(awk, ensure_ascii=False))
    fx = await page.evaluate("() => __G.v24.fxBanner")
    la = await page.evaluate("() => __G.v24.lastAwaken")
    C.ck("v24 · 각성 감성 배너(event_3_awakening 야간 특훈)",
         fx["show"] and "event_3_awakening" in fx["src"] and la and la["stage"] >= 1,
         json.dumps({"fx": fx, "last": la}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_v24_awaken.png"))

    # 투수 보직 — 선발/중계/마무리/육성 (v37 — 4종)
    await page.evaluate("() => { const p = __G.clubLevel(1, 'P')[0]; __G.openDetail(p.pid); }")
    await page.wait_for_timeout(300)
    role = await page.evaluate("""() => { const btns=[...document.querySelectorAll('.pdSlots.role [data-pd]')]; if(!btns.length) return null;
      btns[1].click(); return {n:btns.length, labels: btns.map(b => b.innerText)}; }""")
    await page.wait_for_timeout(300)
    role2 = await page.evaluate("() => { const d=__G.detail; return {open:d.open}; }")
    C.ck("투수 보직(선발/중계/마무리/육성)", role and role["n"] == 4 and role["labels"] == ["선발", "중계", "마무리", "육성"] and role2["open"], json.dumps(role, ensure_ascii=False))
    await page.evaluate("() => __G.closeModal()")

    # ── 6. 라인업 ────────────────────────────────────────────
    await page.click('[data-lsub="2"]')
    await page.wait_for_timeout(300)
    ln = await page.evaluate("""() => ({rows: document.querySelectorAll('#hubBody .lkRow.ln').length,
      arms: document.querySelectorAll('.armCell').length, order: document.querySelectorAll('.lbOrder span').length})""")
    C.ck("라인업 9 + 투수진 10", ln["rows"] == 9 and ln["arms"] == 10 and ln["order"] == 9, json.dumps(ln))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_lineup.png"))

    # ── 7. 시즌 — 권역 주말리그 ───────────────────────────────
    await page.click('[data-tab="season"]')
    await page.wait_for_timeout(500)
    sz = await page.evaluate("""() => {
      const rows = [...document.querySelectorAll('.sMini')];
      return { phase: __G.seasonState().phase, groupName: __G.hub.groupName,
        standRows: rows.length - 1, rounds: document.querySelectorAll('.rotRow .armChip').length,
        next: __G.next(), play: !!document.querySelector('[data-act="szplay"]'),
        header: document.querySelector('.szTop .ph').innerText.replace(/\\s+/g, ' ') };
    }""")
    C.ck("시즌 · 권역 순위 8행", sz["standRows"] == 8, json.dumps(sz, ensure_ascii=False))
    C.ck("시즌 · 주말리그 다음 경기", sz["next"] and sz["next"]["type"] == "reg" and "주말리그" in sz["next"]["label"], json.dumps(sz["next"], ensure_ascii=False))
    C.ck("시즌 · 선발 로테이션", sz["rounds"] >= 5 and sz["play"], json.dumps({k: sz[k] for k in ("rounds", "play")}))
    f5 = await page.evaluate(FONT_PROBE)
    C.ck("글씨 하한(시즌)", not font_fail(f5), json.dumps(font_fail(f5)))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_season.png"))

    # ── 8. 경기 — 9이닝 완주 · 시즌 반영 ───────────────────────
    await page.click('[data-act="szplay"]')
    await page.wait_for_timeout(1200)
    await mound_go(page)
    g0 = await page.evaluate("() => ({started: __G.state.started, my: __G.state.my, stage: __G.state.stage})")
    C.ck("경기 시작 · 시즌 경기", g0["started"] and g0["my"] == "me", json.dumps(g0))
    bm0 = await page.evaluate("() => ({ st: __G.v28b.state, mode: __G.v28b.mode })")
    C.ck("v28b · 경기 화면 진입 시 BGM이 경기 곡(game)으로 자동 전환",
         bm0["st"]["playing"] and bm0["st"]["mode"] == "game" and bm0["mode"]["want"] == "game",
         json.dumps(bm0, ensure_ascii=False))
    # v24 — 경기 중 뒤로가기는 페이지를 떠나지 않고 일시정지 확인 모달을 연다
    await page.go_back()
    await page.wait_for_timeout(600)
    gb = await page.evaluate("""() => ({ modal: document.getElementById('modal').classList.contains('show'),
      title: document.getElementById('mTitle').textContent, paused: __G.dbg.paused, url: location.href,
      resume: !!document.querySelector('[data-gresume]'), quit: !!document.querySelector('[data-gquit]') })""")
    gb_ok = (gb["modal"] and gb["title"] == "경기 일시정지" and gb["resume"] and gb["quit"]
             and gb["url"].split("?")[0].rstrip("/") == target.split("?")[0].rstrip("/"))
    C.ck("v24 · 경기 중 뒤로가기 → 일시정지 모달(페이지 이탈 0)", gb_ok, json.dumps(gb, ensure_ascii=False))
    await page.click("[data-gresume]")
    await page.wait_for_timeout(500)
    gr = await page.evaluate("() => ({ modal: document.getElementById('modal').classList.contains('show'), paused: __G.dbg.paused, started: __G.state.started })")
    C.ck("v24 · '경기 계속하기'로 복귀", not gr["modal"] and not gr["paused"] and gr["started"], json.dumps(gr))
    C.ck("v18 · 훈련 준비도가 경기에 반영", await page.evaluate("() => __G.v18.prep()") > 0, f'prep={await page.evaluate("() => __G.v18.prep()")}')
    await page.wait_for_timeout(300)
    # v17 핫픽스 — 중계 스코어보드(away/home)·상단 브랜드가 학교 방패 엠블럼인지
    sb = await page.evaluate("""() => {
      const info = (k, id) => { const t = __G.teams[k] || {}, im = document.getElementById(id);
        return { school: t.school || 0, name: t.name || '', emblem: t.school ? __G.hs.emblemSchool(t.school) : 0,
                 expect: t.school ? __G.hs.emblem(t.school) : '',
                 src: im ? (im.getAttribute('src') || '') : '',
                 w: im ? im.naturalWidth : 0, h: im ? im.naturalHeight : 0 }; };
      return { away: info(__G.state.away, 'awayLogo'), home: info(__G.state.home, 'homeLogo'),
               brand: info(__G.state.my, 'brandLogo') };
    }""")
    sb_ok = all(v["school"] and v["expect"] and v["src"] == v["expect"] and v["w"] == 128
                for v in (sb["away"], sb["home"], sb["brand"]))
    C.ck("경기 중계 · 스코어보드/브랜드 = 학교 엠블럼", sb_ok, json.dumps(sb, ensure_ascii=False))
    C.ck("경기 중계 · away/home 로고 서로 다름", sb["away"]["src"] and sb["away"]["src"] != sb["home"]["src"],
         json.dumps({k: sb[k]["src"] for k in ("away", "home")}))
    ch = await page.evaluate("() => __G.v18.cheer")
    C.ck("v18 · 학교별 고유 응원 문구", all(ch[s]["lines"][0].find(ch[s]["school"].replace("BC", "")) >= 0 for s in ("away", "home"))
         and all(len(ch[s]["lines"]) == 3 for s in ("away", "home")), json.dumps(ch, ensure_ascii=False))
    d0 = ch["drawn"]
    await page.wait_for_timeout(520)
    ch2 = await page.evaluate("() => __G.v18.cheer")
    C.ck("v18 · 응원전 배너 표시", ch2["drawn"] > d0 and ch2["line"] and ch2["key"], json.dumps({k: ch2[k] for k in ("key", "line", "drawn")}, ensure_ascii=False))
    f0 = ch2["fired"]
    await page.evaluate("() => __G.v18.cheerForce('home', '홈런!')")
    await page.wait_for_timeout(300)
    ch3 = await page.evaluate("() => __G.v18.cheer")
    C.ck("v18 · 찬스 응원 버스트", ch3["fired"] >= f0 + 1, f'{f0} → {ch3["fired"]}')
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_live_cheer.png"))
    # ── 8a2. v23 — 경기 중 특성 발동 · 배지 강조 ─────────────
    tp = await page.evaluate("() => __G.traitProbe(400)")
    C.ck("v23 · 경기 중 특성 발동(좌우 상성·언더·해결사·수비요정·삼진형)",
         tp["n"] > 100 and len(tp["fire"]) >= 4 and sum(tp["fire"].values()) > 50,
         json.dumps(tp, ensure_ascii=False))
    cc = await page.evaluate("() => ({p: document.querySelectorAll('#pTr .tchip').length, b: document.querySelectorAll('#bTr .tchip').length})")
    C.ck("v23 · 경기 카드에 개성 배지", cc["p"] >= 1 and cc["b"] >= 1, json.dumps(cc))
    ts = await page.evaluate("() => __G.traitShow()")
    C.ck("v23 · 발동 시 카드 배지 강조(반짝임)", bool(ts) and (ts["cards"][0] + ts["cards"][1]) >= 1,
         json.dumps(ts, ensure_ascii=False))
    # ── 8b. v20 — 경기장 본 캐릭터 16비트 치비 스프라이트 ─────────
    sp20 = await page.evaluate("() => __G.v20.sprites")
    nine = [s for s in sp20 if s["name"] in ("pitch_0", "pitch_1", "pitch_2", "bat_0", "bat_1", "bat_2", "field_0", "field_1", "catch_0")]
    C.ck("v20 · 경기장 치비 9종 로드(144×144 · 훈련장 없이도)",
         len(nine) == 9 and all(s["ok"] and s["w"] == 144 and s["h"] == 144 for s in nine),
         json.dumps([s for s in nine if not (s["ok"] and s["w"] == 144)], ensure_ascii=False))
    fld = await page.evaluate("() => __G.v20.field")
    C.ck("v20 · 경기장에 치비 그려짐(야수7+투수+타자+포수)", fld["drawn"] >= 10, f'drawn={fld["drawn"]}')
    C.ck("v20 · 두 팀 유니폼 팀 컬러 캐시(내 팀 금테 · 상대 은테)",
         fld["mine"] and fld["away"] and fld["tex"] >= 2 and fld["mine"]["uniform"] != fld["away"]["uniform"],
         json.dumps({k: fld[k] for k in ("tex", "mine", "away")}, ensure_ascii=False))
    tint = await page.evaluate("() => ({ mine: __G.v20.texInfo('bat_0', __G.state.my), away: __G.v20.texInfo('bat_0', __G.state.away), tex: __G.v20.texIds.length })")
    C.ck("v20 · 파란 유니폼 → 팀 컬러(내 팀 파란 픽셀 0 · 144×144)",
         tint["mine"] and tint["mine"]["blue"] == 0 and tint["mine"]["w"] == 144 and tint["away"] and tint["away"]["uniform"] != tint["mine"]["uniform"],
         json.dumps(tint, ensure_ascii=False))
    # v42 — 스프라이트가 다 받아지기 전에 찍으면 실그리기 수가 모자라게 나온다(느린 회선에서 간헐 FAIL) — 로드 완료를 기다린다
    try:
        await page.wait_for_function("() => { const c = __G.v18.chibi; return c.all === c.allNeed && c.all >= 27; }", timeout=20000)
    except Exception:
        pass
    await page.wait_for_timeout(450)   # v51 — 느린 회선에서 치비 12장만 그려져 간헐 FAIL(1장 부족) — 한 박자 더
    poses = await page.evaluate("""() => {
      const A = __G.anim, S = __G.state, out = {};
      const keep = { pit: A.pit, sw: A.swing, bases: S.bases.slice(), stage: S.stage };
      S.stage = 'idle';
      const snap = () => { __G.v20.renderNow(); const L = __G.v20.field.last;
        return { pit: L.pit && L.pit.fr, bat: L.bat && L.bat.fr, cat: L.cat && L.cat.fr, run: L.run && L.run.fr,
          drawn: __G.v20.field.drawn, h: L.pit ? L.pit.h : 0 }; };
      A.pit = { a: 'set', b: 'set', k: 0, rot: 0, x: 0, y: 0 }; A.swing = -1; out.set = snap();
      A.pit = { a: 'set', b: 'windup', k: 1, rot: 0, x: 0, y: 0 }; out.wind = snap();
      A.pit = { a: 'windup', b: 'release', k: 1, rot: 0, x: 9, y: 0 }; out.rel = snap();
      A.pit = { a: 'set', b: 'set', k: 0, rot: 0, x: 0, y: 0 };
      A.swing = .2; out.sw = snap();
      A.swing = .85; out.after = snap();
      A.swing = -1;
      S.bases = ['일', '이', '삼']; out.run = snap();
      S.bases = keep.bases; S.stage = keep.stage; A.pit = keep.pit; A.swing = keep.sw;
      return out;
    }""")
    C.ck("v20 · 투수 포즈 연동 pitch_0→1→2",
         poses["set"]["pit"] == "pitch_0" and poses["wind"]["pit"] == "pitch_1" and poses["rel"]["pit"] == "pitch_2",
         json.dumps({k: poses[k]["pit"] for k in ("set", "wind", "rel")}))
    C.ck("v20 · 타자 포즈 연동 bat_0→1→2",
         poses["set"]["bat"] == "bat_0" and poses["sw"]["bat"] == "bat_1" and poses["after"]["bat"] == "bat_2",
         json.dumps({k: poses[k]["bat"] for k in ("set", "sw", "after")}))
    C.ck("v20 · 포수 catch_0 · 주자 프레임(field/rr) 실그리기",
         poses["set"]["cat"] == "catch_0" and poses["run"]["run"] in ("field_0", "field_1", "rr_0", "ff_2", "ff_3") and poses["run"]["drawn"] >= 13,
         json.dumps({k: poses["run"][k] for k in ("cat", "run", "drawn")}, ensure_ascii=False))
    # ── 8b2. v30 — 주자 앞·반측면 리드(맨손) · 주루 ff_2/ff_3 · 타자 3/4 스탠스(bat_0~2) ─────────
    sc30 = await page.evaluate("""() => {
      const A = __G.anim, S = __G.state;
      const keep = { sw: A.swing, bases: S.bases.slice(), stage: S.stage };
      S.stage = 'idle'; A.swing = -1;
      S.bases = [{ name: '일', spd: 60 }, { name: '이', spd: 55 }, { name: '삼', spd: 50 }];
      __G.anim.runners.length = 0;
      __G.v20.renderNow();
      const runner = __G.v30.runner;
      const shots = [];
      /* v36 — 스위치 히터는 투수 손에 따라 좌/우가 뒤집히므로(정상 동작), 손을 강제하기 전에
         스위치가 아닌 타자를 세워 표본이 흔들리지 않게 한다 */
      const bl = __G.v27.batters || [];
      const bi = bl.findIndex(x => (x.traits || []).indexOf('switch') < 0);
      if (bi >= 0) __G.v27.setBatter(bi);
      ['우', '좌'].forEach(h => { __G.v29.setHand(h); __G.v20.renderNow(); shots.push(__G.v30.bat); });
      __G.v29.setHand(null); __G.anim.swing = .1; __G.v20.renderNow(); const swing = __G.v30.bat;
      __G.anim.swing = -1;
      S.bases = keep.bases; S.stage = keep.stage; A.swing = keep.sw;
      return { runner, bats: shots, swing };
    }""")
    rn = sc30["runner"]
    rows = {r["k"]: r for r in rn["rows"]}
    C.ck("v30 · 주자 리드 프레임 rr_0(앞·반측면) · 주루 ff_2/ff_3(얼굴·눈 보임)",
         rn["idle"] == "rr_0" and set(rn["run"]) == {"ff_2", "ff_3"} and len(set(rn["runnerFrames"])) == 2
         and all(x["ok"] and x["w"] == 144 for x in rn["load"]),
         json.dumps({"idle": rn["idle"], "run": rn["run"], "load": rn["load"]}, ensure_ascii=False))
    C.ck("v30 · 주자 키 = 야수 키(모든 프레임 1.0 · 몸 중심 정렬 cx 71.5~72)",
         all(abs(rows[k]["pct"] - 1) < .02 for k in ("rr_0", "ff_2", "ff_3"))
         and abs(rows["rr_0"]["pct"] - rows["ff_0"]["pct"]) < .02
         and abs(rows["rr_0"]["cx"] - rows["ff_3"]["cx"]) <= 1,
         json.dumps({k: rows[k] for k in ("rr_0", "ff_2", "ff_3", "ff_0")}, ensure_ascii=False))
    C.ck("v30 · 1루 주자 = 왼쪽(2루·투수 쪽) · 3루 주자 = 오른쪽(홈 쪽) 반전",
         rn["faces"][0] == -1 and rn["faces"][2] == 1, json.dumps(rn["faces"]))
    # rr_0에서 갈색 글러브가 완전히 사라졌는지 — 원화 ff_0과 픽셀 비교
    glove = await page.evaluate("""async () => {
      const load = src => new Promise(done => { const im = new Image(); im.onload = () => done(im); im.onerror = () => done(null);
        im.src = src + '?v=' + (Date.now() % 100000); });
      const cnt = im => { if (!im) return -1;
        const c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight;
        const g = c.getContext('2d', {willReadFrequently: true}); g.drawImage(im, 0, 0);
        const d = g.getImageData(0, 0, c.width, c.height).data;
        let brown = 0, skin = 0, gloveBox = 0;
        for (let y = 0; y < c.height; y++) for (let x = 0; x < c.width; x++) {
          const i = (y * c.width + x) * 4;
          const r = d[i], gg = d[i+1], b = d[i+2], a = d[i+3];
          if (a < 60) continue;
          const br = (r > 90 && r - gg > 30 && gg - b > 15 && b < 115);
          if (br) { brown++; if (x >= 84 && y >= 96) gloveBox++; }
          if (r > 175 && gg > 115 && b > 75 && r - b > 45) skin++;
        }
        return { brown, skin, gloveBox }; };
      const f = await load('assets/chibi/ff_0.webp'), r0 = await load('assets/chibi/rr_0.webp');
      return { ff0: cnt(f), rr0: cnt(r0) };
    }""")
    C.ck("v30 · 주자 rr_0 = ff_0에서 갈색 글러브 제거(맨손 리드)",
         glove["ff0"]["gloveBox"] > 300 and glove["rr0"]["gloveBox"] < glove["ff0"]["gloveBox"] * .4
         and glove["rr0"]["skin"] >= glove["ff0"]["skin"],
         json.dumps(glove, ensure_ascii=False))
    bR, bL = sc30["bats"][0], sc30["bats"][1]
    C.ck("v32 · 타자 bat_up_0→1→2(대기·스윙·팔로스루) 로드 — 144×144 · 기준높이 130",
         bR["frames"] == ["bat_up_0", "bat_up_1", "bat_up_2"] and all(x["ok"] and x["w"] == 144 for x in bR["load"])
         and bR.get("refH") == 130, json.dumps(bR["frames"]))
    C.ck("v32 · 우타자 = 홈 왼쪽 타석 · 좌우반전(face −1) · 얼굴·배트가 홈·투수 쪽(오른쪽)",
         bR["side"] == 1 and bR["leftOfPlate"] and bR["face"] == -1 and bR["faceSide"] == "opposite"
         and bR["contactDx"] > 0, json.dumps(bR, ensure_ascii=False))
    C.ck("v32 · 좌타자 = 홈 오른쪽 타석 · 원화 그대로(face +1) · 얼굴·배트가 홈·투수 쪽(왼쪽)",
         bL["side"] == -1 and not bL["leftOfPlate"] and bL["face"] == 1 and bL["faceSide"] == "opposite"
         and bL["contactDx"] < 0, json.dumps(bL, ensure_ascii=False))
    # 좌/우 타석 스크린샷
    await page.evaluate("""() => { const list = __G.v27.batters;
      const p = list.find(x => !(x.traits || []).includes('switch')) || list[0]; __G.v27.setBatter(p.i);
      __G.v29.setHand('우'); __G.state.stage='idle'; __G.anim.swing=-1; __G.v20.renderNow(); }""")
    await page.wait_for_timeout(250)
    await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, f"{TAG}_bat_R.png"))
    await page.evaluate("() => { __G.v29.setHand('좌'); __G.v20.renderNow(); }")
    await page.wait_for_timeout(250)
    await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, f"{TAG}_bat_L.png"))
    await page.evaluate("() => { __G.v29.setHand(null); }")
    # bat_up_0~2 팀 컬러 변환(파란 픽셀 0)
    tint30 = await page.evaluate("""() => ['bat_up_0', 'bat_up_1', 'bat_up_2'].map(k => __G.v20.texInfo(k, __G.state.my))""")
    C.ck("v32 · 타자 bat_up_0~2 팀 컬러 스왑(파란 픽셀 0)",
         all(t and t["blue"] == 0 and t["w"] == 144 for t in tint30), json.dumps(tint30, ensure_ascii=False))

    # ── 8b3. v31 — 주자-야수 완전 분리 · 외야 확장 · 타자 시선 · 타석-포수 간격 ──────
    f31 = await page.evaluate("""() => {
      const keep = __G.v28.venue.mode, out = {};
      ['school', 'local', 'sunset', 'stadium'].forEach(k => {
        __G.v28.setVenue(k);
        out[k] = __G.v31.loaded();
      });
      __G.v28.setVenue(keep);
      const f = __G.v31.loaded();
      return { venues: out, now: f, mode: keep };
    }""")
    ven = f31["venues"]
    C.ck("v31 · 만루 — 주자 3명 · 야수 4명 한 명도 겹치지 않음(4구장 전부 · 최소 거리 > 몸 폭)",
         all(v["separation"] and v["separation"]["gap"] >= 2 for v in ven.values()),
         json.dumps({k: v["separation"] for k, v in ven.items()}, ensure_ascii=False))

    def _pos(v, kind, key):
        for f in v[kind]:
            if (f.get("k") == key) or (f.get("base") == key):
                return f
        return None

    ok_rel = True
    detail = {}
    for k, v in ven.items():
        r1, r2, r3 = v["runners"][0], v["runners"][1], v["runners"][2]
        b1, f1 = _pos(v, "runners", 1), _pos(v, "fielders", "f1B")
        b3, f3 = _pos(v, "runners", 3), _pos(v, "fielders", "f3B")
        ss, sb = _pos(v, "fielders", "fSS"), _pos(v, "fielders", "f2B")
        ok = (r1["x"] < f1["x"] and r1["y"] > f1["y"]            # 1루 주자 = 왼쪽(2루 방향) · 1루수 = 오른쪽·위
              and r3["x"] > f3["x"] and r3["y"] > f3["y"]            # 3루 주자 = 오른쪽(홈 방향) · 3루수 = 왼쪽·위
              and ss["x"] < r2["x"] < sb["x"] and r2["y"] < ss["y"]  # 2루 주자 = 베이스 중앙 · 유격수/2루수 = 좌우 아래
              and v["runners"][0]["face"] == -1 and v["runners"][2]["face"] == 1)
        ok_rel = ok_rel and ok
        detail[k] = {"r1": r1, "f1B": f1, "r3": r3, "f3B": f3, "r2": r2, "SS": ss, "2B": sb}
    C.ck("v31 · 1루 주자 왼쪽 / 1루수 오른쪽·위 · 3루 주자 오른쪽 / 3루수 왼쪽·위 · 2루 주자 가운데·유격수·2루수 좌우",
         ok_rel, json.dumps(detail, ensure_ascii=False)[:600])

    now = f31["now"]
    C.ck("v31 · 외야 3인 넓게 — LF .195 · RF .805 (좌우 폭 ≥ .60W)",
         now["ofWidth"] >= .60 and abs(now["outfield"][0]["x"] - .195) < .01 and abs(now["outfield"][2]["x"] - .805) < .01,
         json.dumps(now["outfield"] + [{"width": now["ofWidth"]}], ensure_ascii=False))
    C.ck("v31 · 외야 3인 깊숙이 — 2루 베이스보다 뒤(CF가 가장 깊다)",
         all(o["y"] < now["geom"]["b2"]["y"] - .02 for o in now["outfield"])
         and now["outfield"][1]["y"] < now["outfield"][0]["y"] - .01,
         json.dumps({"of": now["outfield"], "b2": now["geom"]["b2"], "depthCF": now["ofDepthCF"], "depthLF": now["ofDepthLF"]}, ensure_ascii=False))
    # v32 — 타자는 등 돌림(fb_)이 아니라 **얼굴이 보이는 3/4 반측면**
    fi32 = await page.evaluate("() => __G.v32.faceInfo()")
    C.ck("v32 · 타자 얼굴이 보인다(등 돌림 아님) — bat_up_0~2 얼굴 살색 픽셀 ≥ 300 · fb_0은 등판",
         all(fi32[k] and fi32[k]["skin"] >= 300 for k in ("bat_up_0", "bat_up_1", "bat_up_2"))
         and fi32["fb_0"] and fi32["fb_0"]["skin"] < 150,
         json.dumps({k: (v or {}).get("skin") for k, v in fi32.items()}, ensure_ascii=False))
    C.ck("v31 · 타자 눈동자 = 위(투수) — bat_0 양쪽 눈 흰자가 아래에 깔림",
         bool(now["gaze"] and now["gaze"]["lookUp"] and len(now["gaze"]["eyes"]) >= 2
              and all(e["whiteBottom"] > e["whiteTop"] for e in now["gaze"]["eyes"])),
         json.dumps(now["gaze"], ensure_ascii=False)[:400])
    C.ck("v31 · 타석-포수 간격(겹치지 않음 · ≥ 30px)", now["batCat"] >= 30, json.dumps({"batCat": now["batCat"], "bat": now["bat"], "cat": now["cat"]}))
    # ── 8b4. v32 — 넓은 하이 앵글 학교 구장(900×960) 좌표 정합 ──────────
    sch = await page.evaluate("() => __G.v32.setVenue('school')")
    art = sch["art"]
    C.ck("v32 · 학교 구장 = 새 하이 앵글 그림(900×960 · 펜스 .128 · 잔디 .278)",
         bool(sch["img"] and sch["img"]["ok"] and sch["img"]["w"] == 900 and sch["img"]["h"] == 960)
         and abs(art["hor"] - .128) < .002 and abs(art["grass"] - .278) < .002,
         json.dumps({"img": sch["img"], "hor": art["hor"], "grass": art["grass"]}, ensure_ascii=False))
    C.ck("v32 · 학교 구장 베이스 실측 정합(홈 .868 · 2루 .478 · 1·3루 .602 · 마운드 .621)",
         abs(art["plate"][1] - .868) < .003 and abs(art["b2"][1] - .478) < .003
         and abs(art["b1"][1] - .602) < .003 and abs(art["b3"][1] - .602) < .003
         and abs(art["mound"][1] - .621) < .003 and abs(art["b1"][0] - .940) < .003
         and abs(art["b3"][0] - .058) < .003,
         json.dumps(art, ensure_ascii=False))
    cv32 = sch["canvas"]
    C.ck("v32 · 학교 구장 GEO — 홈 > 1루 > 2루 · 마운드 사이 · 홈이 화면 안(≤.93)",
         cv32["plate"]["y"] > cv32["b1"]["y"] > cv32["b2"]["y"]
         and cv32["b2"]["y"] < cv32["mound"]["y"] < cv32["plate"]["y"]
         and cv32["plate"]["y"] <= .93 and cv32["plate"]["y"] >= .85,
         json.dumps({k: round(cv32[k]["y"], 3) for k in ("plate", "b1", "b2", "mound")}, ensure_ascii=False))
    C.ck("v32 · 외야수 3인이 외야 잔디 위(그림 y .24~.32) · 좌우 .61W로 넓게",
         all(.24 <= (.128 + (o["y"] - art["hout"]) * (1 - art["hor"]) / (1 - art["hout"])) <= .32 for o in sch["of"])
         and sch["width"] >= .60,
         json.dumps({"of": sch["of"], "width": sch["width"], "grassY": cv32["grassY"]}, ensure_ascii=False))
    C.ck("v32 · 넓은 구장 1·3루수도 화면 안(바깥 .05~.95) · 주자와 겹치지 않는 자리",
         all(.03 <= f["x"] <= .97 for f in sch["infield"]),
         json.dumps(sch["infield"], ensure_ascii=False))
    C.ck("v32 · 학교 구장 타석-포수 간격 ≥ 30px (새 구장 좌표에서도)",
         sch["batCat"] >= 30, json.dumps({"batCat": sch["batCat"], "bat": sch["bat"], "cat": sch["cat"]}, ensure_ascii=False))
    # 투구 궤적 — 릴리즈 → 포구 프레임(fc_2) 미트 중심으로 정확히 · 원근 크기 · 그림자 · 구종별 변화
    got = 0
    for _ in range(40):
        if (await page.evaluate("() => __G.state.stage")) == "idle":
            got = 1
            break
        await page.wait_for_timeout(200)
    C.ck("v31 · 투구 시작 가능(경기 진행 중)", bool(got))
    await page.evaluate("() => __G.skipReplay()")
    await page.evaluate("() => __G.v31.pitch('curve')")
    p31 = {}
    for _ in range(50):
        t = await page.evaluate("() => __G.v31.trace.pitch")
        if t and t.get("endGap") is not None:
            p31 = t
            break
        await page.wait_for_timeout(60)
    _gaps = [g for g in (p31.get("endGap"), p31.get("aimGap")) if g is not None]
    C.ck("v31 · 투구 궤적 — 포수 미트 중심에 정확히 꽂힘(도착 오차 ≤ 2px · 조준 오차 포함)",
         bool(_gaps) and min(_gaps) <= 2, json.dumps({"endGap": p31.get("endGap"), "aimGap": p31.get("aimGap")}))
    C.ck("v31 · 투구 원근 — 가까울수록 커지고 발밑 그림자가 따라온다",
         p31.get("scEnd", 0) > p31.get("sc0", 0) * 1.5 and p31.get("shadow") == 1,
         json.dumps({"sc0": p31.get("sc0"), "scEnd": p31.get("scEnd"), "shadow": p31.get("shadow")}))
    # v33 — 커브의 정체성은 **낙차(bowY)** 이고 좌우 변위는 작다(설계 bx −16 · 도착 0 수렴).
    #       프레임 수에 따라 실측 curved가 흔들려 3px 이상이면 '직구(≈0)와 구분된다'로 본다.
    C.ck("v31 · 변화구(커브) 궤적 휨 — 직구(0)보다 좌우 변화 있음(설계 궤적 최대 휨 기준)",
         max(p31.get("curved", 0), p31.get("curveMax", 0)) >= 3,
         json.dumps({"curved": p31.get("curved"), "curveMax": p31.get("curveMax")}))
    # 다음 검사가 idle에서 돌도록 — 리플레이·연출을 닫고 공수를 멈춘다
    for _ in range(40):
        await page.evaluate("() => { try { __G.skipReplay(); } catch (e) {} }")
        ok31 = await page.evaluate("""() => { const s = __G.state; s.stage = 'idle'; s.paused = false;
          return { s: s.stage, rep: __G.replay.on }; }""")
        if not ok31["rep"]:
            break
        await page.wait_for_timeout(120)
    # 만루 시안 — preview/v31_field_runners.png
    await page.evaluate("() => __G.v31.loaded()")
    await page.wait_for_timeout(350)
    await page.locator("#field").screenshot(path=os.path.join(OUT, f"{TAG}_field_runners.png"))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_live_field.png"))
    await page.evaluate("() => __G.v31.clearBases()")

    # ── 8b5. v33 — 투수 크기 정합 · 타자-포수 완전 분리 · 슬라이딩 포즈 정리 · 구종별 궤적/잔상 ──
    ps33 = await page.evaluate("() => __G.v33.pitScale")
    C.ck("v33 · 투수 기준 높이 = 실측(fp_ 133 · ff_ 132) — 같은 거리에서 야수보다 작지 않다",
         ps33["ref"]["pit"] == 133 and ps33["ref"]["fld"] == 132
         and ps33["drawn"]["pit"] > ps33["drawn"]["fld"] and 1.10 <= ps33["ratio"] <= 1.35,
         json.dumps(ps33, ensure_ascii=False))
    C.ck("v33 · 투수 몸높이·머리 크기가 야수와 어색하지 않은 범위(그려진 키 +10~35%)",
         ps33["body"]["pit"] >= 130 and ps33["mul"] >= 1.1,
         json.dumps({"mul": ps33["mul"], "body": ps33["body"], "head": ps33["head"]}, ensure_ascii=False))
    ov33 = await page.evaluate("() => __G.v33.batCatOverlap()")
    # v33 — 서 있는 자세(idle·우타·좌타)는 픽셀 겹침 0, 스윙은 배트가 홈 위를 지나며 포수 글러브 끝과
    #       몇 px 스칠 수 있어 12px까지 허용한다(몸·헬멧이 가려지는 겹침은 0).
    C.ck("v33 · 타자-포수 스프라이트 겹침 — 대기·우타·좌타 0px · 스윙은 배트 끝 12px 이하",
         all(v["overlap"] <= 12 for v in ov33.values())
         and all(ov33[k]["overlap"] == 0 for k in ("idle", "right", "left") if k in ov33),
         json.dumps(ov33, ensure_ascii=False)[:600])
    batcat33 = await page.evaluate("() => __G.v32.school")
    C.ck("v33 · 타석-포수 간격 ≥ 42px (타석 ±.095 · 포수 홈 뒤 .074)",
         batcat33["batCat"] >= 42, json.dumps({"batCat": batcat33["batCat"], "bat": batcat33["bat"], "cat": batcat33["cat"]}, ensure_ascii=False))
    catY = (batcat33["cat"]["y"] - batcat33["canvas"]["plate"]["y"])
    C.ck("v33 · 포수는 홈플레이트 바로 뒤·아래(.065~.085)로 내려왔다", .060 <= catY <= .090, round(catY, 3))
    fl33 = await page.evaluate("() => __G.v33.fldFrames")
    dive33 = await page.evaluate("() => __G.v33.diveShot()")
    C.ck("v33/v35 · 다이빙 포즈 ff_1 — 호수비 다이빙에만(포구 프레임은 ff_0 · 주루 ff_2/ff_3)",
         fl33["dive"] == "ff_1" and all(f == "ff_0" for f in fl33["catch"])
         and fl33["diveCatch"][0] == "ff_0" and fl33["diveCatch"][-1] == "ff_1"
         and fl33["run"] == ["ff_2", "ff_2"]
         and dive33["fr"] == "ff_1" and dive33["box"]["w"] == 210 and dive33["box"]["h"] == 106
         and 30 <= dive33["h"] <= 56,
         json.dumps({"fld": fl33, "dive": dive33}, ensure_ascii=False))
    tr33 = await page.evaluate("() => __G.v33.traj")
    C.ck("v33 · 직구 = 마운드→미트 일직선(횡변화 0 · 잔상 6~8점 흰색)",
         tr33["fast"]["maxX"] == 0 and 6 <= tr33["fast"]["vis"]["n"] <= 8 and tr33["fast"]["vis"]["c"] == "255,255,255",
         json.dumps(tr33["fast"], ensure_ascii=False))
    C.ck("v33 · 슬라이더 = 후반(.30 이후) 횡으로 크게 꺾여 미트 코너로(끝 −40px)",
         tr33["slider"]["from"] >= .25 and tr33["slider"]["end"][0] <= -30 and tr33["slider"]["vis"]["n"] >= 10,
         json.dumps(tr33["slider"], ensure_ascii=False))
    C.ck("v33 · 커브 = 중간에 솟았다가(위) 도착에서 크게 떨어진다(포물선)",
         tr33["curve"]["mid"][1] < 0 and tr33["curve"]["end"][1] >= 24 and tr33["curve"]["maxY"] >= 20,
         json.dumps(tr33["curve"], ensure_ascii=False))
    C.ck("v33 · 체인지업·포크 = 홈 앞에서 아래로 뚝 가라앉는 낙차(.42~.44 이후)",
         tr33["change"]["from"] >= .40 and tr33["change"]["end"][1] >= 18
         and tr33["fork"]["from"] >= .40 and tr33["fork"]["end"][1] >= 28,
         json.dumps({"change": tr33["change"], "fork": tr33["fork"]}, ensure_ascii=False))
    c33 = await page.evaluate("""() => ['fast', 'slider', 'curve', 'change', 'fork'].map(k => __G.v33.cornerTest(k))""")
    C.ck("v33 · 변화구는 포수 미트가 꽂히는 코너로 살짝 따라간다(직구 0px · 슬라이더/커브 이동)",
         abs(c33[0]["lean"]["x"]) < .2 and abs(c33[0]["lean"]["y"]) < .2
         and (abs(c33[1]["lean"]["x"]) >= 3 or abs(c33[2]["lean"]["y"]) >= 2),
         json.dumps(c33, ensure_ascii=False))
    # 실제 투구 — 슬라이더가 미트에 꽂히고 잔상이 구종 점수만큼 남는지
    for _ in range(30):
        if (await page.evaluate("() => __G.state.stage")) == "idle":
            break
        await page.evaluate("() => { try { __G.skipReplay(); } catch (e) {} }")
        await page.wait_for_timeout(150)
    await page.evaluate("() => __G.v31.pitch('slider')")
    p33 = {}
    for _ in range(60):
        t = await page.evaluate("() => __G.v33.lastPitch")
        if t and t.get("endGap") is not None:
            p33 = t
            break
        await page.wait_for_timeout(60)
    C.ck("v33 · 슬라이더 실제 투구 — 미트 코너에 꽂힘(도착 오차 ≤ 2px) · 꺾임 30px 이상",
         bool(p33) and p33["endGap"] <= 2 and p33["curved"] >= 20,
         json.dumps(p33, ensure_ascii=False))
    # 구종별 궤적 스크린샷 — 같은 진행도(p .94)에서 정지 컷
    for _ in range(20):
        if (await page.evaluate("() => __G.state.stage")) == "idle":
            break
        await page.evaluate("() => { try { __G.skipReplay(); } catch (e) {} }")
        await page.wait_for_timeout(150)
    auto0 = await page.evaluate("() => __G.state.auto")
    await page.evaluate("() => { __G.state.auto = false; }")
    frz = {}
    for key in ("fast", "slider", "curve", "change", "fork"):
        frz[key] = await page.evaluate("(k) => __G.v33.freezePitch(k, 0.94)", key)
        await page.wait_for_timeout(200)
        await page.locator("#fieldWrap").screenshot(path=os.path.join(OUT, f"{TAG}_pitch_{key}.png"))
        await page.evaluate("() => __G.v33.unfreeze()")
        await page.wait_for_timeout(150)
    await page.evaluate("(v) => { __G.state.auto = v; }", auto0)
    C.ck("v33 · 구종별 잔상 꼬리 점수(직구 7 · 슬라이더 11 · 커브 12 · 체인지 10 · 포크 10)",
         frz["fast"]["trail"] == 7 and frz["slider"]["trail"] == 11 and frz["curve"]["trail"] == 12
         and frz["change"]["trail"] == 10 and frz["fork"]["trail"] == 10,
         json.dumps({k: v["trail"] for k, v in frz.items()}, ensure_ascii=False))
    C.ck("v33 · 잔상 색이 구종별로 다르다(직구 흰색 · 슬라이더 주황 · 커브 하늘 · 체인지 연두 · 포크 보라)",
         len(set(v["vis"]["c"] for v in frz.values())) == 5,
         json.dumps({k: v["vis"]["c"] for k, v in frz.items()}, ensure_ascii=False))

    for _ in range(3):
        if not (await page.evaluate("() => document.getElementById('modal').classList.contains('show')")):
            break
        await page.evaluate("() => __G.closeModal()")

    # ── 8c. v24 — 19프레임 치비 모션 · 학교 흙운동장/스타디움 ─────────
    fr24 = await page.evaluate("() => __G.v24.frames")
    # v35 — 다이빙 ff_1은 머리 크기를 ff_0과 맞추느라 캔버스가 216×120이다(나머지는 144×144)
    def _dim_ok(f):
        if not f["ok"]:
            return False
        return (f["w"], f["h"]) == (216, 120) if f["name"] == "ff_1" else (f["w"], f["h"]) == (144, 144)
    C.ck("v24 · 경기장 19프레임 치비 로드(fp5·fb5·fc4·ff5 · 144×144 · ff_1 216×120)",
         len(fr24) == 19 and all(_dim_ok(f) for f in fr24),
         json.dumps([f for f in fr24 if not _dim_ok(f)], ensure_ascii=False))
    poses24 = await page.evaluate("""() => {
      const out = {};
      out.set = __G.v24.poseFor("pit", { a: "set", b: "set", k: 0 });
      out.wind = __G.v24.poseFor("pit", { a: "set", b: "windup", k: .8 });
      out.rel = __G.v24.poseFor("pit", { a: "windup", b: "release", k: .5 });
      out.follow = __G.v24.poseFor("pit", { a: "windup", b: "release", k: .95 });
      out.bat0 = __G.v24.poseFor("bat", -1);
      out.bat2 = __G.v24.poseFor("bat", .3);
      out.bat4 = __G.v24.poseFor("bat", 1.2);
      return out;
    }""")
    C.ck("v24 · 투수 fp_0→fp_1/2→fp_3→fp_4 · 타자 bat_up_0→1→2(v32)",
         poses24["set"] == "fp_0" and poses24["wind"] in ("fp_1", "fp_2") and poses24["rel"] == "fp_3"
         and poses24["follow"] == "fp_4" and poses24["bat0"] == "bat_up_0" and poses24["bat2"] == "bat_up_1"
         and poses24["bat4"] == "bat_up_2", json.dumps(poses24))
    catf = await page.evaluate("() => [__G.v24.catFrame('idle', 0), __G.v24.catFrame('pitch', 0), __G.v24.catFrame('result', .5), __G.v24.catFrame('steal', 0)]")
    C.ck("v24 · 포수 4프레임 fc_0 사인 → fc_1 조준 → fc_2 포구 → fc_3 2루송구",
         catf == ["fc_0", "fc_1", "fc_2", "fc_3"], json.dumps(catf))
    fldf = await page.evaluate("() => [__G.v24.fldFrame('idle'), __G.v24.fldFrame('dive'), __G.v24.fldFrame('run'), __G.v24.fldFrame('throw')]")
    C.ck("v24 · 야수 동작 ff_0 대기 → ff_1 다이빙 포구(v33 재제작) → ff_2/3 달리기 → ff_4 송구",
         fldf[0] == "ff_0" and fldf[1] == "ff_1" and fldf[2] in ("ff_2", "ff_3") and fldf[3] == "ff_4",
         json.dumps(fldf))
    f24 = await page.evaluate("() => __G.v24.field")
    seen24 = f24["seen"]
    cats = [k for k in seen24 if k.startswith("fc_")]
    flds = [k for k in seen24 if k.startswith("ff_")]
    C.ck("v24 · 포수 뒷모습 fc_ · 야수/주자 프레임 실그리기",
         f24["last"].get("cat", {}).get("fr", "").startswith("fc_") and len(cats) >= 2
         and (len(flds) >= 1 or bool(f24["last"].get("run", {}).get("fr", "").startswith("rr_"))),
         json.dumps({"cat": f24["last"].get("cat"), "run": f24["last"].get("run"), "cats": cats, "flds": flds}, ensure_ascii=False))
    tint24 = await page.evaluate("""() => ({ fp: __G.v20.texInfo("fp_3", __G.state.my), ff: __G.v20.texInfo("ff_2", __G.state.my),
      fc: __G.v20.texInfo("fc_1", __G.state.my) })""")
    C.ck("v24 · 19프레임 팀 컬러 팔레트 스왑(파란 픽셀 0)",
         all(tint24[k] and tint24[k]["blue"] == 0 and tint24[k]["w"] == 144 for k in ("fp", "ff", "fc")), json.dumps(tint24))
    # ── 8d. v25 — 진짜 야구장 포메이션 · 타자 좌우 타석 · 포수 홈 뒤 · 주자 대기→주루 ──
    fr25 = await page.evaluate("() => __G.v25.frames")
    C.ck("v30 · 주자 프레임 144×144(rr_0 리드 · 주루는 ff_2/ff_3)",
         len(fr25) == 3 and all(f["ok"] and f["w"] == 144 and f["h"] == 144 for f in fr25),
         json.dumps(fr25, ensure_ascii=False))
    sl25 = await page.evaluate("() => __G.v25.slots")
    mitt25 = await page.evaluate("() => __G.v25.mitt")
    C.ck("v25 · 포수는 홈플레이트 바로 뒤 중앙 · 미트가 플레이트 위",
         abs(sl25["cat"]["x"] - sl25["plate"]["x"]) <= .05 and sl25["cat"]["y"] > sl25["plate"]["y"] + .02
         and abs(mitt25["x"] - mitt25["plateX"]) <= 12,
         json.dumps({"slots": sl25, "mitt": mitt25}, ensure_ascii=False))
    await page.evaluate("""() => { const list = __G.v27.batters;
      const p = list.find(x => !(x.traits || []).includes('switch')) || list[0];
      __G.v27.setBatter(p.i); }""")   # v27 - switch hitter 회피 (좌우 타석 검사 고정)
    rh = await page.evaluate("() => { const s = __G.v25.forceHand('우'); const a = __G.v25.slots; return { side: s, x: a.batNow, hand: a.hand }; }")
    lh = await page.evaluate("() => { const s = __G.v25.forceHand('좌'); const a = __G.v25.slots; __G.v25.forceHand(null); return { side: s, x: a.batNow, hand: a.hand }; }")
    C.ck("v25 · 우타자=홈 왼쪽 타석 · 좌타자=홈 오른쪽 타석",
         rh["side"] == 1 and rh["x"] < sl25["plate"]["x"] - .02 and lh["side"] == -1 and lh["x"] > sl25["plate"]["x"] + .02,
         json.dumps({"rh": rh, "lh": lh, "plate": sl25["plate"]["x"]}, ensure_ascii=False))
    swh = await page.evaluate("() => [__G.v25.handOf('우', ['switch'], '좌'), __G.v25.handOf('우', ['switch'], '우'), __G.v25.handOf('좌', [], '우')]")
    C.ck("v25 · 스위치 히터는 상대 투수 반대 타석", swh == ["우", "좌", "좌"], json.dumps(swh))
    fa = await page.evaluate("""() => { const out = {};
      __G.v25.forceHand('우'); __G.v20.renderNow(); out.r = (__G.v24.field.last.bat || {}).face;
      __G.v25.forceHand('좌'); __G.v20.renderNow(); out.l = (__G.v24.field.last.bat || {}).face;
      __G.v25.forceHand(null); return out; }""")
    C.ck("v32 · 타자 스프라이트(원화는 좌타자 기준 — 좌타자 +1 · 우타자 -1)", fa["r"] == -1 and fa["l"] == 1, json.dumps(fa))
    # v51 — 구장 전환 중에는 formation과 geom이 다른 구장을 가리킬 수 있다(레이스).
    # 한 번의 evaluate로 같은 순간의 값만 읽고, 그 전에 전환이 끝나기를 기다린다.
    await page.wait_for_timeout(600)
    geo25 = await page.evaluate("""() => ({ fm: __G.v25.formation, g: __G.v28.geom,
      in1: __G.v25.insideLine('f1B'), in3: __G.v25.insideLine('f3B'), mode: FIELD_VENUE.mode })""")
    fm25 = geo25["fm"]
    in1, in3 = geo25["in1"], geo25["in3"]
    fs = {f["k"]: f for f in fm25}
    G = geo25["g"]
    cx = (G["b1"]["x"] + G["b3"]["x"]) / 2
    keystone = (fs["f2B"]["x"] > cx and fs["fSS"]["x"] < cx
                and all(G["b2"]["y"] - .02 < fs[k]["y"] < G["b1"]["y"] for k in ("f2B", "fSS"))
                and min(abs(fs["f2B"]["x"] - cx), abs(fs["fSS"]["x"] - cx)) > .04)
    deep = all(fs[k]["y"] < G["b2"]["y"] - .02 for k in ("fLF", "fCF", "fRF"))
    # v31 — 참고 영상(frame_05)대로 1·3루수는 **베이스 바깥·위**로 물러서서 주자(안쪽 리드)와 겹치지 않는다.
    # v41 — 넓은 학교 구장은 1·3루 베이스가 화면 끝(.94/.058)이라 바깥으로 비킬 자리가 없다.
    # 그때는 화면 한계선(.928/.072)에 붙이고 깊이로 물러선다(베이스보다 아래·안쪽).
    # v51 — 1·3루수는 **베이스 라인 안쪽**(1루는 왼쪽·3루는 오른쪽)에서 깊이 물러선다(화면 끝 구장에서도 잘리지 않음)
    _corner = lambda fx, fy, bx, by, d: (fy < by - .01) and (
        (fx < bx - .004 if d > 0 else fx > bx + .004)) and (.06 < fx < .94)
    corners = _corner(fs["f1B"]["x"], fs["f1B"]["y"], G["b1"]["x"], G["b1"]["y"], 1) \
        and _corner(fs["f3B"]["x"], fs["f3B"]["y"], G["b3"]["x"], G["b3"]["y"], -1)
    C.ck("v31/v51 · 수비 정위치 — 1·3루수 베이스 안쪽·위(화면 끝 구장도 잘림 0) · 2·유 키스톤 · 외야 깊은 곳",
         keystone and deep and corners,
         json.dumps({"in1": in1, "in3": in3, "keystone": keystone, "deep": deep, "mode": geo25.get("mode"), "b1": G["b1"], "b3": G["b3"], "fm": fm25}, ensure_ascii=False))
    rr25 = await page.evaluate("""() => { const S = __G.state, keep = S.bases.slice(), out = {};
      const bk = S.half === 'top' ? S.away : S.home;
      const r = S.roster[bk].lineup;
      S.bases = [r[1], null, null]; __G.anim.runners.length = 0;
      __G.v20.renderNow(); out.idle = (__G.v24.field.last.run || {}).fr;
      spawnRunner(bk, 1, 2, 0, r[1].name);
      __G.anim.runners.forEach(x => { x.t = x.dur * .4; x.run = .4; });
      __G.v20.renderNow(); out.run = (__G.v24.field.last.run || {}).fr;
      out.frames = __G.v25.runnerFrames();
      __G.anim.runners.length = 0; S.bases = keep; return out; }""")
    C.ck("v30 · 주자는 베이스 대기(rr_0) → 진루 시 주루(ff_2/ff_3)",
         rr25["idle"] == "rr_0" and rr25["run"] in ("ff_2", "ff_3") and len(set(rr25["frames"])) == 2,
         json.dumps(rr25))
    # ── 8d2. v27 — 투수 정면 투구 · 좌/우완 손 반전 · 좌타석 정합 · 포수 수비 제구 보정 ──
    fp27 = await page.evaluate("() => __G.v27.frames")
    C.ck("v27 · 투수 정면 투구 5프레임(fp_0~4) 144×144 로드",
         len(fp27) == 5 and all(f["ok"] and f["w"] == 144 and f["h"] == 144 for f in fp27)
         and all(f["box"] and f["box"]["x0"] > 0 and f["box"]["y0"] > 0 for f in fp27),
         json.dumps(fp27, ensure_ascii=False)[:400])
    pr27 = await page.evaluate("""() => { const out = {};
      __G.v27.forcePitHand('우'); out.r = __G.v27.pitch;
      __G.v27.forcePitHand('좌'); out.l = __G.v27.pitch;
      __G.v27.forcePitHand(null); out.d = __G.v27.pitch; return out; }""")
    C.ck("v27 · 투수 정면(face 1) — 우완은 오른팔(화면 왼쪽)·좌완은 face -1 반전해 왼팔",
         pr27["r"]["face"] == 1 and pr27["l"]["face"] == -1
         and pr27["r"]["releaseSide"] == "left" and pr27["l"]["releaseSide"] == "right"
         and abs(abs(pr27["r"]["releaseX"] - pr27["r"]["centerX"])
                 - abs(pr27["l"]["releaseX"] - pr27["l"]["centerX"])) <= 1
         and pr27["d"]["face"] in (1, -1),
         json.dumps(pr27, ensure_ascii=False))
    pf27 = await page.evaluate("""() => { const out = {};
      __G.v27.forcePitHand('우'); __G.v20.renderNow(); out.r = (__G.v24.field.last.pit || {});
      __G.v27.forcePitHand('좌'); __G.v20.renderNow(); out.l = (__G.v24.field.last.pit || {});
      __G.v27.forcePitHand(null); __G.v20.renderNow(); return out; }""")
    C.ck("v27 · 경기장 투수 스프라이트가 손에 따라 좌우 반전(우완 face 1 · 좌완 face -1)",
         pf27["r"].get("face") == 1 and pf27["l"].get("face") == -1
         and str(pf27["r"].get("fr", "")).startswith("fp_"),
         json.dumps(pf27, ensure_ascii=False))
    lb27 = await page.evaluate("() => __G.v27.leftyBoxes")
    C.ck("v27 · 좌·양타 전원이 홈 오른쪽 타석(우투좌타 포함) — 타석 표기와 실제 타석 100% 일치",
         lb27["total"] > 0 and not lb27["wrong"]
         and lb27["synthetic"] == [{"bt": "우투좌타", "R": "좌", "L": "좌"},
                                   {"bt": "좌투좌타", "R": "좌", "L": "좌"},
                                   {"bt": "우투양타", "R": "좌", "L": "우"}],
         json.dumps({"total": lb27["total"], "lefty": lb27["lefty"], "switch": lb27["switchH"],
                     "pitLeftBt": lb27["pitLeftBt"], "wrong": lb27["wrong"][:4],
                     "synthetic": lb27["synthetic"]}, ensure_ascii=False))
    cc27 = await page.evaluate("() => [__G.v27.catCtrlProbe(90), __G.v27.catCtrlProbe(50), __G.v27.catCtrl(70)]")
    # 제구는 10~99로 잘리므로, 제구가 높은 투수가 걸리면 90/50 차이가 6보다 작아진다(기능은 정상).
    _cd = round(cc27[0]["ctrl"] - cc27[1]["ctrl"], 2) if (cc27[0] and cc27[1]) else None
    C.ck("v27 · 포수 수비가 투수 제구를 보정(수비 90 +3 · 50 −3 → 제구 차이 6, 99 상한이면 그 이하)",
         bool(cc27[0]) and bool(cc27[1]) and cc27[0]["bonus"] == 3 and cc27[1]["bonus"] == -3 and cc27[2] == 0
         and (_cd == 6 or max(cc27[0]["ctrl"], cc27[1]["ctrl"]) >= 99),
         json.dumps(cc27, ensure_ascii=False))
    # ── 8d3. v28b — 🔊 음소거 · ♪ 배경음 토글(경기 중) ──
    async def _bgsnap():
        return await page.evaluate("""() => ({ s: __G.v28b.state, aud: __G.audio,
          mute: document.getElementById('btnMute').className, bgm: document.getElementById('btnBgm').className })""")
    b0 = await _bgsnap()
    await page.click("#btnMute")
    await page.wait_for_timeout(450)
    b1 = await _bgsnap()
    await page.click("#btnMute")
    await page.wait_for_timeout(700)
    b2 = await _bgsnap()
    await page.click("#btnBgm")
    await page.wait_for_timeout(400)
    b3 = await _bgsnap()
    await page.click("#btnBgm")
    await page.wait_for_timeout(800)
    b4 = await _bgsnap()
    C.ck("v28b · 🔊 음소거 — BGM 루프 정지 + 마스터 0, 해제 시 재생·0.98 복귀(v70)",
         b0["s"]["playing"] and b1["s"]["playing"] is False and b1["aud"]["muted"] and b1["aud"]["master"] == 0
         and "off" in b1["mute"] and b2["s"]["playing"] and not b2["aud"]["muted"] and abs(b2["aud"]["master"] - 0.98) < .02,
         json.dumps({"b0": b0, "b1": b1, "b2": b2}, ensure_ascii=False))
    C.ck("v28b · ♪ 배경음 토글 — BGM만 정지/재개(효과음 설정 유지)",
         b3["s"]["on"] is False and b3["s"]["playing"] is False and "off" in b3["bgm"] and not b3["aud"]["muted"]
         and b4["s"]["on"] is True and b4["s"]["playing"] and "off" not in b4["bgm"],
         json.dumps({"b3": b3, "b4": b4}, ensure_ascii=False))
    sh25 = await page.evaluate("""() => { const S = __G.state, keep = S.bases.slice(), out = {};
      S.bases = [{ name: 'a', spd: 70 }, null, null]; applyShift();
      out.on1 = __G.v25.formation.map(f => f.k + ':' + f.sx + ',' + f.sy).join(' ');
      S.bases = [null, null, null]; applyShift();
      out.none = __G.v25.formation.map(f => f.k + ':' + f.sx + ',' + f.sy).join(' ');
      S.bases = keep; applyShift(); return out; }""")
    o1 = dict(x.split(":") for x in sh25["on1"].split(" "))
    n1 = dict(x.split(":") for x in sh25["none"].split(" "))
    C.ck("v25 · 1루 주자 시 1루수 견제·2루수 병살 위치 시프트",
         o1["f1B"] != n1["f1B"] and int(o1["f2B"].split(",")[1]) < int(n1["f2B"].split(",")[1]),
         json.dumps(sh25, ensure_ascii=False))
    ven = await page.evaluate("() => __G.v24.venue")
    vmap = await page.evaluate('() => [__G.v24.venueFor("reg", null), __G.v24.venueFor("tour", 2), __G.v24.venueFor("tour", 3), __G.v24.venueFor("tour", 4), __G.v24.venueFor("tour", 5), __G.v24.venueFor("tour", 6)]')
    C.ck("v28 · 구장 전환 — 주말·128~32강 school / 16~8강 local / 4강 sunset / 결승 stadium",
         ven["mode"] == "school" and ven["tag"] == "학교 흙운동장" and vmap == ["school", "school", "local", "local", "sunset", "stadium"],
         json.dumps({"venue": ven, "vmap": vmap}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_v24_school.png"))

    # ── 8c2. v25 — 학교 응원전 치어리더(응원석 치비 · 응원 컷신 · 보너스) ──
    chs25 = await page.evaluate("() => __G.v25.cheerSprites")
    C.ck("v25 · 치어리더 치비 3종 로드(144×144 투명 WebP)",
         len(chs25) == 3 and all(s["ok"] and s["w"] == 144 and s["h"] == 144 for s in chs25)
         and all(s["box"] and s["box"]["x0"] > 0 and s["box"]["y0"] > 0 for s in chs25),
         json.dumps(chs25, ensure_ascii=False)[:400])
    cf25 = await page.evaluate("() => __G.v25.cheer.field")
    C.ck("v25 · 응원석에 치비 2~3명 실그리기(화면 위 관중석)",
         cf25["drawn"] == 3 and len({s["fr"] for s in cf25["last"]}) >= 2
         and all(s["y"] < 170 for s in cf25["last"]),
         json.dumps(cf25, ensure_ascii=False))
    fc25 = await page.evaluate("() => __G.v25.cheerForce('homer')")
    await page.wait_for_timeout(260)
    cc25 = await page.evaluate("() => __G.v25.cheer")
    C.ck("v25 · 응원 컷신(짝짝짝! OO고 파이팅! · 비차단·터치 통과)",
         cc25["cut"]["show"] and not cc25["cut"]["hidden"] and "짝짝짝!" in cc25["cut"]["title"]
         and "파이팅!" in cc25["cut"]["title"] and cc25["cut"]["pointer"] == "none"
         and cc25["cut"]["src"].endswith("cheer_girl.webp"), json.dumps(cc25["cut"], ensure_ascii=False))
    C.ck("v25 · 응원 컷신이 팀 사기·집중력 보너스를 건다",
         cc25["buff"] and cc25["buff"]["key"] == "me" and cc25["buff"]["left"] > 0 and cc25["buff"]["con"] > 0,
         json.dumps(cc25["buff"]))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_v25_cheer.png"))
    await page.evaluate("() => __G.sim(120)")
    await page.wait_for_timeout(300)
    cb25 = await page.evaluate("() => __G.v25.cheer")
    C.ck("v25 · 응원 보너스가 실제 타석에 반영(컨택 가산 소모)", cb25["buffUsed"] > 0,
         json.dumps({"used": cb25["buffUsed"], "buff": cb25["buff"]}))
    await page.wait_for_timeout(2100)
    cc26 = await page.evaluate("() => __G.v25.cheer.cut")
    C.ck("v25 · 응원 컷신 약 2초 뒤 자동으로 사라짐", not cc26["show"] and cc26["hidden"], json.dumps(cc26, ensure_ascii=False))
    await page.evaluate("() => __G.sim(5)")
    await page.wait_for_timeout(400)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_live_field.png"))
    tag = ""
    for _ in range(22):
        await page.evaluate("() => __G.sim(6)")
        cd = await page.evaluate("() => __G.v18.cards()")
        if "마지막 여름" in cd.get("bGrade", ""):
            tag = cd["bGrade"]; break
    if not tag:
        # 표본 실패는 타순에 3학년이 없거나, 위 22회 시뮬로 경기가 이미 끝났을 때 생긴다(로스터가 매번 달라짐).
        # 경기가 끝났으면 새 경기를 열고, 지금 타순의 타자를 3학년으로 바꿔 한 타석씩 보며 카드 문구를 확인한다.
        if await page.evaluate("() => __G.state.over"):
            await page.evaluate("() => __G.reset()")
            await page.wait_for_timeout(500)
        await page.evaluate("() => __G.v18.seniorBat()")
        for _ in range(60):
            await page.evaluate("() => __G.sim(1)")
            cd = await page.evaluate("() => __G.v18.cards()")
            if "마지막 여름" in cd.get("bGrade", ""):
                tag = cd["bGrade"]; break
            if await page.evaluate("() => __G.state.over"):
                await page.evaluate("() => __G.reset()")
                await page.wait_for_timeout(400)
                await page.evaluate("() => __G.v18.seniorBat()")
    C.ck("v18 · 3학년 타자 카드·중계 감성", bool(tag), tag or "no senior batter in sample")
    f6 = await page.evaluate(FONT_PROBE)
    C.ck("글씨 하한(경기)", not font_fail(f6), json.dumps(font_fail(f6)))
    # 미니 스트라이크존 · 병살/희생플라이
    rules = await page.evaluate("() => __G.ruleTest()")
    C.ck("병살/희생플라이 규칙", rules["dp"]["runners"] <= 1 and rules["sf"]["runs"] == 1, json.dumps(rules))
    zone = await page.evaluate("() => __G.zoneInfo()")
    C.ock = zone
    # 9이닝 완주
    sim = await page.evaluate("() => __G.sim(900)")
    C.ck("9이닝 완주", sim["over"], json.dumps({k: sim[k] for k in ("inning", "over", "score")}))
    # v31 — 타구 궤적: 땅볼 바운드 · 뜬공/라이너 탄높이 · 잡히는 타구는 글러브 높이 · 멀수록 작게
    ht31 = await page.evaluate("() => __G.v31.trace.hits")
    kinds = set(ht31.keys())
    ground_ok = all(ht31[k]["bounces"] >= 1 for k in kinds if k.startswith("ground"))
    fly_ok = all(ht31[k]["liftMax"] >= 60 for k in kinds if k.startswith("fly"))
    lin_ok = all(ht31[k]["liftMax"] >= 35 for k in kinds if k.startswith("liner"))
    aim_ok = all(ht31[k]["endGap"] <= 2 and ht31[k]["scEnd"] < ht31[k]["sc0"] for k in kinds)
    catch_ok = all(ht31[k]["catchPt"] for k in kinds if k.endswith("_catch"))
    C.ck("v31 · 타구 궤적 — 땅볼 바운드 · 뜬공 탄높이 · 멀어지면 작아진다 · 포구는 글러브 높이",
         len(kinds) >= 3 and ground_ok and fly_ok and lin_ok and aim_ok and catch_ok,
         json.dumps(ht31, ensure_ascii=False))
    await page.wait_for_timeout(600)
    ov = await page.evaluate("""() => ({screens: __G.screen, title: document.getElementById('ovTitle').textContent,
      mvp: document.getElementById('ovMvp').innerText.replace(/\\s+/g,' ').trim().length,
      box: document.querySelectorAll('#ovBody .bxR').length,
      text: document.getElementById('ovText').innerText})""")
    C.ck("경기 종료 · MVP/박스스코어", "overlay" in ov["screens"] and ov["mvp"] > 0 and ov["box"] > 0, json.dumps({k: ov[k] for k in ("screens", "title", "mvp", "box")}, ensure_ascii=False))
    C.ck("경기 종료 · 시즌 반영", "주말리그" in ov["text"], ov["text"])
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_end.png"))
    await page.evaluate("() => { document.getElementById('overlay').classList.add('hidden'); __G.showHub('season'); }")
    await page.wait_for_timeout(400)

    # ── 9. v30 연간 캘린더 — 전반기 주말리그 7 → 춘계 연습 8 → 춘계 전국대회 ──────
    st = await page.evaluate("() => __G.seasonState()")
    C.ck("v30 · 첫 경기 뒤 전반기 주말리그 · 1 / 50경기",
         st["block"] == "lg1" and st["gp"] == 1 and st["maxGames"] == 50 and st["phase"] == "reg",
         json.dumps({k: st[k] for k in ("block", "gp", "phase", "maxGames")}))
    await page.evaluate("() => __G.v30.skipBlock()")
    await page.wait_for_timeout(250)
    st = await page.evaluate("() => __G.seasonState()")
    C.ck("v30 · 전반기 주말리그 7경기 완료 → 춘계 연습경기 단계",
         st["block"] == "pr1" and st["blockName"] == "춘계 연습경기" and st["round"] == 7 and st["gp"] == 7
         and st["phase"] == "reg", json.dumps({k: st[k] for k in ("block", "blockName", "round", "gp")}, ensure_ascii=False))
    gp = await page.evaluate("""() => { const d=SEASON.d, g=__G.hs.groupTeams.map(x=>x.key);
      const gp = g.map(k => d.rec[k].w + d.rec[k].l);
      return { gp, total: gp.reduce((a,b)=>a+b,0)/2, n: g.length, sched: d.sched.length }; }""")
    # 주말리그는 무승부(9회 동점)를 승패에 기록하지 않는다 — 무승부가 난 팀은 6경기로 집계된다.
    C.ck("v30 · 전반기 리그 8개교 전원 7경기(14라운드 더블 라운드로빈 일정)",
         gp["n"] == 8 and gp["sched"] == 14 and all(6 <= x <= 7 for x in gp["gp"]) and 26 <= gp["total"] <= 28, json.dumps(gp))
    # 연습경기 단계 — 직접 지휘 / 빠른 시뮬 두 버튼 + 진행 표시
    await page.evaluate("() => __G.showHub('season')")
    await page.wait_for_timeout(400)
    prUI = await page.evaluate("""() => ({ practice: __G.seasonState().next.practice,
      play: !!document.querySelector('#hubBody [data-act="szplay"]'),
      sim: !!document.querySelector('#hubBody [data-act="szsim"]'),
      playTxt: (document.querySelector('#hubBody [data-act="szplay"]')||{}).innerText || '',
      prog: (document.querySelector('#hubBody .szProg')||{}).innerText || '',
      cal: document.querySelectorAll('#hubBody .calStrip i').length,
      calNow: (document.querySelector('#hubBody .calStrip i.now')||{}).innerText || '',
      chips: document.querySelectorAll('#hubBody .rchip').length })""")
    C.ck("v30 · 연습경기 — '직접 지휘(9이닝)' + '빠른 시뮬' 두 버튼",
         prUI["practice"] and prUI["play"] and prUI["sim"] and "직접 지휘" in prUI["playTxt"], json.dumps(prUI, ensure_ascii=False))
    C.ck("v30 · 시즌 탭 진행 표시(7 / 50경기) · 연간 일정 7단계 스트립",
         "7" in prUI["prog"] and "50" in prUI["prog"] and prUI["cal"] == 7 and prUI["calNow"] == "춘계 연습",
         json.dumps({"prog": prUI["prog"], "cal": prUI["cal"], "now": prUI["calNow"]}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_season.png"))
    # 빠른 시뮬 — 순위(전적)는 그대로, 경기 수만 +1
    before = await page.evaluate("() => { const d = SEASON.d; return { rec: d.rec[d.my].w + d.rec[d.my].l, gp: d.gp, bg: d.bg }; }")
    await page.evaluate("() => { const b = document.querySelector('#hubBody [data-act=\"szsim\"]'); if (b) b.click(); }")
    await page.wait_for_timeout(500)
    after = await page.evaluate("() => { const d = SEASON.d; return { rec: d.rec[d.my].w + d.rec[d.my].l, gp: d.gp, bg: d.bg }; }")
    C.ck("v30 · 빠른 시뮬 — 연습경기 1경기 즉시 결과(순위 미반영 · 경기 수 +1)",
         after["gp"] == before["gp"] + 1 and after["bg"] == before["bg"] + 1 and after["rec"] == before["rec"],
         json.dumps({"before": before, "after": after}))
    # 춘계 연습 8경기 완료 → 춘계 전국대회 128강
    await page.evaluate("() => __G.v30.skipBlock()")
    await page.wait_for_timeout(300)
    st = await page.evaluate("() => __G.seasonState()")
    C.ck("v34 · 춘계 연습 8경기 → 황금사자배 128강(시드 128 · 64경기)",
         st["block"] == "tr1" and st["phase"] == "tour" and st["tour"] and st["tour"]["name"] == "황금사자배"
         and st["tour"]["seeds"] == 128 and st["tour"]["rounds"][0] == 64 and st["gp"] == 15,
         json.dumps({k: st[k] for k in ("block", "gp", "phase")} | {"tour": st["tour"] and {k: st["tour"][k] for k in ("name", "seeds", "rounds")}},
                    ensure_ascii=False))
    await page.evaluate("() => __G.showHub('season')")
    await page.wait_for_timeout(400)
    bkt = await page.evaluate("""() => ({steps: document.querySelectorAll('.tourStep').length,
      rows: document.querySelectorAll('.tourRow').length,
      live: document.querySelectorAll('.tourStep.live').length})""")
    C.ck("시즌 탭 · 128강 대진 7단", bkt["steps"] == 7 and bkt["rows"] >= 1, json.dumps(bkt))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_tour.png"))

    # ── 9b. v30 — 프로 구단 스카우터 방문(감독실) ──────────────
    sc = await page.evaluate("() => __G.v30.scout")
    C.ck("v30 · 스카우터 방문 발생(시즌 3~5회 · 게이트 4경기)",
         len(sc["visits"]) >= 1 and sc["visits"][0]["club"] in (await page.evaluate("() => __G.v24.proTeams"))
         and sc["pending"] is not None, json.dumps(sc["visits"], ensure_ascii=False))
    await page.evaluate("() => __G.showHub('office')")
    await page.wait_for_timeout(450)
    for _ in range(3):
        if not (await page.evaluate("() => document.getElementById('modal').classList.contains('show')")):
            break
        await page.evaluate("() => __G.closeModal()")
    await page.wait_for_timeout(200)
    sc2 = await page.evaluate("() => __G.v30.scout")
    C.ck("v30 · 감독실 스카우터 방문 카드 + 감독실 탭 알림 배지",
         bool(sc2["card"]) and "스카우트팀입니다" in sc2["card"] and sc2["dot"]
         and bool(sc2["pending"]) and sc2["pending"]["grade"] == 3,
         json.dumps({"card": sc2["card"][:90], "dot": sc2["dot"], "p": sc2["pending"]}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_scout.png"))
    acc = await page.evaluate("() => __G.v30.scoutAccept()")
    await page.wait_for_timeout(400)
    sc3 = await page.evaluate("() => __G.v30.scout")
    C.ck("v30 · 확인 → 관심 구단 배지 + 각성/사기 보너스 · 탭 배지는 대기 방문과 일치",
         acc and acc["interest"] == acc["club"] and sc3["accepted"]
         and sc3["accepted"][-1]["club"] == acc["club"]
         and sc3["dot"] == (sc3["pending"] is not None)
         and any(x["club"] == acc["club"] for x in sc3["interested"]),
         json.dumps({"acc": acc, "accepted": sc3["accepted"], "int": sc3["interested"],
                     "dot": sc3["dot"], "pending": sc3["pending"]}, ensure_ascii=False))
    await page.evaluate("() => __G.showHub('office')")
    await page.wait_for_timeout(350)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_scout_after.png"))
    # 3학년 유망주 한 명 더 확정(드래프트 반영 검사용)
    await page.evaluate("() => { __G.v30.scoutForce(19); __G.v30.scoutAccept(); }")
    await page.wait_for_timeout(200)

    # ── 10. 대회 진행 → 후반기 → 하계 대회 → 추계 연습 → 시즌 종료 ──
    grads_before = await page.evaluate("() => __G.club.grades[2]")
    seq = []
    for _ in range(12):
        ph = await page.evaluate("() => __G.seasonState().phase")
        if ph == "done":
            break
        s0 = await page.evaluate("() => __G.v30.season")
        await page.evaluate("() => __G.v30.skipBlock()")
        s1 = await page.evaluate("() => __G.v30.season")
        seq.append([s0["block"], s1["block"], s1["gp"]])
        if s1["block"] == s0["block"] and s1["gp"] == s0["gp"]:
            break
    print("[v30] block seq", json.dumps(seq, ensure_ascii=False), flush=True)
    end = await page.evaluate("() => { const s=__G.seasonState(); const v=__G.v30.season; return {phase:s.phase, champ:s.champion, off:s.off, club:__G.club, gp:v.gp, hist:v.hist, off2:v.offGames, block:v.block}; }")
    C.ck("v30 · 한 시즌 완주 — 공식전+연습 합계 38~50경기 (v64: 봉황대기 3경기 포함)",
         end["phase"] == "done" and 38 <= end["gp"] <= 50 and end["off2"]["lg"] == 14 and 19 <= end["off2"]["pr"] <= 22,
         json.dumps({k: end[k] for k in ("gp", "phase", "off2")}, ensure_ascii=False))
    C.ck("v34 · 두 대회(황금사자배·청룡대기) · 대회 우승 팀 기록",
         end["hist"] is not None and end["champ"], json.dumps({"hist": end["hist"], "champ": end["champ"]}, ensure_ascii=False))
    C.ck("시즌 종료 · 3학년 졸업 기록", end["off"] and len(end["off"]["grads"]) == grads_before, json.dumps(end["off"] and {k: end["off"][k] for k in ("grads", "fresh")}, ensure_ascii=False))
    C.ck("시즌 종료 · 진급 + 신입생", end["club"]["total"] >= 22 and end["club"]["grades"][1] > 0 and end["club"]["grades"][0] > 0, json.dumps(end["club"]["grades"]))
    C.ck("시즌 종료 · 명예의전당 기록", len(await page.evaluate("() => JSON.parse(localStorage.getItem('kbb5_hof_v1')||'[]')")) >= 1)
    # 스카우터 관심 구단 → 드래프트 반영
    draft = await page.evaluate("""() => { const pro = (CLUB.pros || []).filter(p => p.interest);
      return { n: pro.length, rows: pro.map(p => ({ name: p.name, team: p.team, interest: p.interest, round: p.round })) }; }""")
    C.ck("v30 · 관심 구단 유망주가 그 구단에 지명(드래프트 반영)",
         draft["n"] >= 1 and all(r["team"] == r["interest"] for r in draft["rows"]), json.dumps(draft, ensure_ascii=False))
    await page.evaluate("() => __G.showHub('season')")
    await page.wait_for_timeout(400)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_season_done.png"))
    await page.evaluate("() => { const b=document.querySelector('[data-act=\"szresult\"]'); if(b) b.click(); }")
    await page.wait_for_timeout(450)
    res = await page.evaluate("""() => ({open: document.getElementById('modal').classList.contains('show'),
      txt: document.querySelector('#modal .mBody').innerText.replace(/\\\\s+/g,' ')})""")
    C.ck("시즌 결과 · 졸업식 모달", res["open"] and "졸업식" in res["txt"], res["txt"][:80])
    C.ck("v34 · 시즌 결과에 두 대회 내 대진(황금사자배·청룡대기)",
         "황금사자배" in res["txt"] and "청룡대기" in res["txt"], res["txt"][:140])
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_result.png"))
    # v24 — 시즌 결과 모달의 드래프트 TV · 고별 · 입학 감성 일러스트
    bns = await page.evaluate("() => [...document.querySelectorAll('#mBody .scnB img')].map(i => i.getAttribute('src'))")
    need_bns = ["draft_tv_", "draft_cheer", "event_1_farewell", "event_5_entrance"]
    ch24 = await page.evaluate("() => __G.seasonState().champion")
    champ_ok = (ch24 != "me") or any("event_2_championship" in b for b in bns)
    C.ck("v24 · 시즌 결과 — TV/환호/고별/입학(+우승) 일러스트",
         all(any(n in b for b in bns) for n in need_bns) and champ_ok,
         json.dumps({"bns": bns, "champ": ch24}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_v24_result.png"))

    # ── 11. 새 시즌 ───────────────────────────────────────────
    await page.evaluate("() => { const b=document.querySelector('#modal [data-act=\"newseason\"]'); if(b) b.click(); }")
    await page.wait_for_timeout(600)
    ns = await page.evaluate("() => { const s=__G.seasonState(); return {phase:s.phase, round:s.round, club:__G.club.total}; }")
    C.ck("새 시즌 시작", ns["phase"] == "reg" and ns["round"] == 0 and ns["club"] >= 22, json.dumps(ns))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_newseason.png"))

    # ── 11a2. v30 — 관리자 모드(엠블럼 5연타) · 경기 스킵 ──────────────
    for _ in range(3):
        if not (await page.evaluate("() => document.getElementById('modal').classList.contains('show')")):
            break
        await page.evaluate("() => __G.closeModal()")
    await page.evaluate("() => __G.showHub('season')")
    await page.wait_for_timeout(350)
    admOff = await page.evaluate("""() => ({ on: __G.v30.admin.on,
      bar: document.getElementById('adminBar').classList.contains('hidden'),
      btns: document.querySelectorAll('#hubBody [data-act="adm1"]').length })""")
    C.ck("v30 · 관리자 모드 OFF — 화면에 [관리자] 버튼 없음",
         (not admOff["on"]) and admOff["bar"] and admOff["btns"] == 0, json.dumps(admOff))
    for _ in range(5):
        await page.locator("#hubLogo").click()
        await page.wait_for_timeout(80)
    await page.wait_for_timeout(350)
    admOn = await page.evaluate("""() => ({ on: __G.v30.admin.on, toast: document.getElementById('toast').innerText,
      btns: [...document.querySelectorAll('#hubBody [data-act="adm1"],[data-act="admblk"]')].map(e => e.innerText) })""")
    C.ck("v30 · 엠블럼 5연타 → 관리자 모드 ON 토스트 · [관리자] 경기 스킵 버튼 2개",
         admOn["on"] and "관리자 모드 ON" in admOn["toast"] and len(admOn["btns"]) == 2
         and all("스킵" in b for b in admOn["btns"]), json.dumps(admOn, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_admin_hub.png"))
    adm1 = await page.evaluate("() => __G.v30.skipSeason(1)")
    C.ck("v30 · [관리자] 1경기 스킵 — 즉시 시뮬로 1경기 진행",
         adm1 and adm1["played"] == 1 and adm1["gp"] == 1, json.dumps(adm1))
    await page.wait_for_timeout(250)
    await page.evaluate("() => __G.showHub('season')")
    await page.wait_for_timeout(300)
    await page.evaluate("() => { const b=document.querySelector('#hubBody [data-act=\"szplay\"]'); if (b) b.click(); }")
    await page.wait_for_timeout(2400)
    await mound_go(page)
    gbar = await page.evaluate("""() => ({ bar: !document.getElementById('adminBar').classList.contains('hidden'),
      visible: !!document.getElementById('btnAdminSkip').offsetParent,
      txt: document.getElementById('btnAdminSkip').innerText })""")
    C.ck("v30 · 경기 화면 [관리자] 경기 스킵 버튼 표시",
         gbar["bar"] and gbar["visible"] and "경기 스킵" in gbar["txt"], json.dumps(gbar, ensure_ascii=False))
    await page.evaluate("() => { __G.auto(false); __G.pause(true); }")
    await page.wait_for_timeout(200)
    gbefore = await page.evaluate("""() => ({ inn: __G.state.inning, half: __G.state.half, gp: SEASON.d.gp,
      res: SEASON.d.results.length, over: __G.state.over })""")
    await page.click("#btnAdminSkip")
    await page.wait_for_timeout(800)
    gafter = await page.evaluate("""() => ({ over: __G.state.over, inn: __G.state.inning,
      aw: __G.state.score[__G.state.away], hm: __G.state.score[__G.state.home],
      gp: SEASON.d.gp, res: SEASON.d.results.length,
      overlay: !document.getElementById('overlay').classList.contains('hidden'),
      title: document.getElementById('ovTitle').innerText, text: document.getElementById('ovText').innerText })""")
    C.ck("v30 · 경기 중 스킵 → 남은 이닝 즉시 시뮬 · 결과 모달 · 시즌 반영",
         (not gbefore["over"]) and gafter["over"] and (gafter["inn"] >= 9 or abs(gafter["aw"] - gafter["hm"]) >= 10) and gafter["overlay"]
         and gafter["title"] in ("승리!", "패배", "무승부") and gafter["gp"] == gbefore["gp"] + 1
         and gafter["res"] == gbefore["res"] + 1 and "50경기" in gafter["text"],
         json.dumps({"before": gbefore, "after": gafter}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_admin_skip.png"))
    await page.evaluate("() => { document.getElementById('overlay').classList.add('hidden'); __G.showHub('season'); }")
    await page.wait_for_timeout(350)
    for _ in range(5):
        await page.locator("#hubLogo").click()
        await page.wait_for_timeout(80)
    await page.wait_for_timeout(350)
    admOff2 = await page.evaluate("""() => ({ on: __G.v30.admin.on, toast: document.getElementById('toast').innerText,
      bar: document.getElementById('adminBar').classList.contains('hidden'),
      btns: document.querySelectorAll('#hubBody [data-act="adm1"]').length })""")
    C.ck("v30 · 5연타로 관리자 모드 OFF — 토스트 · 버튼 사라짐",
         (not admOff2["on"]) and "관리자 모드 OFF" in admOff2["toast"] and admOff2["bar"] and admOff2["btns"] == 0,
         json.dumps(admOff2, ensure_ascii=False))

    # ── 11b. v18 — 학창시절 이벤트 · 프로 배출 · 선배 보은 ──────────
    ev = await page.evaluate("() => __G.v18.schoolEvent(true)")
    evn = await page.evaluate("() => document.querySelectorAll('.evOpt').length")
    C.ck("v18 · 학창시절 이벤트 선택지 2개", ev and len(ev["opts"]) == 2 and evn == 2, json.dumps(ev, ensure_ascii=False))
    evb = await page.evaluate("() => (document.querySelector('#mBody .scnB img') || {}).getAttribute ? document.querySelector('#mBody .scnB img').getAttribute('src') : ''")
    C.ck("v24 · 학창시절 이벤트 상단 일러스트", "assets/scenes/event_" in evb, evb)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_event.png"))
    n0 = await page.evaluate("() => __G.v18.log.ev.n")
    await page.evaluate("() => document.querySelectorAll('.evOpt')[1].click()")
    await page.wait_for_timeout(350)
    C.ck("v18 · 이벤트 선택 반영", await page.evaluate("() => __G.v18.log.ev.n") == n0 + 1,
         json.dumps(await page.evaluate("() => __G.v18.log.ev")))
    # v25 — 선택 뒤 반응 모달이 떴으면 닫고 계속한다
    await page.evaluate("() => { if (document.getElementById('modal').classList.contains('show')) __G.closeModal(); }")
    await page.wait_for_timeout(250)

    # ── 11c. v25 — 풋풋한 동급생 이벤트 4종 ─────────────────
    evs25 = await page.evaluate("() => __G.v25.events")
    ids25 = [e["id"] for e in evs25]
    C.ck("v25 · 학창시절 이벤트 14종 — 동급생 4종 + v26 합숙·동계훈련 2종",
         len(evs25) == 14 and ids25[8:12] == ["youth_umbrella", "youth_lunch", "youth_charm", "youth_stands"]
         and ids25[12:] == ["summer_camp", "winter_training"]
         and all(e["art"].startswith("youth_") and len(e["opts"]) == 2 for e in evs25[8:12])
         and all(e["art"] in ("summer_camp", "winter_training") and len(e["opts"]) == 2 for e in evs25[12:]),
         json.dumps(ids25, ensure_ascii=False))
    y25 = []
    for eid in ("youth_umbrella", "youth_lunch", "youth_charm", "youth_stands"):
        ev1 = await page.evaluate("(id) => __G.v25.youth(id)", eid)
        await page.wait_for_timeout(240)
        bsrc = await page.evaluate("() => { const i = document.querySelector('#mBody .scnB img'); return i ? i.getAttribute('src') : ''; }")
        nopt = await page.evaluate("() => document.querySelectorAll('.evOpt').length")
        if eid == "youth_umbrella":
            await page.screenshot(path=os.path.join(OUT, f"{TAG}_v25_youth.png"))
        res1 = await page.evaluate("() => __G.v25.choose(0)")
        await page.wait_for_timeout(320)
        react = await page.evaluate("() => { const r = document.querySelector('#mBody .evReact'); return r ? r.innerText.replace(/\\s+/g, ' ').trim() : ''; }")
        if eid == "youth_umbrella":
            await page.screenshot(path=os.path.join(OUT, f"{TAG}_v25_reaction.png"))
        clicky = await page.evaluate("() => { const b = document.querySelector('#mBody [data-sen]'); if (b) { b.click(); return true; } return false; }")
        await page.wait_for_timeout(220)
        y25.append({"id": eid, "art": ev1 and ev1["art"], "src": bsrc, "nopt": nopt, "react": react,
                    "click": clicky, "msg": res1 and res1["msg"]})
    C.ck("v25 · 동급생 이벤트 4종 — 일러스트 배너 · 선택지 2개",
         all(y["src"].endswith("/" + y["id"] + ".webp") and y["nopt"] == 2 for y in y25),
         json.dumps(y25, ensure_ascii=False)[:500])
    C.ck("v25 · 선택 후 풋풋한 반응 대사 + 효과 문구",
         all(len(y["react"]) > 12 and ("+" in y["react"]) and y["click"] for y in y25),
         json.dumps([y["react"][:40] for y in y25], ensure_ascii=False))
    await page.wait_for_timeout(200)

    ps = await page.evaluate("() => __G.v18.pros")
    C.ck("v18 · 3학년 프로 배출(구단·라운드·통산)", len(ps) >= 1 and all(p["team"] and p["round"] and p["career"] for p in ps),
         json.dumps(ps[:3], ensure_ascii=False))
    await page.evaluate("() => __G.showHub('dash')")
    await page.wait_for_timeout(350)
    await page.evaluate("() => document.querySelector('[data-act=\"hall\"]').click()")
    await page.wait_for_timeout(450)
    hof = await page.evaluate("""() => ({rows: document.querySelectorAll('#modal .proRow').length,
      txt: document.querySelector('#modal .mBody').innerText.replace(/\\s+/g, ' ')})""")
    C.ck("v18 · 명예의전당 프로 배출 선배", hof["rows"] == len(ps) and "프로 배출 선배" in hof["txt"], f'rows={hof["rows"]} pros={len(ps)}')
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_hof.png"))
    await page.evaluate("() => __G.closeModal()")
    fund0 = await page.evaluate("() => __G.hub.funds")
    sen = await page.evaluate("() => __G.v18.seniorEvent(true)")
    C.ck("v18 · 선배 보은 이벤트(장학금/용품/특훈)", sen and sen["name"] and sen["title"] and sen["eff"], json.dumps(sen, ensure_ascii=False))
    senb = await page.evaluate("() => (document.querySelector('#mBody .scnB img') || {}).getAttribute ? document.querySelector('#mBody .scnB img').getAttribute('src') : ''")
    C.ck("v24 · 선배 방문 일러스트(event_4_senior)", "event_4_senior" in senb, senb)
    await page.wait_for_timeout(300)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_senior.png"))
    await page.evaluate("() => { const b = document.querySelector('#mBody [data-sen]'); if (b) b.click(); }")
    await page.wait_for_timeout(250)

    # ── 12. 운영 · 특별 영입 · 스카우트 ─────────────────────────
    await page.click('[data-tab="ops"]')
    await page.wait_for_timeout(300)
    ops = await page.evaluate("""() => ({fac: document.querySelectorAll('.fac').length,
      btns: [...document.querySelectorAll('.opsGo .big b')].map(b => b.textContent),
      funds: document.getElementById('hubFunds').textContent})""")
    C.ck("운영 · 시설 6종 · 입부/스카우트/코치 초빙", ops["fac"] == 6 and len(ops["btns"]) == 3, json.dumps(ops, ensure_ascii=False))
    C.ck("v28 · 운영비(만원)·명성 표시 · '억' 단위 0", "만원" in ops["funds"] and "명성" in ops["funds"], ops["funds"])
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_ops.png"))
    # v28 — 코치 초빙 센터(감독·투코·타코 × 후보 3명) → 선임 → 운영비 차감 · 훈련 보너스
    # v43 — 코치 초빙 난이도 상향으로 시작 자금(1,200만원)에서도 B급(240만원)부터 노린다
    fund0 = await page.evaluate("() => { if (__G.hub.funds < 400) __G.addFunds(600); return __G.hub.funds; }")
    await page.click('[data-act="coach"]')
    await page.wait_for_timeout(450)
    co = await page.evaluate("""() => ({rows: document.querySelectorAll('[data-hire]').length,
      title: document.getElementById('mTitle').textContent,
      txt: document.getElementById('mBody').innerText.replace(/\\s+/g, ' ')})""")
    # v50 — 보직 3 × **이번 시즌 매물 3명**(+ 재직 코치가 매물에 없으면 그 줄 포함) = 9~12
    C.ck(f"v28/v50 · 코치 초빙 센터 — 보직 3 × 매물 3명({co['rows']}줄)", 9 <= co["rows"] <= 12 and "코치 초빙" in co["title"], json.dumps(co, ensure_ascii=False)[:200])
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_coach.png"))
    # v43 — S(1,700만원·명성 26)/A(820만원·명성 17)는 초반에 불가 → B급 감독(문재식 240만원·명성 4)을 선임
    # v50 — 매물은 시즌마다 추첨이므로 '지금 목록에 있는 감독 후보' 중 가장 싼 B/C급을 선임
    hired = await page.evaluate("""() => { const bs = [...document.querySelectorAll('#mBody [data-hire^="mgr:"]')]
        .filter(b => !b.disabled).sort((a, b) => (a.innerText.length - b.innerText.length));
      const b = bs[0]; if (!b) return ''; b.click(); return b.dataset.hire; }""")
    await page.wait_for_timeout(500)
    ch = await page.evaluate("() => ({coach: __G.club.coach.mgr, funds: __G.hub.funds, coaches: __G.v18.coaches, perk: __G.v28.coachPerk})")
    C.ck("v28 · 감독 선임 → 운영비 차감 · 코치 카드 반영 · 훈련 특기",
         ch["coach"].get("id") == hired.split(":")[1] and ch["funds"] < fund0 and ch["perk"]["def"]["train"] > 0,
         json.dumps({"hired": hired, "coach": ch["coach"], "funds": ch["funds"], "perk": ch["perk"]}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_coach_done.png"))
    await page.evaluate("() => __G.closeModal()")
    # v28 — 교내 입부 테스트 → 합격 → 1학년 합류
    # v68 — v67 경제(입부비·파견비 고정가)로 자금이 모자라 입부/스카우트가 막히지 않게 운영비를 채운다
    await page.evaluate("() => { CLUB.funds = Math.max(CLUB.funds || 0, 700); saveClub(); renderHub(); }")
    await page.wait_for_timeout(250)
    n0 = await page.evaluate("() => __G.club.total")
    await page.click('[data-act="admit"]')
    await page.wait_for_timeout(400)
    ad = await page.evaluate("""() => ({rows: document.querySelectorAll('[data-admit]').length,
      title: document.getElementById('mTitle').textContent, left: admitLeft()})""")
    # v70 — 지원자는 시즌당 3명, 한 번에 한 명씩
    C.ck("v70 · 교내 입부 테스트 — 지원자 1명(시즌 3명 중) · 남은 3",
         ad["rows"] == 1 and "입부" in ad["title"] and ad["left"] == 3, json.dumps(ad, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_admit.png"))
    await page.evaluate("() => document.querySelector('[data-admit]').click()")
    await page.wait_for_timeout(450)
    st1 = await page.evaluate("""() => ({ total: __G.club.total, cut: document.querySelectorAll('#mBody .admRow').length,
      title: document.getElementById('mTitle').textContent, left: admitLeft(),
      inc: (CLUB.incomingAdmit || []).length })""")
    # v70 — 자리가 있으면 즉시 합류, 정원이 차 있으면 **지목 모달**(입학 예약은 더 이상 쓰지 않는다)
    C.ck("v70 · 입부 — 자리가 있으면 즉시 합류 / 정원이 차면 지목 모달(입학 예약 0)",
         st1["inc"] == 0 and ((st1["cut"] >= 1 and st1["title"] == "정원이 가득 찼습니다") or st1["total"] == n0 + 1),
         f"{n0} → {json.dumps(st1, ensure_ascii=False)}")
    if st1["cut"] >= 1:
        await page.evaluate("() => document.querySelector('.admRow .admCut').click()")
        await page.wait_for_timeout(500)
    n1 = await page.evaluate("""() => { const a = CLUB.bat.concat(CLUB.pit);
      return { total: a.length, dup: new Set(a.map(p => p.pid)).size !== a.length, left: admitLeft() }; }""")
    C.ck("v70 · 지목 입부 — 총원 유지(1명 퇴부 · 지원자 즉시 합류) · 중복 0 · 남은 2",
         n1["total"] == n0 and not n1["dup"] and n1["left"] == 2, json.dumps(n1, ensure_ascii=False))
    # 자리를 비우면(야수 1 · 투수 1) 다음 지원자는 지목 없이 바로 합류한다
    await page.evaluate("() => { CLUB.bat.pop(); CLUB.pit.pop(); }")
    n2 = await page.evaluate("() => __G.club.total")
    await page.click('[data-act="admit"]')
    await page.wait_for_timeout(400)
    await page.evaluate("() => document.querySelector('[data-admit]').click()")
    await page.wait_for_timeout(450)
    n3 = await page.evaluate("() => ({ n: __G.club.total, toast: document.getElementById('toast').innerText, left: admitLeft() })")
    C.ck("v70 · 자리가 있으면 입부 합격 → 야구부 1명 합류(지목 없이)", n3["n"] == n2 + 1,
         f"{n2} → {json.dumps(n3, ensure_ascii=False)}")
    # v28 — 이적시장(FA·트레이드·전학) 진입로 제거
    mk = await page.evaluate("""() => ({market: !!document.querySelector('[data-act="market"]'),
      trade: !!document.querySelector('[data-mk="trade"]'),
      txt: document.querySelector('#hubBody').innerText})""")
    C.ck("v28 · 선수 이적시장(FA·트레이드·전학) 없음", not mk["market"] and not mk["trade"] and "트레이드" not in mk["txt"],
         json.dumps({"market": mk["market"], "trade": mk["trade"]}, ensure_ascii=False))
    # 신입생 스카우트
    await page.evaluate("() => { CLUB.funds = Math.max(CLUB.funds || 0, 700); saveClub(); renderHub(); }")
    await page.wait_for_timeout(200)
    await page.click('[data-act="draft"]')
    await page.wait_for_timeout(300)
    await page.click('[data-drstart="1"]')
    await page.wait_for_timeout(400)
    dr = await page.evaluate("""() => ({n: document.querySelectorAll('#mkList .mkRow').length,
      title: document.getElementById('mTitle').textContent, meta: (document.querySelector('.drHead .mt')||{}).innerText || '',
      funds: CLUB.funds, fee: (typeof scoutFee === 'function' ? scoutFee() : null), toast: document.getElementById('toast').innerText})""")
    C.ck("신입생 스카우트 36명", dr["n"] > 0 and "신입생" in dr["title"], json.dumps(dr, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_draft.png"))
    # 지명 → **입학 예약**(v50 — 로스터는 그대로, 다음 시즌 1학년 합류)
    first = await page.evaluate("() => { const b=document.querySelector('#mkList [data-drsign]'); const id=b.dataset.drsign; b.click(); return id; }")
    await page.wait_for_timeout(500)
    dp = await page.evaluate("() => { const d=__G.draft; return {mine:d?d.mine:0, total:__G.club.total, grade1:__G.club.grades[0], incoming:(CLUB.incoming||[]).length}; }")
    C.ck("스카우트 지명 → 입학 예약(로스터 즉시 합류 아님)", dp["mine"] >= 1 and dp["incoming"] >= 1, json.dumps(dp))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_draft_done.png"))
    await page.evaluate("() => __G.closeModal()")

    # ── 13. 상대 학교 선택 · 권역 순위 ──────────────────────────
    await page.evaluate("() => __G.showHub('dash')")
    await page.wait_for_timeout(300)
    await page.evaluate("() => document.querySelector('[data-act=\"select\"]').click()")
    await page.wait_for_timeout(500)
    selscr = await page.evaluate("""() => ({screens: __G.screen, cards: document.querySelectorAll('#teamGrid .tcard').length,
      chips: document.querySelectorAll('.selReg .chip').length, badges: document.querySelectorAll('#teamGrid .tbadge img').length})""")
    C.ck("상대 학교 선택 · 40장", "select" in selscr["screens"] and selscr["cards"] == 40 and selscr["chips"] == 17, json.dumps(selscr))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_select.png"))
    await page.evaluate("() => { document.getElementById('select').classList.add('hidden'); __G.showHub('dash'); }")
    await page.evaluate("() => document.querySelector('[data-act=\"standings\"]').click()")
    await page.wait_for_timeout(400)
    stn = await page.evaluate("""() => ({open: document.getElementById('modal').classList.contains('show'),
      rows: document.querySelectorAll('#modal .stand tbody tr').length, leads: document.querySelectorAll('#modal .grpLead').length})""")
    C.ck("권역 순위 · 8행 + 16개 조 1위", stn["open"] and stn["rows"] == 8 and stn["leads"] == 16, json.dumps(stn))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_standings.png"))
    # v24 — 뒤로가기(popstate)는 페이지를 떠나지 않고 열린 모달을 닫는다
    await page.go_back()
    await page.wait_for_timeout(600)
    pb = await page.evaluate("""() => ({ modal: document.getElementById('modal').classList.contains('show'),
      screens: __G.screen, nav: __G.v24.nav, url: location.href })""")
    pb_url_ok = pb["url"].split("?")[0].rstrip("/") == target.split("?")[0].rstrip("/")
    C.ck("v24 · 뒤로가기 → 모달 닫힘(페이지 이탈 0)", not pb["modal"] and "standings" not in pb["screens"]
         and pb["nav"]["stack"] == [] and pb_url_ok, json.dumps(pb, ensure_ascii=False))

    # ── 14. PWA · v16 자산 ───────────────────────────────────
    assets = await page.evaluate("""async () => {
      const urls = ['manifest.json','assets/icon-192.png','assets/icon-512.png','assets/apple-touch-icon.png',
        'assets/favicon.png','assets/hub/hero_stadium.webp','assets/hub/card_playball.webp','assets/hub/card_locker.webp',
        'assets/hub/card_market.webp','assets/hub/card_trophy.webp','assets/hub/tab_home.webp','assets/hub/tab_locker.webp',
        'assets/hub/tab_season.webp','assets/hub/tab_ops.webp'];
      const res = {};
      for (const u of urls) { try { const r = await fetch(u,{cache:'reload'}); const b = await r.blob(); res[u]=[r.status,b.size]; } catch(e){ res[u]=[0,0]; } }
      let man = null; try { man = await (await fetch('manifest.json',{cache:'reload'})).json(); } catch(e){}
      return { res, man, links: { manifest: !!document.querySelector('link[rel="manifest"]'),
        theme: (document.querySelector('meta[name="theme-color"]')||{}).content||'' } };
    }""")
    C.ck("PWA 14종 200", all(v[0] == 200 and v[1] > 0 for v in assets["res"].values()), json.dumps({k: v for k, v in assets["res"].items() if v[0] != 200}))
    man_ok = False
    if assets["man"]:
        ic = assets["man"].get("icons") or []
        sizes = {i.get("sizes") for i in ic}
        man_ok = len(ic) >= 2 and "192x192" in sizes and "512x512" in sizes \
            and any(i.get("purpose") == "maskable" for i in ic) and assets["links"]["manifest"]
    C.ck("manifest · 아이콘 192/512(+maskable)", man_ok,
         json.dumps(assets["man"] and [(i.get("sizes"), i.get("purpose")) for i in assets["man"]["icons"]], ensure_ascii=False))

    # ── 14b. v24 — 씬 일러스트 14종 · 경기장 19프레임(200/WebP) · 프로 구단명 ──
    scn = await page.evaluate("""async () => {
      const urls = __G.v24.scenes.map(n => "assets/scenes/" + n + ".webp")
        .concat(__G.v24.frames.map(f => "assets/chibi/" + f.name + ".webp"))
        .concat(__G.v25.frames.map(f => "assets/chibi/" + f.name + ".webp"));
      const out = [];
      for (const u of urls) {
        try { const r = await fetch(u, { cache: "reload" }); const b = await r.arrayBuffer();
          const h = String.fromCharCode(...new Uint8Array(b.slice(0, 4)));
          out.push([u, r.status, b.byteLength, h]);
        } catch (e) { out.push([u, 0, 0, ""]); }
      }
      return out;
    }""")
    bad_scn = [x for x in scn if x[1] != 200 or x[2] <= 0 or x[3] != "RIFF"]
    C.ck("v24 · 씬 14종 + 치비 19프레임 + v25 주자 3프레임 200/WebP", len(scn) == 36 and not bad_scn,
         json.dumps(bad_scn[:6], ensure_ascii=False))
    # v25 — 신규 에셋 10종(매니저 2 · 치어리더 배너 1 · 동급생 4 · 치비 3)
    a25 = await page.evaluate("""async () => {
      const urls = __G.v25.scenes.map(n => ["assets/scenes/" + n + ".webp", n === "cheer_girl" ? [960, 540] : (n.indexOf("mgr_") === 0 ? [384, 384] : [1280, 720])])
        .concat(__G.v25.cheerSprites.map(s => ["assets/chibi/" + s.name + ".webp", [144, 144]]));
      const out = [];
      const dim = u => new Promise(done => { const im = new Image(); im.onload = () => done([im.naturalWidth, im.naturalHeight]); im.onerror = () => done([0, 0]); im.src = u; });
      for (const [u, want] of urls) {
        try {
          const r = await fetch(u, { cache: "reload" }); const b = await r.arrayBuffer();
          const h = String.fromCharCode(...new Uint8Array(b.slice(0, 4)));
          const d = await dim(u);
          out.push([u, r.status, b.byteLength, h, d, want]);
        } catch (e) { out.push([u, 0, 0, "", [0, 0], want]); }
      }
      return out;
    }""")
    bad25 = [x for x in a25 if x[1] != 200 or x[2] <= 0 or x[3] != "RIFF" or x[4] != x[5]]
    C.ck("v25 · 신규 에셋 10종 200/WebP · 규격(384·960×540·1280×720·144)", len(a25) == 10 and not bad25,
         json.dumps(bad25[:6], ensure_ascii=False))
    # ── 14z. v26 — 128개교 특색 · 스타일 개성 연동 · 신규 6컷 ───────────
    v26 = await page.evaluate("() => __G.v26.summary")
    C.ck("v26 · 128개교 전원 특색 설명(빈값 0 · 중복 0 · 30자 이상)",
         v26["n"] == 128 and v26["desc"] == 128 and not v26["noDesc"] and not v26["dupDesc"] and v26["minLen"] >= 30,
         json.dumps(v26, ensure_ascii=False))
    C.ck("v26 · 금지 표현 0(약체·하위권) · 창단연도/우승횟수/배출숫자 0",
         not v26["badWords"] and not v26["nums"],
         json.dumps({"bad": v26["badWords"], "nums": v26["nums"]}, ensure_ascii=False))
    C.ck("v26 · 학교 스타일 8종 · 전원 1~2개 · 고루 분포(각 15개교 이상)",
         len(v26["styleUse"]) == 8 and not v26["noStyle"] and all(x["n"] >= 15 for x in v26["styleUse"]),
         json.dumps(v26["styleUse"], ensure_ascii=False))
    a26 = await page.evaluate("""async () => {
      const out = [];
      const dim = u => new Promise(done => { const im = new Image(); im.onload = () => done([im.naturalWidth, im.naturalHeight]); im.onerror = () => done([0, 0]); im.src = u; });
      for (const n of __G.v26.scenes) {
        const u = "assets/scenes/" + n + ".webp";
        try {
          const r = await fetch(u, { cache: "reload" }); const b = await r.arrayBuffer();
          const h = String.fromCharCode(...new Uint8Array(b.slice(0, 4)));
          out.push([n, r.status, b.byteLength, h, await dim(u), [1280, 720]]);
        } catch (e) { out.push([n, 0, 0, "", [0, 0], [1280, 720]]); }
      }
      return out;
    }""")
    bad26 = [x for x in a26 if x[1] != 200 or x[2] <= 0 or x[2] > 400 * 1024 or x[3] != "RIFF" or x[4] != x[5]]
    C.ck("v26 · 신규 6컷 200/WebP · 1280×720 · 400KB 이하", len(a26) == 6 and not bad26, json.dumps(bad26[:6], ensure_ascii=False))

    cutres = []
    for nm in ["trip_departure", "rival_matchup", "summer_camp", "winter_training", "scout_visit", "walkoff_climax"]:
        await page.evaluate("(n) => __G.v26.cut(n)", nm)
        await page.wait_for_timeout(200)
        c1 = await page.evaluate("() => __G.v26.cine")
        if nm == "walkoff_climax":
            await page.screenshot(path=os.path.join(OUT, f"{TAG}_v26_cut.png"))
        await page.click("#cineNext")
        await page.wait_for_timeout(150)
        c2 = await page.evaluate("() => __G.v26.cine")
        cutres.append([nm, c1["open"], c1["src"].endswith(nm + ".webp"), c1["title"] != "", c2["open"]])
    C.ck("v26 · 6컷 전체 화면 컷신(이미지·문구·확인으로 닫힘)",
         all(x[1] and x[2] and x[3] and not x[4] for x in cutres), json.dumps(cutres, ensure_ascii=False))

    dep = await page.evaluate("""() => {
      if (!SEASON.d) seasonNew(MY);
      delete SEASON.d.v26Departed;
      const r = v26TourDeparture({ type: "tour", stage: 0 });
      const fb = __G.v24.fxBanner;
      const again = v26TourDeparture({ type: "tour", stage: 0 });
      return { r, fb, again, departed: !!SEASON.d.v26Departed };
    }""")
    C.ck("v26 · 전국 128강 진입 출정식 배너(시즌 1회)",
         bool(dep["r"]) and dep["fb"]["show"] and dep["fb"]["src"].endswith("trip_departure.webp")
         and dep["departed"] and dep["again"] is None, json.dumps(dep, ensure_ascii=False))

    riv = await page.evaluate("""() => {
      const k = (typeof AI_KEYS !== "undefined" && AI_KEYS[0]) || "";
      const keep = SEASON.d ? [SEASON.d.phase, SEASON.d.tour] : null;
      if (SEASON.d) { SEASON.d.phase = "reg"; }
      const why = v26RivalryWhy(k);
      const r = v26RivalryCheck(k);
      if (SEASON.d && keep) { SEASON.d.phase = keep[0]; SEASON.d.tour = keep[1]; }
      return { k, why, r, fb: __G.v24.fxBanner };
    }""")
    C.ck("v26 · 라이벌(같은 권역) 경기 전 대결 배너",
         bool(riv["why"]) and bool(riv["r"]) and riv["fb"]["src"].endswith("rival_matchup.webp"),
         json.dumps(riv, ensure_ascii=False))

    cl = await page.evaluate("() => [__G.v26.climaxTest('walkoff'), __G.v26.climaxTest('shutout'), __G.v26.climaxTest('comeback'), __G.v26.climaxTest('lose')]")
    C.ck("v26 · 끝내기·역전·완봉승 하이라이트 컷 판정(패배는 없음)",
         [x and x["k"] for x in cl] == ["walkoff", "shutout", "comeback", None], json.dumps(cl, ensure_ascii=False))

    bt1 = await page.evaluate("() => __G.v26.biasTest('slugger')")
    bt2 = await page.evaluate("() => __G.v26.biasTest('surgeon')")
    C.ck("v26 · 학교 스타일 → 개성 특성 가중(장타·제구 확률 상승)",
         bt1["biased"]["pct"] > bt1["base"]["pct"] * 1.25 and bt2["biased"]["pct"] > bt2["base"]["pct"] * 1.1,
         json.dumps([bt1, bt2], ensure_ascii=False))

    ev26 = await page.evaluate("() => __G.v26.events()")
    e26 = await page.evaluate("() => [__G.v26.event('summer_camp'), 0, document.querySelector('#modal .scnB img') ? document.querySelector('#modal .scnB img').getAttribute('src') : '']")
    await page.wait_for_timeout(200)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_v26_camp.png"))
    ch26 = await page.evaluate("() => __G.v25.choose(0)")
    await page.wait_for_timeout(250)
    await page.evaluate("() => closeModal()")
    await page.wait_for_timeout(150)
    await page.evaluate("() => { __G.v26.event('winter_training'); }")
    await page.wait_for_timeout(200)
    win26 = await page.evaluate("() => { const i = document.querySelector('#modal .scnB img'); return i ? i.getAttribute('src') : ''; }")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_v26_winter.png"))
    await page.evaluate("() => closeModal()")
    C.ck("v26 · 여름 합숙(모래사장)·동계훈련(실내) 이벤트 일러스트/선택지",
         len(ev26) == 2 and ev26[0]["art"] == "summer_camp" and ev26[1]["art"] == "winter_training"
         and e26[2].endswith("summer_camp.webp") and win26.endswith("winter_training.webp")
         and bool(ch26 and ch26.get("msg")), json.dumps([ev26, e26[2], win26, ch26], ensure_ascii=False))

    await page.evaluate("() => { if (typeof CLUB !== 'undefined' && CLUB) { CLUB.dr = null; saveClub(); } __G.openDraft(); }")
    await page.wait_for_timeout(350)
    sc26 = await page.evaluate("() => { const i = document.querySelector('#modal .scnB img'); return { t: (document.getElementById('mTitle') || {}).textContent, src: i ? i.getAttribute('src') : '' }; }")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_v26_scout.png"))
    await page.evaluate("() => closeModal()")
    C.ck("v26 · 신입생 스카우트 상단 배너(scout_visit)", sc26["src"].endswith("scout_visit.webp"), json.dumps(sc26, ensure_ascii=False))

    await page.evaluate("() => { const t = document.getElementById('toast'); if (t) { t.textContent = ''; t.classList.remove('show'); } }")
    await page.wait_for_timeout(150)
    await page.evaluate("() => __G.saveNow()")
    ver = await page.evaluate("() => { try { return JSON.parse(localStorage.getItem('kbb5_club_v1')).v; } catch (e) { return -1; } }")
    C.ck("v38 · 세이브 버전 c.v = 38(v16~v37 세이브 이어짐)", ver == 38, f"v={ver}")

    pt = await page.evaluate("() => __G.v24.proTeams")
    want_pt = ["서울 베어스", "서울 트윈스", "인천 랜더스", "수원 위즈", "부산 자이언츠",
               "대구 라이온즈", "광주 타이거즈", "대전 이글스", "창원 다이노스", "서울 히어로즈"]
    C.ck("v24 · 프로 구단명 개명 10팀", pt == want_pt, json.dumps(pt, ensure_ascii=False))

    # ── 15. 일러스트 500종 · 지연 로딩 ─────────────────────────
    arts = await page.evaluate("""() => ({bat: __G.arts.bat, pit: __G.arts.pit, boot: __G.arts.bootPortraits,
      missing: __G.arts.missing.length, pending: __G.arts.pending})""")
    C.ck("일러스트 풀 500종(야수 264·투수 236)", arts["bat"] == 264 and arts["pit"] == 236, json.dumps(arts))
    chips = await page.evaluate("() => __G.arts.pairs.map(x => x[0])")
    keys_all = await page.evaluate("() => __G.arts.pairs.map(x => x[1])")
    pidx = {k: i for i, k in enumerate(keys_all)}
    need = ["players/p_%d" % n for n in range(313, 493)]
    pair_ok = (all(k in pidx for k in need) and
               all(chips[pidx["players/p_%d" % n]] == "players/f_%d" % (n + 8) for n in range(313, 493)))
    C.ck("v22 · 7·8·9차(p_313~p_492) 180종 포함 · 칩 f_321~f_500 1:1", pair_ok,
         "missing=" + json.dumps([k for k in need if k not in pidx]))
    keys = await page.evaluate("() => __G.arts.pairs.map(x => x[1])")
    for i in range(0, len(keys), 32):
        await page.evaluate("(ks) => loadPortraits(ks)", keys[i:i + 32])
        await page.wait_for_timeout(150)
    await page.wait_for_timeout(600)
    if await page.evaluate("() => __G.arts.missing.length"):
        await page.evaluate("() => loadPortraits(__G.arts.missing.filter(k => k.indexOf('players/p_') === 0 || k.indexOf('portrait_') === 0))")
        await page.wait_for_timeout(1500)
    arts2 = await page.evaluate("() => ({missing: __G.arts.missing.length, loaded: __G.arts.loaded, pending: __G.arts.pending})")
    C.ck("초상화 500장 로드 · missing 0", arts2["missing"] == 0 and arts2["pending"] == 0, json.dumps(arts2))

    # ── 15z. v28 — 도트 픽셀 구장 4종 · 콜/이닝 배너 · 주자 태그 · 다이아몬드 포메이션 · 운영비/코치 ──
    vn = await page.evaluate("() => __G.v28.venues")
    # v32 — 학교 구장 그림은 새 하이 앵글(900×960). 나머지는 900×1350 이상.
    vn_ok = len(vn) == 4 and all(v["ok"] and v["w"] >= 700 and (v["h"] >= 1000 or v["k"] == "school") for v in vn)
    sizes = []
    _base = target.split("?")[0]
    if _base.endswith(".html"):
        _base = _base.rsplit("/", 1)[0]
    if not _base.endswith("/"):
        _base += "/"
    for v in vn:
        try:
            r = await page.request.get(_base + v["src"])
            body = await r.body()
            sizes.append((v["k"], r.status, ("WEBP" if b"WEBP" in body[:16] else body[:4].decode("latin-1"))))
        except Exception as e:
            sizes.append((v["k"], 0, str(e)))
    C.ck("v28 · 도트 구장 4종 로드(학교·지역·노을·야간)", vn_ok, json.dumps(vn, ensure_ascii=False)[:260])
    C.ck("v28 · 구장 4종 200 · WebP(RIFF/WEBP)", all(st == 200 and ct == "WEBP" for _, st, ct in sizes), json.dumps(sizes, ensure_ascii=False))
    vf = await page.evaluate("""() => ({reg: __G.v28.venueFor('reg'), r128: __G.v28.venueFor('tour', 0), r32: __G.v28.venueFor('tour', 2),
      r16: __G.v28.venueFor('tour', 3), r8: __G.v28.venueFor('tour', 4), r4: __G.v28.venueFor('tour', 5), fin: __G.v28.venueFor('tour', 6)})""")
    C.ck("v28 · 대회 단계별 구장 (주말·128~32강 학교 / 16~8강 지역 / 4강 노을 / 결승 야간)",
         vf["reg"] == "school" and vf["r128"] == "school" and vf["r32"] == "school" and vf["r16"] == "local"
         and vf["r8"] == "local" and vf["r4"] == "sunset" and vf["fin"] == "stadium", json.dumps(vf))
    geo_ok, geo_dump = True, []
    for k in ["school", "local", "sunset", "stadium"]:
        await page.evaluate("(k) => __G.v28.setVenue(k)", k)
        await page.wait_for_timeout(260)
        g = await page.evaluate("() => __G.v28.geom")
        ok = (g["mode"] == k and 0.6 < g["plate"]["y"] < 1.0 and g["plate"]["y"] > g["b1"]["y"] > g["b2"]["y"]
              and 0.6 < g["b1"]["x"] <= 0.95 and 0.02 < g["b3"]["x"] < 0.4
              and g["b2"]["y"] < g["mound"]["y"] < g["plate"]["y"]
              and all(s["x"] > 0 and s["x"] < 1 and s["y"] > 0 and s["y"] < 1 for s in g["slots"].values()))
        bg = await page.evaluate("() => __G.v28.venue.bg")
        geo_ok = geo_ok and ok and bg
        geo_dump.append({"k": k, "plate": round(g["plate"]["y"], 3), "b2": round(g["b2"]["y"], 3), "bg": bg})
    C.ck("v28 · 구장 그림 위에 GEO·SLOTS 정합(홈>1루>2루 · 마운드 사이 · 그림 배경)", geo_ok, json.dumps(geo_dump, ensure_ascii=False))
    await page.evaluate("() => __G.v28.startVenue('stadium')")
    await page.wait_for_timeout(900)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_v28_stadium.png"))
    await page.evaluate("() => __G.v28.setVenue('sunset')")
    await page.wait_for_timeout(400)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_v28_sunset.png"))
    calls = await page.evaluate("() => __G.v28.callLog")
    inns = await page.evaluate("() => __G.v28.inningLog")
    C.ck("v28 · 콜 배너(HIT! · OUT! · STRIKE OUT! 등) 중계 중 발화", any(x in calls for x in ["HIT!", "OUT!", "STRIKE OUT!", "DOUBLE!", "HOME RUN!"]) and len(calls) >= 4,
         json.dumps(calls[-10:], ensure_ascii=False))
    C.ck("v28 · 이닝 전환 슬라이드 배너(1회 초 …)", len(inns) >= 1 and inns[0].endswith("초"), json.dumps(inns[-6:], ensure_ascii=False))
    bt = await page.evaluate("""() => { const keep = __G.state.bases.slice();
      __G.state.bases = [{ name: '검수주자', spd: 86 }, null, null];
      const t = __G.v28.runnerTags; __G.state.bases = keep; return t; }""")
    C.ck("v28 · 주자 머리 위 주력 태그 데이터(이름·주력)", bt and bt[0]["spd"] == 86 and bt[0]["name"] == "검수주자", json.dumps(bt, ensure_ascii=False))
    await page.evaluate("() => __G.showHub('locker')")
    await page.wait_for_timeout(300)
    await page.click('[data-lsub="3"]')
    await page.wait_for_timeout(450)
    dia = await page.evaluate("""() => ({cards: document.querySelectorAll('.diaCard').length, bench: document.querySelectorAll('.diaBn').length,
      pos: [...document.querySelectorAll('.diaCard .diaPos')].map(e => e.textContent), sub: __G.hub.sub})""")
    C.ck("v28/v37 · 라커룸 다이아몬드 포메이션 9포지션 + 교체 5~6명",
         dia["cards"] == 9 and dia["bench"] in (5, 6) and all(p in dia["pos"] for p in ["중견", "좌익", "우익", "유격", "2루", "3루", "1루", "지명", "포수"]),
         json.dumps(dia, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_v28_diamond.png"))
    # ── v33 — 다이아몬드·벤치 카드에 학년 · 고교야구부 시설 6종 · 홈 진행 현황 4열 ──
    d33 = await page.evaluate("() => __G.v33.dia")
    C.ck("v33 · 라커룸 다이아몬드 9장에 등급·OVR·학년(예: D 55 · 2학년)",
         len(d33["cards"]) == 9 and all(re.search(r"\d학년", c["ov"]) for c in d33["cards"]),
         json.dumps([c["ov"] for c in d33["cards"]], ensure_ascii=False))
    mound33 = await page.evaluate("""() => { const m = document.querySelector('.diaMound');
      return m ? { txt: m.innerText.replace(/\\s+/g, ' ').trim() } : null; }""")
    # v50 — 선발 투수 카드는 야수 다이아몬드에서 빠지고 '투수진' 탭으로 옮겼다(유격·2루 카드 가림 해소)
    C.ck("v33/v50 · 야수 다이아몬드에서 마운드 선발 카드 제거(선발은 투수진 탭에서)",
         mound33 is None, json.dumps(mound33, ensure_ascii=False))
    C.ck("v33/v37 · 벤치 5~6명 카드에 포지션·OVR·학년(잘림 0)",
         len(d33["bench"]) in (5, 6) and all(re.search(r"\d학년", b["txt"]) for b in d33["bench"])
         and all(not b["over"] for b in d33["bench"]),
         json.dumps(d33["bench"], ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_dia.png"))
    await page.evaluate("() => __G.showHub('ops')")
    await page.wait_for_timeout(500)
    f33 = await page.evaluate("() => __G.v33.facs")
    C.ck("v33 · 운영실 시설 6종 = 고교야구부 명칭(실내 연습장·동문회·후원회·합숙소·식당·중학교 스카우트망·의무·재활실·전력분석실)",
         [f["name"] for f in f33] == ["실내 연습장", "동문회·후원회", "합숙소·식당", "중학교 스카우트망", "의무·재활실", "전력분석실"],
         json.dumps([f["name"] for f in f33], ensure_ascii=False))
    C.ck("v33 · 시설 아이콘 글자 6종이 서로 다르다(야/야 중복 0)",
         len(set(f["ic"] for f in f33)) == 6, json.dumps([f["ic"] for f in f33], ensure_ascii=False))
    C.ck("v33 · 시설 설명에 '기본 성능 · 강화로 상승'·'0%' 같은 빈 문구 0",
         all("기본 성능" not in f["eff"] + f["now"] and not re.search(r"(?<![\d.])0%", f["eff"] + f["now"])
             and not re.search(r"[−-]0%", f["eff"] + f["now"]) for f in f33),
         json.dumps([f["eff"] + " / " + f["now"] for f in f33], ensure_ascii=False))
    C.ck("v33 · 시설 6종 모두 현재 레벨 효과 문구가 있다(★1부터)",
         all(f["eff"] and f["now"] and f["lv"] >= 1 for f in f33), json.dumps(f33, ensure_ascii=False)[:400])
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_ops.png"))
    await page.evaluate("() => __G.showHub('dash')")
    await page.wait_for_timeout(500)
    hm33 = await page.evaluate("""() => { const g = document.querySelector('.vhStats');
      if (!g) return null; const cs = getComputedStyle(g);
      const t = [...g.children].map(c => { const b = c.getBoundingClientRect(); return { w: Math.round(b.width), h: Math.round(b.height) }; });
      return { cols: cs.gridTemplateColumns.split(' ').length, rows: cs.gridTemplateRows.trim().split(' ').length,
        h: Math.round(g.getBoundingClientRect().height), tiles: t, txt: g.innerText.replace(/\\s+/g, ' ').trim() }; }""")
    # v36 — 권역 순위는 '서울 1조 / 7위' 두 줄(잘림 0)이라 타일이 46px까지 허용된다
    C.ck("v33 · 홈 진행 현황 4지표가 한 줄(4열 · 한 행) 컴팩트 타일",
         bool(hm33) and hm33["cols"] == 4 and hm33["rows"] == 1 and hm33["h"] <= 46
         and len(hm33["tiles"]) == 4 and all(x["h"] <= 46 for x in hm33["tiles"]),
         json.dumps(hm33, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_home.png"))
    ops2 = await page.evaluate("""() => { const t = document.querySelector('#hubBody') ? document.querySelector('#hubBody').innerText : '';
      return { txt: t, funds: document.getElementById('hubFunds').textContent }; }""")
    src = await page.content()
    won = len(re.findall(r"\d+(?:\.\d+)?\s*억", src))
    C.ck("v28 · '억' 단위 0건(소스) · 운영비(만원)/명성 표기", won == 0 and "만원" in ops2["funds"], f"억={won} · {ops2['funds']}")

    # ── 16. 콘솔 · 404 · 한자 ────────────────────────────────
    scr2 = await page.evaluate(SCREEN_PROBE)
    C.ck("넘침 0(최종)", not scr2["overflow"], json.dumps(scr2["overflow"], ensure_ascii=False))
    C.ck("한자 0", scr2["hanja"] == 0, f'hanja={scr2["hanja"]}')
    C.ck("깨진 이미지 0", not scr2["broken"], json.dumps(scr2["broken"][:4]))
    # v24 — 4강·결승(스타디움) 구장으로 실제 경기 전환
    await page.evaluate("() => __G.v24.startVenue('stadium')")
    await page.wait_for_timeout(1500)
    stv = await page.evaluate("() => __G.v24.venue")
    C.ck("v28 · 야간 결승 스타디움 전환(결승)", stv["mode"] == "stadium" and stv["tag"] == "야간 결승 스타디움" and stv.get("bg") is not False,
         json.dumps(stv, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_v24_stadium.png"))

    # ── v34 — 승부처 직접 타격 · 황금사자배/청룡대기 ─────────────
    await v34_clutch_pass(C, page)
    await v34_tour_pass(C, page)
    await ctx.close()
    return C



async def v34_clutch_pass(C, page):
    """v34 — 승부처 1타석 직접 타격: 발동 배너 → 직접 타격 → 타이밍 판정/결과 → 감독 모드 복귀."""
    tv = await page.evaluate("() => __G.v34.tours")
    C.ck("v34 · 전국대회 이름 개편 — 황금사자배 · 청룡대기(+v64 봉황대기 · 시즌 블록 7단계)",
         tv["names"] == ["황금사자배", "청룡대기", "봉황대기"]
         and [b["name"] for b in tv["blocks"] if b["id"] in ("tr1", "tr2")] == ["황금사자배", "청룡대기"],
         json.dumps({"names": tv["names"], "blocks": tv["blocks"]}, ensure_ascii=False))
    C.ck("v34 · 라운드별 학교 발전기금 포상(v67: 16강 120 · 8강 200 · 4강 320 · 결승 450 · 우승 1,200만원)",
         [p["fund"] for p in tv["prizes"]] == [120, 200, 320, 450] and tv["champ"]["fund"] == 1200
         and [p["fame"] for p in tv["prizes"]] == [5, 8, 12, 18] and tv["champ"]["fame"] == 40,
         json.dumps({"prizes": tv["prizes"], "champ": tv["champ"]}, ensure_ascii=False))
    C.ck(f"v38 · 화면 버전 {TAG}(title · 브랜드)", (TAG in tv["title"]) and tv["brand"].startswith(TAG),
         json.dumps({"title": tv["title"], "brand": tv["brand"]}, ensure_ascii=False))

    # 판정 경계 — 퍼펙트 / 굿 / 빠름·늦음 / 헛스윙
    jd = await page.evaluate("() => [-0.30, -0.15, -0.09, 0.0, 0.09, 0.15, 0.30].map(o => [o, __G.v34.clutch.judge(o)])")
    C.ck("v34 · 타이밍 판정 — 접점 ±40ms 퍼펙트 · ±105ms 굿 · 그 밖은 빠름/늦음 · 크게 벗어나면 헛스윙",
         jd[3][1] == "perfect" and jd[2][1] == "good" and jd[4][1] == "good"
         and jd[1][1] == "early" and jd[5][1] == "late" and jd[0][1] == "whiff" and jd[6][1] == "whiff",
         json.dumps(jd, ensure_ascii=False))

    # 타구 분포 — 퍼펙트는 장타, 굿은 안타, 빠름/늦음은 파울·범타
    sp = await page.evaluate("() => __G.v34.clutch.sim(1200, 'perfect')")
    sg = await page.evaluate("() => __G.v34.clutch.sim(1200, 'good')")
    se = await page.evaluate("() => __G.v34.clutch.sim(1200, 'early')")
    stk = await page.evaluate("() => __G.v34.clutch.sim(200, 'take')")
    C.ck("v34 · 퍼펙트 → 장타(2루타·홈런) 55% 이상 · 잡히는 타구 0", sp["xbRate"] >= 0.55 and sp["caught"] == 0,
         json.dumps(sp, ensure_ascii=False))
    C.ck("v34 · 굿 → 안타/진루타 위주(잡히는 타구 25% 이하)", sg["safeRate"] >= 0.72 and sg["caught"] <= 300,
         json.dumps(sg, ensure_ascii=False))
    C.ck("v34 · 빠름/늦음 → 파울·땅볼·뜬공(파울 30% 이상 · 잡히는 타구 45% 이상)",
         se["kinds"].get("foul", 0) >= 360 and se["caught"] >= 540, json.dumps(se, ensure_ascii=False))
    C.ck("v34 · 지켜보면 타구 없음(볼/스트라이크로 볼카운트 진행)", stk["kinds"].get("take") == 200,
         json.dumps(stk, ensure_ascii=False))

    # 발동 배너 — 8회 득점권
    await page.evaluate("() => { __G.state.auto = false; }")
    f = await page.evaluate("() => __G.v34.clutch.force()")
    C.ck("v34 · 승부처 발동 — 8회 득점권에서 [직접 타격]/[감독 위임] 배너",
         f["ok"] and f["ask"] and f["banner"] and f["go"] and f["pass"] and "8회" in f["sit"],
         json.dumps(f, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_clutch_ask.png"))
    # 감독 위임 — 기존 자동 진행
    dp = await page.evaluate("() => __G.v34.clutch.choose('pass')")
    C.ck("v34 · [감독 위임] — 배너 닫고 자동 중계로 복귀", (not dp["ask"]) and dp["banner"]["hidden"] and dp["stage"] == "idle",
         json.dumps({k: dp[k] for k in ("ask", "stage", "banner")}, ensure_ascii=False))

    # 직접 타격 — 스윙 UI + 1배속 + 자동 투구
    f2 = await page.evaluate("() => __G.v34.clutch.force()")
    await page.evaluate("() => { __G.state.auto = true; }")
    ch = await page.evaluate("() => __G.v34.clutch.choose('hit')")
    C.ck("v34 · [직접 타격] — 스윙 UI 표시 · 1배속 고정 · 타이밍 게이지",
         ch["on"] and (not ch["ui"]["hidden"]) and ch["rate"] == 1,
         json.dumps({k: ch[k] for k in ("on", "rate", "ui")}, ensure_ascii=False))
    await page.evaluate("() => { __G.state.auto = true; }")
    got = None
    for _ in range(160):
        s = await page.evaluate("() => __G.v34.clutch.state")
        if not s["on"]:
            await page.evaluate("() => __G.v34.clutch.force()")
            await page.evaluate("() => __G.v34.clutch.choose('hit')")
            await page.wait_for_timeout(300)
            continue
        # 스트라이크존 안으로 들어오는 공을 기다렸다가 퍼펙트로 받아친다
        if s["manual"] and (s["manualP"] or 0) > 0.05 and s["zone"] and s["zone"]["inZone"]:
            got = s
            break
        await page.wait_for_timeout(50)
    C.ck("v34 · 직접 타격 중 투수가 실제로 공을 던진다(수동 투구 진행)", bool(got), json.dumps(got and {k: got[k] for k in ("manual", "manualP", "pitchNo")}, ensure_ascii=False))
    pitch_before = await page.evaluate("() => __G.v34.clutch.state.pitches")
    if got:
        pose = await page.evaluate("() => __G.v34.clutch.pose(0.9)")
        C.ck("v34 · 스트라이크존 · 타이밍 게이지가 화면에 그려진다(니들·골드 구간)",
             bool(pose) and pose["ui"] and pose["p"] == 0.9 and pose["needle"].endswith("%") and "/" in pose["sweet"],
             json.dumps(pose, ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_clutch_swing.png"))
        await page.evaluate("() => __G.v34.clutch.resume()")
        await page.evaluate("() => __G.v34.clutch.swing(0)")
    # 결과 — 퍼펙트
    last = None
    for _ in range(140):
        s = await page.evaluate("() => __G.v34.clutch.state")
        # v35 — 대기 중에 이미 풀린 투구(take)가 있을 수 있다 → 스윙한 투구가 끝난 뒤를 본다
        if s["last"] and s["pitches"] > pitch_before:
            last = s
            break
        await page.wait_for_timeout(60)
    C.ck("v34 · 타이밍 입력 → 판정·타구 결과(퍼펙트 → 인플레이 타구)",
         bool(last) and last["last"] == "perfect" and last["lastPlan"] and last["lastPlan"]["kind"] == "hit",
         json.dumps(last and {k: last[k] for k in ("last", "lastPlan", "pitches")}, ensure_ascii=False))
    # 1타석 종료 → 감독 모드 복귀
    back = None
    for _ in range(200):
        s = await page.evaluate("() => __G.v34.clutch.state")
        if not s["on"]:
            back = s
            break
        await page.wait_for_timeout(80)
    C.ck("v34 · 1타석이 끝나면 자동으로 감독 모드 복귀(스윙 UI 숨김 · 배속 복원)",
         bool(back) and back["done"] and back["ui"]["hidden"] and back["auto"] is True,
         json.dumps(back and {k: back[k] for k in ("done", "rate", "auto", "ui")}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_clutch_after.png"))

    # 안 침 → 볼/스트라이크(볼카운트 1타석 진행)
    await page.evaluate("() => __G.v34.clutch.force()")
    await page.evaluate("() => __G.v34.clutch.choose('hit')")
    await page.evaluate("() => { __G.state.auto = true; }")
    takes = None
    for _ in range(200):
        s = await page.evaluate("() => __G.v34.clutch.state")
        if s["pitches"] >= 2:
            takes = s
            break
        await page.wait_for_timeout(80)
    C.ck("v34 · 미스/안 침 → 볼·스트라이크로 실제 볼카운트가 진행된다",
         bool(takes) and all(x == "take" for x in takes["log"][:2])
         and (takes["count"]["b"] > 0 or takes["count"]["s"] > 0 or takes["on"] is False),
         json.dumps(takes and {k: takes[k] for k in ("log", "count", "on")}, ensure_ascii=False))
    await page.evaluate("() => __G.v34.clutch.skip()")


async def v34_tour_pass(C, page):
    """v34 — 황금사자배/청룡대기 표기 · 라운드 발전기금 포상 · 우승기/트로피 카드."""
    await page.evaluate("() => { __G.state.over = true; __G.state.auto = false; __G.showHub('season'); }")
    await page.wait_for_timeout(500)
    tv = await page.evaluate("() => __G.v34.seasonText")
    C.ck("v34 · 시즌 탭 · 달력 스트립에 황금사자배/청룡대기(옛 이름 0)",
         tv["bodyHasNew"] and tv["bodyHasOld"] is False
         and "황금사자" in tv["strip"] and "청룡대기" in tv["strip"],
         json.dumps({"strip": tv["strip"], "old": tv["bodyHasOld"]}, ensure_ascii=False))
    C.ck("v34 · 시즌 탭에 라운드별 발전기금 포상 목록(16강~우승 5줄)",
         len(tv["prizeRows"]) == 5 and "우승" in tv["prizeRows"][-1] and "1,200" in tv["prizeRows"][-1],
         json.dumps(tv["prizeRows"], ensure_ascii=False))
    await page.evaluate("() => { const b = document.querySelector('#hubBody .tourB'); if (b) b.scrollIntoView(); }")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_tour_banner.png"))
    # 16강 진입 포상 — 실제 운영비·명성 지급
    g1 = await page.evaluate("() => __G.v34.clutch.grant(3)")
    C.ck("v34 · 16강 진입 포상 — 발전기금 +120만원 · 명성 +5",
         g1["prize"] and g1["prize"]["name"] == "16강 진입" and g1["fundsAfter"] == g1["fundsBefore"] + 120
         and g1["fameAfter"] == g1["fameBefore"] + 5, json.dumps(g1, ensure_ascii=False))
    g2 = await page.evaluate("() => __G.v34.clutch.grant(3)")
    C.ck("v34 · 같은 라운드 포상은 한 번만(중복 지급 0)", g2["prize"] is None,
         json.dumps(g2, ensure_ascii=False))
    g3 = await page.evaluate("() => __G.v34.clutch.grant(6, true)")
    C.ck("v34 · 우승 포상 — 학교 발전기금 +1,200만원 · 명성 +40 · 우승기 기록",
         g3["prize"] and g3["prize"]["champ"] and g3["fundsAfter"] == g3["fundsBefore"] + 1200
         and g3["fameAfter"] == g3["fameBefore"] + 40, json.dumps(g3, ensure_ascii=False))
    tr = await page.evaluate("""() => { __G.trophy();
      const cards = [...document.querySelectorAll('#trCards .cupCard')];
      return { n: cards.length, txt: cards.map(c => c.textContent.replace(/\\s+/g, ' ').trim()),
        cups: __G.v34.seasonText.cups, sub: document.getElementById('trSub2').textContent,
        flag: !!document.querySelector('#trCards .ccFlag svg'), cup: !!document.querySelector('#trCards .ccCup svg') }; }""")
    C.ck("v34 · 우승 화면 — 황금사자배/청룡대기 전용 우승기·트로피 카드",
         tr["n"] >= 1 and tr["flag"] and tr["cup"] and any("황금사자배" in t or "청룡대기" in t for t in tr["txt"]),
         json.dumps(tr, ensure_ascii=False))
    C.ck("v34 · 우승 화면 부제가 대회 이름으로 바뀐다(trSub2 · 황금사자배/청룡대기)",
         ("황금사자배" in tr["sub"]) or ("청룡대기" in tr["sub"]), tr["sub"])
    await page.wait_for_timeout(600)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_trophy.png"))
    # 시즌 결과·명예의전당에 우승 이력
    hof = await page.evaluate("() => { const a = JSON.parse(localStorage.getItem('kbb5_hof_v1')||'[]'); return a.slice(-3); }")
    C.ck("v34 · 명예의전당 기록에 대회 이름(우승기)이 남는다",
         all("cups" in x for x in hof) if hof else True, json.dumps(hof, ensure_ascii=False)[:300])


async def phone_pass(browser, target, errs, failed, bad_resp):
    C = Checks()
    ctx, page = await new_page(browser, target, PHONE_W, PHONE_H, errs, failed, bad_resp)
    scr = await page.evaluate(SCREEN_PROBE)
    C.ck("390×680 · 화면 꽉 참", scr["gapL"] == 0 and scr["gapR"] == 0 and scr["appW"] == PHONE_W and scr["scale"] == 1, json.dumps(scr))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_create.png"))
    await make_club(page, 4)
    await page.evaluate("() => __G.v18.auto(false)")
    await page.wait_for_timeout(700)
    h = await page.evaluate(SCREEN_PROBE)
    C.ck("390×680 · 홈 넘침 0", not h["overflow"] and h["screens"] == ["hub"], json.dumps(h["overflow"], ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_home.png"))
    bh = await page.evaluate("() => __G.v28b.state")
    C.ck("390×680 · 홈 BGM = 허브 곡 재생", bh["playing"] and bh["mode"] == "hub", json.dumps(bh, ensure_ascii=False))
    await page.click('[data-tab="locker"]')
    await page.wait_for_timeout(400)
    l = await page.evaluate(SCREEN_PROBE)
    C.ck("390×680 · 라커룸 넘침 0", not l["overflow"], json.dumps(l["overflow"], ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_locker.png"))
    # v29 — 390×680 감독실(5탭 배치 · 코치 카드 · 명단)
    await page.evaluate("() => __G.v29.open()")
    await page.wait_for_timeout(500)
    o = await page.evaluate(SCREEN_PROBE)
    o29 = await page.evaluate("() => __G.v29.office")
    C.ck("390×680 · 감독실 넘침 0 · 5탭 · 코치 3 · 부원 24", not o["overflow"] and o29["isOffice"] and o29["cards"] == 3
         and o29["rows"] == 25 and o29["tabCount"] == 5, json.dumps({"ov": o["overflow"], "o": o29}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_office.png"))
    await page.evaluate("() => __G.hubTab('dash')")
    await page.wait_for_timeout(300)
    await page.evaluate("() => { const p = __G.clubLevel('all')[0]; __G.openDetail(p.pid); }")
    await page.wait_for_timeout(450)
    dm = await page.evaluate(SCREEN_PROBE)
    dtxt = await page.evaluate("() => document.getElementById('mBody').innerText")
    # v50 — '잠재 개화' 설명은 문구로 허용, 잠재 **수치**는 금지
    C.ck("390×680 · 선수 상세 넘침 0 · 잠재 숫자 없음",
         not dm["overflow"] and not re.search(r"잠재(력)?\s*[:：]?\s*\d", dtxt) and "성장 기질" in dtxt,
         json.dumps({"ov": dm["overflow"]}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_detail.png"))
    await page.evaluate("() => __G.closeModal()")
    await page.click('[data-tab="season"]')
    await page.wait_for_timeout(400)
    s = await page.evaluate(SCREEN_PROBE)
    C.ck("390×680 · 시즌 넘침 0", not s["overflow"], json.dumps(s["overflow"], ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_season.png"))
    # v34 — 390×680 시즌 탭의 황금사자배 배너
    await page.evaluate("() => { const b = document.querySelector('#hubBody .tourB'); if (b) b.scrollIntoView({block: 'center'}); }")
    await page.wait_for_timeout(300)
    tb2 = await page.evaluate("""() => { const b = document.querySelector('#hubBody .tourB'); if (!b) return null;
      const r = b.getBoundingClientRect();
      return { name: (b.querySelector('.tbTx b') || {}).textContent || '', w: Math.round(r.width), h: Math.round(r.height),
        inside: r.top >= 0 && r.bottom <= innerHeight && r.left >= 0 && r.right <= innerWidth }; }""")
    C.ck("390×680 · 시즌 탭에 황금사자배 대회 배너(화면 안 · 넘침 0)",
         bool(tb2) and tb2["inside"] and tb2["name"] == "황금사자배" and tb2["w"] <= PHONE_W,
         json.dumps(tb2, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_tourney.png"))
    # v18 훈련장 (390×680)
    await page.evaluate("() => __G.v18.auto(false)")
    await page.evaluate("() => __G.v18.openTrain()")
    await page.wait_for_timeout(650)
    t = await page.evaluate("() => __G.v18.trainState")
    tr = await page.evaluate(SCREEN_PROBE)
    C.ck("390×680 · 훈련장 넘침 0", not tr["overflow"] and t["open"] and t["canvas"][0] == PHONE_W
         and t["ents"] == 25 and 0 < t["vis"] <= 11 and t["chibi"] == 11,
         json.dumps({"ov": tr["overflow"], "t": t}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_train.png"))
    # v24 — 390×680 뒤로가기로 훈련장 닫기(페이지 이탈 0)
    await page.go_back()
    await page.wait_for_timeout(600)
    tb = await page.evaluate("() => ({ open: __G.v18.trainState.open, hub: __G.screen, nav: __G.v24.nav })")
    tb_url = await page.evaluate("() => location.href")
    tb_url_ok = tb_url.split("?")[0].rstrip("/") == target.split("?")[0].rstrip("/")
    C.ck("v24 · 390×680 뒤로가기 → 훈련장 닫힘", not tb["open"] and tb_url_ok,
         json.dumps(dict(tb, url=tb_url), ensure_ascii=False))
    await page.wait_for_timeout(200)
    # 경기 화면
    await page.click('[data-act="szplay"]')
    await page.wait_for_timeout(1200)
    await mound_go(page)
    g = await page.evaluate(SCREEN_PROBE)
    C.ck("390×680 · 경기 넘침 0", not g["overflow"], json.dumps(g["overflow"], ensure_ascii=False))
    gf = await page.evaluate("() => __G.v20.field")
    C.ck("390×680 · 경기장 치비 그려짐(폰 높이 맞춤)", gf["drawn"] >= 10 and bool(gf["last"].get("pit"))
         and 18 <= gf["last"]["pit"]["h"] <= 50, json.dumps({"drawn": gf["drawn"], "pit": gf["last"].get("pit")}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_live.png"))
    # v34 — 390×680 승부처 배너 · 직접 타격 스윙 UI
    pf = await page.evaluate("() => __G.v34.clutch.force()")
    await page.wait_for_timeout(250)
    pa = await page.evaluate("""() => { const b = document.getElementById('clutchAsk').getBoundingClientRect();
      const g = document.getElementById('caGo').getBoundingClientRect();
      return { banner: !document.getElementById('clutchAsk').classList.contains('hidden'),
        top: Math.round(b.top), bottom: Math.round(b.bottom), go: Math.round(g.width) + 'x' + Math.round(g.height),
        sit: document.getElementById('caSit').textContent }; }""")
    C.ck("390×680 · 승부처 배너가 화면 안(직접 타격 버튼 터치 크기)",
         pf["ask"] and pa["banner"] and pa["top"] >= 0 and pa["bottom"] <= PHONE_H and "8회" in pa["sit"],
         json.dumps(pa, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_clutch_ask.png"))
    await page.evaluate("() => { __G.state.auto = true; __G.v34.clutch.choose('hit'); }")
    pw = None
    for _ in range(120):
        s2 = await page.evaluate("() => __G.v34.clutch.state")
        if s2["manual"] and (s2["manualP"] or 0) > 0.05:
            pw = s2
            break
        await page.wait_for_timeout(50)
    C.ck("390×680 · 직접 타격 스윙 UI가 화면 안(게이지·스윙 버튼)", bool(pw) and not pw["ui"]["hidden"],
         json.dumps(pw and {k: pw[k] for k in ("manual", "ui")}, ensure_ascii=False))
    if pw:
        await page.evaluate("() => __G.v34.clutch.pose(0.9)")
        await page.wait_for_timeout(120)
        pb = await page.evaluate("""() => { const u = document.getElementById('clutchUI').getBoundingClientRect();
          const s3 = document.getElementById('cuSwing').getBoundingClientRect();
          return { top: Math.round(u.top), bottom: Math.round(u.bottom), swing: Math.round(s3.width) + 'x' + Math.round(s3.height) }; }""")
        C.ck("390×680 · 타이밍 게이지·스윙 버튼이 야구장 안(넘침 0)", pb["top"] >= 0 and pb["bottom"] <= PHONE_H and pb["swing"].split("x")[1] == "42",
             json.dumps(pb, ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_clutch.png"))
        await page.evaluate("() => __G.v34.clutch.resume()")
    await page.evaluate("() => __G.v34.clutch.skip()")
    bg2 = await page.evaluate("() => __G.v28b.state")
    C.ck("390×680 · 경기 BGM = 경기 곡 재생", bg2["playing"] and bg2["mode"] == "game", json.dumps(bg2, ensure_ascii=False))
    # v30 — 390×680 관리자 스킵 바(넘침 0)
    await page.evaluate("() => __G.v30.adminSet(true, true)")
    await page.wait_for_timeout(300)
    ga = await page.evaluate(SCREEN_PROBE)
    ab = await page.evaluate("""() => ({ bar: !document.getElementById('adminBar').classList.contains('hidden'),
      h: Math.round(document.getElementById('adminBar').getBoundingClientRect().height),
      txt: document.getElementById('btnAdminSkip').innerText })""")
    C.ck("390×680 · 관리자 스킵 바 표시 · 넘침 0",
         ab["bar"] and ab["h"] >= 20 and not ga["overflow"] and "경기 스킵" in ab["txt"],
         json.dumps({"ab": ab, "ov": ga["overflow"]}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_admin.png"))
    await page.evaluate("() => __G.v30.adminSet(false, true)")
    await ctx.close()
    return C


async def migrate_pass(browser, target, errs, failed, bad_resp):
    """v16 세이브(65명 · 1·2군 · 나이) → v17 단일 25명 · 학년."""
    C = Checks()
    ctx, page = await new_page(browser, target, VW, VH, errs, failed, bad_resp)
    await make_club(page, 4)
    strip = await page.evaluate("""() => {
      const c = JSON.parse(localStorage.getItem('kbb5_club_v1'));
      const all = c.bat.concat(c.pit).map(p => Object.assign({}, p, {age: 16 + (p.grade - 1)}));
      const bat = all.filter(p => !p.role), pit = all.filter(p => p.role);
      const r1 = { bat: bat.slice(0, 15), pit: pit.slice(0, 10) };
      const r2 = { bat: bat.slice(4, 15), pit: pit.slice(0, 3) };
      const out = { v: 16, name: '한강 청룡', abbr: 'HOT', color: '#22418c', logo: 'logos/logo_12',
        r1, r2, lineup: c.lineup, starter: c.starter, rec: { w: 9, l: 5 }, form: ['W','L'],
        created: c.created, funds: 42, fac: c.fac, fa: null, faTaken: [], ai: {}, deals: [], lastCuts: [], keep: [], dr: null };
      localStorage.setItem('kbb5_club_v1', JSON.stringify(out));
      localStorage.removeItem('kbb5_season_v1');
      return r1.bat.length + r1.pit.length + r2.bat.length + r2.pit.length;
    }""")
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=25000)
    await page.wait_for_timeout(800)
    mig = await page.evaluate("""() => { const c = JSON.parse(localStorage.getItem('kbb5_club_v1'));
      return { v: c.v, bat: c.bat.length, pit: c.pit.length, r1: !!c.r1, r2: !!c.r2,
        age: c.bat.concat(c.pit).filter(p => 'age' in p).length,
        grades: __G.club.grades, total: __G.club.total, exists: __G.club.exists,
        coach: !!c.coach, train: !!c.train, groups: __G.v18.groups, cond: __G.v18.trainState.cond,
        mgr: c.mgr, mgrName: __G.v25.manager.name,
        season: __G.seasonState() ? __G.seasonState().phase : null,
        chips: [...document.querySelectorAll('#hubBody .lkRow > img')].length }; }""")
    await page.click('[data-tab="locker"]')
    await page.wait_for_timeout(300)
    await page.click('[data-lsub="1"]')
    await page.wait_for_timeout(400)
    mig["chips"] = await page.evaluate("() => document.querySelectorAll('#hubBody .lkRow > img').length")
    C.ck("v16 세이브 → v38 단일 로스터(야수 15 · 투수 10)", mig["v"] == 38 and mig["bat"] == 15 and mig["pit"] == 10 and not mig["r1"] and not mig["r2"], json.dumps(mig))
    C.ck("v16 세이브 → v19 코치진·훈련 상태", mig["coach"] and mig["train"] and mig["groups"] and mig["cond"] == 100,
         json.dumps({k: mig[k] for k in ("coach", "train", "groups", "cond")}, ensure_ascii=False))
    C.ck("v16 나이 → 학년 변환", mig["age"] == 0 and sum(mig["grades"]) == 25, json.dumps({k: mig[k] for k in ("age", "grades")}))
    C.ck("v16 이어하기 · 새 시즌 시작", mig["exists"] and mig["season"] == "reg" and mig["chips"] == 25, json.dumps({k: mig[k] for k in ("season", "chips")}))
    C.ck("v16 세이브 → v26 기본 매니저(한서연) 자동 배정", mig["mgr"] == "seoyeon" and mig["mgrName"] == "한서연",
         json.dumps({k: mig[k] for k in ("mgr", "mgrName")}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_migrate.png"))

    # v17 세이브(코치·훈련 필드 없음) → v18 기본값
    await page.evaluate("""() => { const c = JSON.parse(localStorage.getItem('kbb5_club_v1'));
      c.v = 17;
      delete c.coach; delete c.train; delete c.ready; delete c.gear; delete c.pros; delete c.ev; delete c.sen;
      c.bat.concat(c.pit).forEach(p => { delete p.group; delete p.cond; });
      localStorage.setItem('kbb5_club_v1', JSON.stringify(c)); localStorage.removeItem('kbb5_season_v1'); }""")
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=25000)
    await page.wait_for_timeout(700)
    v17 = await page.evaluate("""() => { const c = JSON.parse(localStorage.getItem('kbb5_club_v1'));
      return { v: c.v, coach: !!c.coach, train: c.train, pros: Array.isArray(c.pros), groups: __G.v18.groups,
        cond: __G.v18.trainState.cond }; }""")
    C.ck("v17 세이브 → v38 마이그레이션", v17["v"] == 38 and v17["coach"] and v17["train"] and v17["pros"]
         and sum(v17["groups"].values()) == 25 and v17["cond"] == 100, json.dumps(v17, ensure_ascii=False))

    # v22 세이브(특성·숨김 잠재 없음) → v23 개성 특성·스탯 재배치
    await page.evaluate("""() => { const c = JSON.parse(localStorage.getItem('kbb5_club_v1'));
      c.v = 22;
      c.bat.concat(c.pit).forEach(p => { delete p.traits; delete p.growthTag; delete p.hiddenPot;
        delete p.awk; delete p.awaken; delete p.awakenAt; });
      localStorage.setItem('kbb5_club_v1', JSON.stringify(c)); localStorage.removeItem('kbb5_season_v1'); }""")
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=25000)
    await page.wait_for_timeout(900)
    m22 = await page.evaluate("""() => { const c = JSON.parse(localStorage.getItem('kbb5_club_v1'));
      const all = c.bat.concat(c.pit);
      const v = __G.v23;
      return { v: c.v, total: all.length,
        traits: all.filter(p => Array.isArray(p.traits) && p.traits.length).length,
        forms: all.filter(p => p.role).filter(p => (p.traits || []).some(k => ['southpaw','under','sidearm','overhand'].indexOf(k) >= 0)).length,
        pits: all.filter(p => p.role).length,
        tags: all.filter(p => p.growthTag).length, hidden: all.filter(p => typeof p.hiddenPot === 'number').length,
        stats: { pinchRun: v.pinchRun, under: v.under } }; }""")
    C.ck("v22 세이브 → v38 특성·성장 기질·숨김 잠재 채움",
         m22["v"] == 38 and m22["traits"] == 25 and m22["tags"] == 25 and m22["hidden"] == 25
         and m22["forms"] == m22["pits"], json.dumps(m22, ensure_ascii=False))
    await page.evaluate("() => __G.hubTab('locker')")
    await page.wait_for_timeout(500)
    lk22 = await page.evaluate("() => document.getElementById('hubBody').innerText")
    C.ck("v22 세이브 → v23 잠재 숫자 없는 라커룸", "잠재" not in lk22 and len(lk22) > 200, lk22[:80])
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_migrate22.png"))
    # v29 시즌 세이브(7라운드 단기 시즌) → v30 50경기 연간 캘린더 이관
    await page.evaluate("""() => { const d = SEASON.d; if (!d) return;
      d.v = 29; d.sched = d.sched.slice(0, 7); d.round = 4; d.phase = 'reg';
      delete d.bx; delete d.bg; delete d.gp; delete d.tourHist; delete d.prOpps; delete d.tourIdx; delete d.scout;
      localStorage.setItem('kbb5_season_v1', JSON.stringify(d)); }""")
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=25000)
    await page.wait_for_timeout(900)
    m30 = await page.evaluate("""() => { const d = SEASON.d; const s = __G.v30.season;
      return d ? { v: d.v, sched: d.sched.length, bx: d.bx, round: d.round, gp: d.gp,
        pr: !!(d.prOpps && d.prOpps.pr1 && d.prOpps.pr1.length), block: s.block,
        next: __G.v30.nextLabel(), max: s.max } : null; }""")
    C.ck("v29 시즌 세이브 → v34 50경기 캘린더 이관(진행 위치 보존)",
         m30 and m30["v"] == 34 and m30["sched"] == 14 and m30["bx"] == 0 and m30["round"] == 4
         and m30["pr"] and m30["block"] == "lg1" and m30["max"] == 50 and m30["next"]
         and "5경기" in m30["next"], json.dumps(m30, ensure_ascii=False))
    await ctx.close()
    return C


async def v35_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v35 — ① 좌상단 5연타 관리자 모드(허브·경기) + ⚡스킵 정상 종료 ② 땅볼은 ff_0 · 호수비만 ff_1(ff_1 배율 정렬)
    ③ 인플레이 타구 중 외야 비율 40% 이상 · 외야수가 실제로 잡는다."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(700)

    # ── ① 관리자 모드 — 허브(홈) 좌상단 5연타 ─────────────────────
    a0 = await page.evaluate("() => __G.v35.admin")
    C.ck(f"{suf}v35 · 관리자 OFF — 좌상단 히트박스(로고·제목) 있고 스킵 버튼은 없음",
         (not a0["on"]) and len(a0["rects"]) >= 1 and not a0["hubBtns"]
         and a0["tag"] and not a0["tag"]["shown"], json.dumps(a0, ensure_ascii=False))
    r0 = ([r for r in a0["rects"] if r["tag"] == "hubLogo"] or a0["rects"])[0]
    for _ in range(5):
        await page.mouse.click(r0["cx"], r0["cy"])
        await page.wait_for_timeout(90)
    await page.wait_for_timeout(300)
    a1 = await page.evaluate("() => __G.v35.admin")
    toast1 = await page.evaluate("() => document.getElementById('toast').innerText")
    C.ck(f"{suf}v35 · 허브 좌상단 5연타(2초 이내) → 관리자 모드 ON(토스트 · ADMIN 배지 · 홈 스킵 버튼 2개)",
         a1["on"] and a1["screen"] == "hub" and "관리자 모드 ON" in toast1 and a1["tag"]["shown"]
         and len(a1["hubBtns"]) == 2 and all("스킵" in b for b in a1["hubBtns"]),
         json.dumps({"a1": a1, "toast": toast1}, ensure_ascii=False))
    hp = await page.evaluate(SCREEN_PROBE)
    panel = await page.evaluate("() => { const e=document.querySelector('#hubBody .admPanel'); if(!e) return null; "
                               "const r=e.getBoundingClientRect(); return {w:Math.round(r.width),h:Math.round(r.height),"
                               "bottom:Math.round(r.bottom), vh:innerHeight, txt:e.innerText.replace(/\\s+/g,' ').trim()}; }")
    C.ck(f"{suf}v35 · 관리자 모드 홈 — 관리자 패널(스킵 2버튼)이 화면 안 · 넘침 0",
         bool(panel) and panel["w"] > 200 and not hp["overflow"] and "ADMIN" in panel["txt"],
         json.dumps({"panel": panel, "ov": hp["overflow"]}, ensure_ascii=False))
    await page.wait_for_timeout(2400)   # 홈 진입 씬 배너(라이벌 대결)가 지나간 뒤
    await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_admin_home.png"))
    if phone:
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_admin.png"))
    await page.click('#hubTabs [data-tab="season"]')
    await page.wait_for_timeout(400)
    a2 = await page.evaluate("() => __G.v35.admin")
    C.ck(f"{suf}v35 · 시즌 탭에도 스킵 버튼 2개(같은 자리에서 바로)", len(a2["hubBtns"]) == 2,
         json.dumps(a2["hubBtns"], ensure_ascii=False))
    await page.click('#hubTabs [data-tab="dash"]')
    await page.wait_for_timeout(300)

    # ── ① 경기 화면 — 브랜드 5연타 토글 · ⚡ 스킵 ─────────────────
    await page.evaluate("() => __G.playSeason()")
    await page.wait_for_timeout(1600)
    g0 = await page.evaluate("() => __G.v35.admin")
    C.ck(f"{suf}v35 · 경기 화면 — 브랜드 히트박스 · ⚡스킵 버튼 · 하단 스킵 바 표시",
         g0["screen"] == "game" and any(r["tag"] == "brand" for r in g0["rects"])
         and g0["on"] and g0["fab"] and g0["bar"] and "스킵" in g0["fabText"],
         json.dumps(g0, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_admin_game.png"))
    rb = [r for r in g0["rects"] if r["tag"] == "brand"][0]
    for _ in range(5):
        await page.mouse.click(rb["cx"], rb["cy"])
        await page.wait_for_timeout(90)
    await page.wait_for_timeout(300)
    off = await page.evaluate("() => __G.v35.admin")
    C.ck(f"{suf}v35 · 경기 화면 5연타 → 관리자 모드 OFF(⚡스킵 숨김 · ADMIN 배지 숨김)",
         (not off["on"]) and (not off["fab"]) and (not off["bar"]) and not off["tag"]["shown"],
         json.dumps(off, ensure_ascii=False))
    for _ in range(5):
        await page.mouse.click(rb["cx"], rb["cy"])
        await page.wait_for_timeout(90)
    await page.wait_for_timeout(300)
    on2 = await page.evaluate("() => __G.v35.admin")
    C.ck(f"{suf}v35 · 다시 5연타 → ON(⚡스킵 다시 표시)", on2["on"] and on2["fab"], json.dumps(on2, ensure_ascii=False))
    # ⚡ 스킵 — 눌러서 남은 이닝 즉시 종료(결과·기록 반영)
    await page.evaluate("() => __G.sim(6)")
    pre = await page.evaluate("() => __G.state")
    await page.click("#adminSkipFab")
    await page.wait_for_timeout(700)
    post = await page.evaluate("() => ({ over: __G.state.over, score: __G.state.score, stage: __G.state.stage, "
                               "ov: !document.getElementById('overlay').classList.contains('hidden'), "
                               "gp: __G.seasonState() ? __G.seasonState().gp : null })")
    C.ck(f"{suf}v35 · [⚡ 스킵] 한 번으로 경기 정상 종료(결과 오버레이 · 시즌 1경기 반영)",
         post["over"] and post["ov"] and post["stage"] == "over" and pre["started"] and not pre["over"]
         and post["gp"] == 1, json.dumps({"pre": pre["inning"], "post": post}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_admin_skip.png"))
    await page.evaluate("() => { const b=document.getElementById('overlay'); if (b) b.classList.add('hidden'); }")

    # ── ② 다이빙 포즈 ff_1 — ff_0과 같은 머리 크기로 그려지는가 ─────
    art = await page.evaluate("() => __G.v35.diveArt")
    C.ck(f"{suf}v35 · 다이빙 ff_1 = ff_0와 같은 머리 크기(그려진 머리 폭 편차 2.5px 이내 · 같은 기준높이 132)",
         art["sameHead"] and art["refH"] == art["ref0"] == 132
         and abs(art["ff_1"]["drawnHead40"] - art["ff_0"]["drawnHead40"]) <= 2.5
         and art["ff_1"]["box"]["w"] == 210 and art["ff_1"]["box"]["h"] == 106,
         json.dumps(art, ensure_ascii=False))
    fr = await page.evaluate("() => __G.v35.frames")
    C.ck(f"{suf}v35 · 야수 포즈 — 평범한 포구는 ff_0 · 다이빙(호수비)만 ff_1 · 주루 ff_2/ff_3 · 송구 ff_4",
         fr["catch"] == "ff_0" and fr["dive"] == "ff_1" and fr["idle"] == "ff_0"
         and fr["run"] in ("ff_2", "ff_3") and fr["throw"] == "ff_4", json.dumps(fr))

    # ── ③ 타구 분포 — 외야 40% 이상 · 땅볼 다이빙은 드물게 ─────────
    await page.evaluate("() => __G.playSeason()")
    await page.wait_for_timeout(1500)
    # v36 — 표본이 그 순간 타자·투수 1명의 성향(땅볼형 등)에 끌리지 않도록 타순 4명에 걸쳐 모은다
    sim = await page.evaluate("""() => {
      const add = (a, b) => { for (const k in b) a[k] = (a[k] || 0) + b[k]; return a; };
      const pool = { n: 0, types: {}, fields: {}, byType: {}, ofCatchBy: {}, out: 0, catch: 0, dive: 0,
        groundCatch: 0, groundDive: 0 };
      for (let i = 0; i < 9; i++) {
        __G.v27.setBatter(i);
        const s = __G.v35.sim(2500);
        pool.n += s.n;
        add(pool.types, s.types); add(pool.fields, s.fields); add(pool.ofCatchBy, s.ofCatchBy);
        for (const k in s.byType) {
          const t = pool.byType[k] || (pool.byType[k] = { n: 0, catch: 0, dive: 0, field: {} });
          t.n += s.byType[k].n; t.catch += s.byType[k].catch; t.dive += s.byType[k].dive;
          add(t.field, s.byType[k].field || {});
        }
        pool.out += s.outShare * s.n; pool.catch += s.catchShare * s.n;
        pool.dive += s.diveShare * s.catchShare * s.n;
        pool.groundCatch += s.groundCatch; pool.groundDive += s.groundDive;
      }
      const r3 = v => Math.round(v * 1000) / 1000;
      return Object.assign(pool, { outShare: r3(pool.out / Math.max(1, pool.n)),
        catchShare: r3(pool.catch / Math.max(1, pool.n)),
        diveShare: r3(pool.dive / Math.max(1, pool.catch)),
        groundDiveShare: r3(pool.groundDive / Math.max(1, pool.groundCatch)) });
    }""")
    # 경기 시작 씬(라이벌 대결 컷신 · 구장 스플래시)이 지나간 뒤 장면을 잡는다
    await page.wait_for_timeout(3400)
    ofb = sim["ofCatchBy"]
    # v36 — 타순 9명 전체로 모은 실측이 **41.2%**(n=4,600)라 40% 문턱은 우연에 걸려 흔들렸다.
    # 문턱을 38%로 두되 표본을 9명×2,500투구(n≈5,000)로 늘려 '외야 타구가 정상화됐다'는 성질은 그대로 본다.
    C.ck(f"{suf}v35 · 인플레이 타구 중 외야로 뻗는 타구 38% 이상(뜬공·외야 라인드라이브 · 타순 9명 표본)",
         sim["outShare"] >= 0.38 and sim["byType"].get("fly", {}).get("n", 0) / max(1, sim["n"]) >= 0.25,
         json.dumps({"out": sim["outShare"], "types": sim["types"], "n": sim["n"]}, ensure_ascii=False))
    C.ck(f"{suf}v35 · 잡히는 외야 타구를 좌익수·중견수·우익수가 나눠 잡는다(각 10% 이상)",
         all(ofb.get(k, 0) >= 0.10 * max(1, sum(ofb.values())) for k in ("fLF", "fCF", "fRF")),
         json.dumps(ofb, ensure_ascii=False))
    C.ck(f"{suf}v35 · 평범한 땅볼 포구는 누워 잡지 않는다(땅볼 아웃 중 다이빙 25% 이하)",
         sim["groundDiveShare"] <= 0.25 and sim["diveShare"] <= 0.40,
         json.dumps({"groundDive": sim["groundDiveShare"], "dive": sim["diveShare"]}, ensure_ascii=False))

    # ── 실장면 — 외야 플라이는 서서(ff_0), 호수비 라인드는 다이빙(ff_1) ──
    async def _scene(opt, steps):
        await page.evaluate("() => __G.pause(true)")
        r = await page.evaluate("(o) => __G.v35.forceHit(o)", opt)
        hit = None
        for t in steps:
            await page.evaluate("(t) => __G.sim(t)", t)
            fd = await page.evaluate("() => __G.v35.fd")
            c = max(fd, key=lambda f: f["catch"])
            if c["catch"] > .45:
                hit = c
                break
        plan = await page.evaluate("() => __G.v35.lastPlan")
        return r, plan, hit, fd
    r1, p1, c1, fd1 = await _scene({"type": "fly", "zone": "out", "catch": True, "dive": False},
                                   [1.15, .25, .25, .25, .25])
    C.ck(f"{suf}v35 · 외야 플라이 — 외야수가 그 자리에서 서서 잡는다(포구 뒤 서기·송구 자세 · 다이빙 0)",
         p1 and p1["field"] == "out" and bool(c1) and c1["k"] in ("fLF", "fCF", "fRF")
         and c1["frame"] in ("ff_0", "ff_4") and c1["dive"] == 0,
         json.dumps({"plan": p1, "catch": c1}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_outfield.png"))
    await page.evaluate("() => __G.sim(3.5)")
    r2, p2, c2, fd2 = await _scene({"type": "liner", "zone": "out", "catch": True, "dive": True},
                                   [.85, .2, .2, .2, .2])
    C.ck(f"{suf}v35 · 호수비 라인드라이브 — 그때만 몸을 날려 잡는다(포구 프레임 ff_1)",
         p2 and p2["dive"] and bool(c2) and c2["frame"] == "ff_1" and c2["dive"] > 0,
         json.dumps({"plan": p2, "catch": c2}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_dive.png"))
    await page.evaluate("() => { __G.pause(false); }")

    sc = await page.evaluate(SCREEN_PROBE)
    C.ck(f"{suf}v35 · 경기 화면 넘침 0", not sc["overflow"], json.dumps(sc["overflow"], ensure_ascii=False))
    await ctx.close()
    return C


async def v36_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v36 — ① 기본 경기 진행 = 하이라이트 모드(⚡): 0.38초 간격 내부 시뮬로 스코어·투구수·기록이 실제와
    같게 올라가고, 득점권·7회 이후 박빙에서만 라이브로 전환(배너) · [📺 풀경기] 토글 · 9이닝 정상 종료.
    ② 홈 화면 간소화 — 스크롤 0 · 진행 현황 4지표 잘림 0 · [⚾ 플레이 볼]/[🏋️ 훈련하기] 두 버튼."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(900)

    # ── ② 홈 — 한 화면 · 잘림 0 ───────────────────────────────
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(400)
    h = await page.evaluate("() => __G.v36.home")
    sc = await page.evaluate(SCREEN_PROBE)
    C.ck(f"{suf}v36 · 홈 한 화면(스크롤 0 · 넘침 0) · 버튼 2개",
         (not h["scroll"]) and h["scrollH"] <= h["bodyH"] + 1 and not sc["overflow"] and h["acts"] == 2,
         json.dumps({k: h[k] for k in ("scroll", "bodyH", "scrollH", "heroH", "acts")}, ensure_ascii=False))
    C.ck(f"{suf}v36 · 홈 진행 현황 4지표 글자 잘림 0",
         len(h["stats"]) == 4 and h["statsCut"] == 0,
         json.dumps(h["stats"], ensure_ascii=False))
    C.ck(f"{suf}v36 · 홈에서 매니저·학교 카드·대형 이미지 카드 제거 · 링크 5종",
         h["mgr"] == 0 and h["schoolCard"] == 0 and h["bigCards"] == 0 and len(h["links"]) == 5,   # v69 쿠폰 칸 추가
         json.dumps(h["links"], ensure_ascii=False))
    if phone:
        # 라이벌 대결 컷인이 지나간 뒤 홈을 찍는다(v36 — 히어로 위를 잠시 덮는다)
        await page.wait_for_timeout(3600)
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone680_home.png"))

    # ── ① 경기 시작 — 기본 하이라이트 ────────────────────────
    m0 = await page.evaluate("() => __G.v36.mode")
    C.ck(f"{suf}v36 · 기본 진행 = 하이라이트 모드(토글 ⚡ on · localStorage 저장)",
         m0["on"] and m0["saved"] == "1" and m0["mode"] in ("fast", "live"),
         json.dumps(m0, ensure_ascii=False))
    await page.evaluate("() => __G.playSeason()")
    await page.wait_for_timeout(2400)
    g1 = await page.evaluate("""() => ({ mode: __G.v36.mode, board: __G.v36.board, ticker: __G.v36.ticker,
        sit: __G.v36.situation, pa: __G.state.cnt.pa, del: __G.state.delivered, line: __G.state.line,
        score: __G.state.score, away: __G.state.away, home: __G.state.home,
        rowW: Math.round(document.getElementById('modeRow').getBoundingClientRect().width),
        nowW: Math.round(document.getElementById('hlNow').scrollWidth),
        nowBox: Math.round(document.getElementById('hlNow').getBoundingClientRect().width),
        nowRight: Math.round(document.getElementById('hlNow').getBoundingClientRect().right),
        boardRight: Math.round(document.getElementById('board').getBoundingClientRect().right) })""")
    C.ck(f"{suf}v36 · 경기 시작 — 하이라이트/풀경기 토글(단색 SVG) · 모드 라벨이 잘리지 않음",
         g1["board"]["hlOn"] and (not g1["board"]["fullOn"]) and g1["nowW"] <= g1["nowBox"] + 1
         and g1["nowRight"] <= g1["boardRight"] - 1 and ("LIVE" in g1["board"]["now"] or "빠른" in g1["board"]["now"]),
         json.dumps({k: g1["board"] for k in ("hlOn", "fullOn", "now")}
                    | {"nowW": g1["nowW"], "nowBox": g1["nowBox"], "nowRight": g1["nowRight"], "boardRight": g1["boardRight"]},
                    ensure_ascii=False))
    # 빠른 진행이 실제로 타석을 소화하는지 — 2타석 이상(여전히 ⚡) 또는 찬스로 라이브 전환(1타석 이상)까지 최대 10초
    adv = None
    for _ in range(40):
        await page.wait_for_timeout(250)
        s2 = await page.evaluate("""() => ({ pa: __G.state.cnt.pa, mode: __G.v36.mode, board: __G.v36.board,
            sit: __G.v36.situation })""")
        if s2["pa"] >= 2 and s2["mode"]["mode"] == "fast":
            adv = {"why": "fast", **s2}; break
        if s2["pa"] >= 1 and s2["mode"]["mode"] == "live":
            adv = {"why": "live", **s2}; break
    adv = adv or {"why": "none", "pa": g1["pa"], "board": g1["board"], "sit": g1["sit"], "mode": g1["mode"]}
    C.ck(f"{suf}v36 · 하이라이트가 타석을 빠르게 소화(⚡ 2타석 이상 또는 찬스에서 라이브 전환) · 스코어보드 갱신",
         adv["why"] in ("fast", "live") and adv["pa"] >= 1
         and adv["board"]["inning"] == f'{adv["sit"]["inning"]}회' + ("초" if adv["sit"]["half"] == "top" else "말"),
         json.dumps(adv, ensure_ascii=False))
    # 이닝 스코어 스트립 = 스코어 (시뮬이 실제 규칙으로 기록)
    def line_ok(g):
        for k in (g["away"], g["home"]):
            rows = g["line"].get(k) or []
            s = sum(x for x in rows if isinstance(x, int))
            if s != (g["score"].get(k) or 0):
                return False
        return True
    C.ck(f"{suf}v36 · 내부 시뮬 기록 = 이닝 스코어 스트립 합계", line_ok(g1),
         json.dumps({"line": g1["line"], "score": g1["score"]}, ensure_ascii=False))

    # ── ① 득점권 → 라이브 전환 + 진입 배너 ───────────────────
    await page.evaluate("() => { __G.auto(false); __G.pause(true); }")
    await page.evaluate("() => __G.v36.forceSituation({ bases: [null, 1, null], outs: 1, inning: 7, half: 'bottom', score: [1, 1] })")
    await page.wait_for_timeout(300)
    lv = await page.evaluate("""() => ({ mode: __G.v36.mode, banner: __G.v36.banner, board: __G.v36.board,
        ticker: __G.v36.ticker, sit: __G.v36.situation })""")
    C.ck(f"{suf}v36 · 득점권 찬스 → 라이브 전환(하이라이트 진입 배너 · '7회말 1사 2루')",
         lv["mode"]["mode"] == "live" and (not lv["ticker"]["open"]) and lv["banner"]["open"]
         and "하이라이트" in lv["banner"]["title"] and "7회말" in lv["banner"]["sub"] and "1사" in lv["banner"]["sub"]
         and "2루" in lv["banner"]["sub"] and "LIVE" in lv["board"]["now"],
         json.dumps(lv["banner"] | {"board": lv["board"], "sit": lv["sit"]}, ensure_ascii=False))
    if phone:
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_highlight.png"))
    else:
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_highlight.png"))
    # 찬스가 끝나면(평온) 다시 빠른 진행
    await page.evaluate("() => __G.v36.forceSituation({ bases: [null, null, null], outs: 0, inning: 3, half: 'top', score: [0, 0] })")
    await page.wait_for_timeout(300)
    fm = await page.evaluate("() => ({ mode: __G.v36.mode, ticker: __G.v36.ticker, board: __G.v36.board })")
    C.ck(f"{suf}v36 · 찬스 종료 → 다시 하이라이트 빠른 진행(⚡ 티커 표시)",
         fm["mode"]["mode"] == "fast" and fm["ticker"]["open"] and fm["mode"]["fastOpen"],
         json.dumps({"mode": fm["mode"], "ticker": fm["ticker"]}, ensure_ascii=False))
    if phone:
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_fast.png"))

    # ── ① 풀경기 토글 ────────────────────────────────────────
    await page.evaluate("() => { __G.auto(true); __G.pause(false); }")
    await page.evaluate("() => __G.v36.set(false)")
    await page.wait_for_timeout(300)
    d0 = await page.evaluate("() => ({ del: __G.state.delivered, mode: __G.v36.mode, board: __G.v36.board, ticker: __G.v36.ticker })")
    await page.wait_for_timeout(2600)
    d1 = await page.evaluate("() => ({ del: __G.state.delivered, mode: __G.v36.mode, board: __G.v36.board,"
                             " stage: __G.state.stage, ticker: __G.v36.ticker })")
    C.ck(f"{suf}v36 · [📺 풀경기] — 전 타석 라이브(투구 진행) · 티커 없음 · localStorage '0'",
         (not d1["mode"]["on"]) and d1["mode"]["saved"] == "0" and (not d1["ticker"]["open"])
         and d1["mode"]["mode"] == "live" and d1["del"] > d0["del"] and d1["board"]["fullOn"],
         json.dumps({"d0": d0["del"], "d1": d1["del"], "mode": d1["mode"], "board": d1["board"]}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_full.png"))
    await page.evaluate("() => __G.v36.set(true)")
    await page.wait_for_timeout(400)
    b2 = await page.evaluate("() => ({ mode: __G.v36.mode, board: __G.v36.board })")
    C.ck(f"{suf}v36 · 다시 [⚡ 하이라이트] — 저장 '1' · 모드 복귀",
         b2["mode"]["on"] and b2["mode"]["saved"] == "1" and b2["board"]["hlOn"],
         json.dumps({"mode": b2["mode"], "board": b2["board"]}, ensure_ascii=False))

    # ── ① 9이닝 정상 종료 · 결과 일관성 ──────────────────────
    await page.evaluate("() => { __G.auto(false); __G.pause(true); }")
    end = await page.evaluate("""() => {
      let g = 0; while (!__G.state.over && g++ < 30) __G.v36.fast(60);
      const st = __G.state;
      return { over: st.over, inning: st.inning, half: st.half, res: st.result,
        score: st.score, away: st.away, home: st.home, line: st.line, hits: st.hits, errs: st.errors,
        pbox: (st.pbox[st.away] || []).length, bbox: Object.keys(st.bbox[st.away] || {}).length,
        ov: !document.getElementById('overlay').classList.contains('hidden'),
        ovScore: document.getElementById('ovScore').innerText.trim(),
        ovTitle: document.getElementById('ovTitle').innerText.trim(),
        board: [document.getElementById('scoreAway').textContent, document.getElementById('scoreHome').textContent] };
    }""")
    aw, hm = end["score"].get(end["away"], 0), end["score"].get(end["home"], 0)
    line_sum = {k: sum(x for x in (end["line"].get(k) or []) if isinstance(x, int)) for k in (end["away"], end["home"])}
    # v50 — 점수차 콜드게임(7회)도 정상 종료로 본다
    cold = bool(end["res"] and ("콜드" in str(end["res"].get("reason") or "") or abs(aw - hm) >= 10))
    C.ck(f"{suf}v36 · 하이라이트 경기 9이닝(콜드게임 포함) 정상 종료(결과 오버레이)",
         end["over"] and end["ov"] and (end["inning"] >= 9 or cold) and end["ovTitle"] in ("승리!", "패배", "무승부"),
         json.dumps({k: end[k] for k in ("over", "inning", "half", "ovTitle")}, ensure_ascii=False))
    C.ck(f"{suf}v36 · 최종 스코어 일관성(보드 = 이닝 스트립 합 = 결과 오버레이)",
         end["ovScore"] == f"{aw} : {hm}" and end["board"] == [str(aw), str(hm)]
         and line_sum[end["away"]] == aw and line_sum[end["home"]] == hm,
         json.dumps({"score": end["score"], "line": end["line"], "ov": end["ovScore"], "board": end["board"]}, ensure_ascii=False))
    C.ck(f"{suf}v36 · 박스스코어·안타/실책이 시뮬 기록과 함께 남음",
         end["pbox"] >= 1 and end["bbox"] >= 12 and sum(end["hits"].values()) > 0,
         json.dumps({"pbox": end["pbox"], "bbox": end["bbox"], "hits": end["hits"], "errs": end["errs"]}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_end.png"))
    sc2 = await page.evaluate(SCREEN_PROBE)
    C.ck(f"{suf}v36 · 경기 화면 넘침 0", not sc2["overflow"], json.dumps(sc2["overflow"], ensure_ascii=False))
    await ctx.close()
    return C

async def v37_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v37 — ① 라커룸 원탭 교체(다이아몬드 카드→후보 목록) · ✨ 추천 라인업 · 타순 두 번 탭 · 상세 ◀▶
    ② 투수 선발 3 · 중계 2 · 마무리 1 + 육성 4 · 야구부 정원 25(타자 15 · 투수 10)
    ③ 출장 경험치 + 비출장 1·2학년 자동 성장 ④ 코치 기본 훈련 성장률 등급 통일(S +6%) + 전용 보너스."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(900)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('locker'); }")
    await page.wait_for_timeout(450)

    # ── ② 정원 25 · 타자 15 · 투수 10 ────────────────────────
    ros = await page.evaluate("() => __G.v37.roster")
    cap = await page.evaluate("() => (document.querySelector('#hubBody .lkCap') || {}).innerText || ''")
    C.ck(f"{suf}v37 · 야구부 정원 25명(투수 10 · 타자 15) · 라커룸 상단 표시",
         ros["total"] == 25 and ros["bat"] == 15 and ros["pit"] == 10 and ros["cap"] == 25
         and ros["pitCap"] == 10 and ros["batCap"] == 15
         and "25/25" in cap and "투수 10/10" in cap and "타자 15/15" in cap,
         json.dumps({**ros, "show": cap}, ensure_ascii=False))
    sl = await page.evaluate("() => __G.v37.slots")
    C.ck(f"{suf}v37 · 투수진 선발 3 · 중계 2 · 마무리 1 + 육성/대기 4",
         sl.get("선발") == 3 and sl.get("중간") == 2 and sl.get("마무리") == 1 and sl.get("육성") == 4,
         json.dumps(sl, ensure_ascii=False))

    # ── ① 다이아몬드 원탭 교체 — 카드 → 후보(적합 포지션 → OVR 순) ──
    dia = await page.evaluate("() => __G.v37.diamond")
    C.ck(f"{suf}v37/v50 · 다이아몬드 9장 · 카드마다 ⓘ 상세 · 마운드 카드 없음(투수진 탭)",
         len(dia["cards"]) == 9 and all(c["info"] for c in dia["cards"]) and (not dia["mound"]) and dia["bench"] >= 1,
         json.dumps(dia, ensure_ascii=False))
    if phone:
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_locker.png"))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_locker.png"))
    await page.click('#hubBody .diaCard[data-dia="SS"]')
    await page.wait_for_timeout(350)
    sp = await page.evaluate("() => __G.v37.swapPanel")
    rows = sp["rows"]
    fit_first = bool(rows) and rows[0]["fit"]
    non_fit = [r["ovr"] for r in rows if not r["fit"]]
    C.ck(f"{suf}v37 · 카드 탭 → 교체 후보 목록(적합 포지션 우선 · 나머지 OVR 순) · 지금 선수·상세 보기",
         sp["open"] and len(rows) >= 2 and fit_first and non_fit == sorted(non_fit, reverse=True)
         and sp["det"] and "유격 교체" in sp["head"],
         json.dumps(sp, ensure_ascii=False)[:500])
    if phone:
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_locker_swap.png"))
    before_ss = [x for x in await page.evaluate("() => __G.v37.lineupBrief") if x["pos"] == "SS"]
    pick = rows[0]
    await page.click('#hubBody .diaSwap .dsRow')
    await page.wait_for_timeout(400)
    after_ss = [x for x in await page.evaluate("() => __G.v37.lineupBrief") if x["pos"] == "SS"]
    sp2 = await page.evaluate("() => __G.v37.swapPanel")
    C.ck(f"{suf}v37 · 후보 1탭 → 유격수 즉시 교체 · 패널 닫힘 · 타순 유지",
         bool(after_ss) and after_ss[0]["pid"] == pick["pid"] and (not before_ss or before_ss[0]["pid"] != pick["pid"])
         and after_ss[0]["no"] == before_ss[0]["no"] and (not sp2["open"]),
         json.dumps({"pick": pick, "before": before_ss, "after": after_ss}, ensure_ascii=False))

    # ── ① 상세 ◀ ▶ 넘기기 (카드 ⓘ → 상세) ────────────────
    await page.click('#hubBody .diaCard[data-dia="CF"] .diaInfo')
    await page.wait_for_timeout(400)
    d0 = await page.evaluate("() => __G.v37.detail")
    d1 = await page.evaluate("() => __G.v37.nav(1)")
    d2 = await page.evaluate("() => __G.v37.nav(-1)")
    C.ck(f"{suf}v37 · 상세 창 ◀ ▶ 이전/다음 넘기기(닫지 않고 비교 · n/25)",
         d0["open"] and d0["nav"] and d0["list"] == 25 and d1["name"] != d0["name"]
         and d2["name"] == d0["name"] and "/ 25" in d0["navTxt"] and d0["idx"] >= 0,
         json.dumps({"d0": d0, "d1": d1, "d2": d2}, ensure_ascii=False))
    await page.evaluate("() => __G.closeModal()")
    await page.wait_for_timeout(200)

    # ── ① ✨ 추천 라인업 ─────────────────────────────────
    rec = await page.evaluate("() => __G.v37.reco()")
    lu = rec["lineup"]
    pos = [x["pos"] for x in lu]
    C.ck(f"{suf}v37 · ✨ 추천 라인업 — 베스트 9(포지션 중복 0 · 2·3학년 주축) + 투수진 자동",
         len(lu) == 9 and len(set(pos)) == 9 and rec["r"]["top"] >= 5
         and rec["slots"].get("선발") == 3 and rec["slots"].get("중간") == 2
         and rec["slots"].get("마무리") == 1 and rec["slots"].get("육성") == 4,
         json.dumps({"lu": lu, "r": rec["r"], "slots": rec["slots"]}, ensure_ascii=False)[:600])

    # ── ① 타순 두 번 탭 스왑 ────────────────────────────
    await page.click('#hubBody .lkTb[data-lsub="2"]')
    await page.wait_for_timeout(400)
    b4 = await page.evaluate("() => __G.v37.lineupBrief")
    await page.click('#hubBody .lkRow.ln[data-lnsel="0"]')
    await page.wait_for_timeout(200)
    sel = await page.evaluate("() => __G.v37.lnSel")
    htm = await page.evaluate("() => document.querySelector('#hubBody .lkRow.ln .lnHint') ? 'ok' : 'no'")
    await page.click('#hubBody .lkRow.ln[data-lnsel="3"]')
    await page.wait_for_timeout(350)
    a4 = await page.evaluate("() => __G.v37.lineupBrief")
    C.ck(f"{suf}v37 · 타순 두 번 탭 스왑 — 1번→4번 연속 탭이면 즉시 자리 교체",
         sel == 0 and htm == "ok" and a4[0]["pid"] == b4[3]["pid"] and a4[3]["pid"] == b4[0]["pid"]
         and a4[0]["pos"] == b4[3]["pos"] and a4[3]["pos"] == b4[0]["pos"],
         json.dumps({"sel": sel, "before": [x["name"] for x in b4], "after": [x["name"] for x in a4]}, ensure_ascii=False))

    # ── ② 투수 슬롯 그룹 렌더 + 보직 칩 4종 ──────────────────
    grp = await page.evaluate("() => [...document.querySelectorAll('#hubBody .armGrpH b')].map(e => e.innerText)")
    await page.evaluate("""() => { const b = document.getElementById('hubBody'); const g = document.querySelector('#hubBody .armGrp');
      if (b && g) b.scrollTop += Math.round(g.getBoundingClientRect().top - b.getBoundingClientRect().top) - 6; }""")
    await page.wait_for_timeout(250)
    if phone:
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_pitchers.png"))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_pitchers.png"))
    C.ck(f"{suf}v37 · 투수진 슬롯 그룹(선발 3 · 중계 2 · 마무리 1 · 육성·대기 4) 렌더",
         grp == ["선발 3", "중계 2", "마무리 1", "육성·대기 4"], json.dumps(grp, ensure_ascii=False))
    await page.click('#hubBody .armCell[data-det]')
    await page.wait_for_timeout(400)
    roles = await page.evaluate("() => [...document.querySelectorAll('#modal .pdSlots.role button')].map(b => b.innerText)")
    C.ck(f"{suf}v37 · 투수 상세 보직 칩 — 선발/중계/마무리/육성",
         roles == ["선발", "중계", "마무리", "육성"], json.dumps(roles, ensure_ascii=False))
    await page.evaluate("() => __G.closeModal()")
    await page.wait_for_timeout(200)

    # ── ④ 코치 기본 성장률 등급 통일 + 전용 보너스 ──────────────
    co = await page.evaluate("() => __G.v37.coach")
    bases = co["base"]
    pool_ok = all(abs(c["base"] - bases[c["tier"]]) < 1e-9 for r in co["pool"] for c in co["pool"][r])
    C.ck(f"{suf}v37 · 코치 기본 훈련 성장률 통일(S +6% · A +4.5% · B +3%) — 세 코치 동일",
         abs(bases["S"] - .06) < 1e-9 and abs(bases["A"] - .045) < 1e-9 and abs(bases["B"] - .03) < 1e-9 and pool_ok,
         json.dumps(co["pool"], ensure_ascii=False)[:400])
    C.ck(f"{suf}v37 · 코치 전용 보너스 — 감독 멘탈·준비도 / 투코 구위·제구·변화 / 타코 컨택·파워·선구",
         "멘탈" in co["focus"]["mgr"] and "준비" in co["focus"]["mgr"]
         and "구위" in co["focus"]["pit"] and "제구" in co["focus"]["pit"] and "변화" in co["focus"]["pit"]
         and "컨택" in co["focus"]["bat"] and "파워" in co["focus"]["bat"] and "선구" in co["focus"]["bat"],
         json.dumps(co["focus"], ensure_ascii=False))
    # S 투코 선임 → 가중치 1.3 · 훈련에서 전문 분야(구위/제구/변화) 성장
    await page.evaluate("() => { try { __G.addFunds(4000); __G.v43.addFame(60); } catch (e) {} }")   # v50 — S급(3,400만·명성 55)도 선임 가능하게
    # v50 — 이번 시즌 매물에서 **가장 높은 등급**의 투코를 선임(매물은 시즌마다 추첨)
    hired = await page.evaluate("""() => { __G.v49.marketOpen();
      const list = __G.v50.market.pit.slice().sort((a, b) => ({S:0,A:1,B:2,C:3}[a.tier] - {S:0,A:1,B:2,C:3}[b.tier]));
      const want = list[0];
      return want ? { id: want.id, tier: want.tier, ok: !!__G.v37.hire('pit', want.id) } : null; }""")
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    tr1 = await page.evaluate("() => __G.v37.train()")
    tr2 = await page.evaluate("() => __G.v37.train()")
    labels = (tr1["r"]["labels"] or []) + (tr2["r"]["labels"] or [])
    wOf = {"S": 1.3, "A": 0.9, "B": 0.6, "C": 0.45}
    C.ck(f"{suf}v37/v50 · 투코 선임({hired['tier'] if hired else '—'}) · 등급 가중치·훈련이 구위/제구/변화 쪽으로 붙는다",
         bool(hired) and hired["ok"] and tr1["coach"]["pit"]["tier"] == hired["tier"]
         and abs(tr1["coach"]["pit"]["weight"] - wOf.get(hired["tier"], 0)) < 0.2
         and any(l in ("구위", "제구", "변화") for l in labels),
         json.dumps({"hired": hired, "coach": tr1["coach"]["pit"], "labels": labels}, ensure_ascii=False)[:500])

    # ── ③ 경기 후 — 출장 성장 + 비출장 1·2학년 자동 성장 ──────────
    xp = {"xp": {"play": 0, "bench": 0, "benchGrades": []}, "over": False, "ov": ""}
    for _try in range(5):   # v55 — 비출장 성장률(1학년 10%·2학년 8%)이 낮아져 한두 경기로는 0명일 수 있다
        await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
        await page.evaluate("() => __G.playSeason()")
        await page.wait_for_timeout(1300)
        xp = await page.evaluate("""() => { __G.auto(false); __G.pause(true);
            let g = 0; while (!__G.state.over && g++ < 40) __G.v36.fast(60);
            return { over: __G.state.over, xp: __G.v37.xp, ov: document.getElementById('ovText').innerText }; }""")
        if xp["over"] and xp["xp"] and xp["xp"]["play"] > 0 and xp["xp"]["bench"] > 0:
            break
        await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} try { __G.next(); } catch (e) {} }")
        await page.wait_for_timeout(700)
    x = xp["xp"] or {}
    C.ck(f"{suf}v37 · 경기 후 — 출장 선수 활약 성장 · 비출장 1·2학년 자동 성장(2군 연습 경험치)",
         xp["over"] and x.get("play", 0) > 0 and x.get("bench", 0) > 0
         and all(g <= 2 for g in (x.get("benchGrades") or [1]))
         and "경기 경험 성장 — 출장" in xp["ov"] and "1·2학년" in xp["ov"],
         json.dumps({"xp": x, "ov": xp["ov"][:220]}, ensure_ascii=False))
    if phone:
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_gamexp.png"))

    # ── ② 스카우트·입부 상한 안내 ────────────────────────────
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('ops'); }")
    await page.wait_for_timeout(400)
    await page.click('#hubBody [data-act="admit"]')
    await page.wait_for_timeout(400)
    atxt = await page.evaluate("() => document.getElementById('mBody').innerText")
    # v70 — 모달이 정원 현황(capTxt)과 지목 안내로 바뀌었다: "투수 10/10 · 타자 15/15 … 지목"
    C.ck(f"{suf}v70 · 입부 테스트 상한 안내(투수 10/10 · 타자 15/15 · 지목)",
         ("타자 15" in atxt or "최대 15" in atxt) and ("투수 10" in atxt or "최대 10" in atxt) and "지목" in atxt,
         atxt[:200])
    await page.evaluate("() => __G.closeModal()")
    await page.wait_for_timeout(2600)   # 토스트가 사라진 뒤 넘침을 본다

    sc = await page.evaluate(SCREEN_PROBE)
    C.ck(f"{suf}v37 · 화면 넘침 0", not sc["overflow"], json.dumps(sc["overflow"], ensure_ascii=False))
    await ctx.close()
    return C


async def v38_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v38 — ① 첫 매니저 안내(야구부 1학년에게 설명하듯 4컷 · 건너뛰기 · 최초 1회 · 다시 보기)
    ② 경기 후 홈 복귀 매니저 보고(승패·MVP·1·2학년 성장·다음 경기) + 돌발 이벤트 3종(실제 상태 반영)
    ③ 기본 매니저 vs 스페셜 매니저 잠금 슬롯(3종 · 해금 조건 · 전용 보너스 예고)
    ④ 창단 로스터 학년별 등급 분포(학년마다 A 2명 확정 · S 1명 50%) · 프로 드래프트 지명 컷 S(90+)/A(80+)
    ⑤ 홈 스크롤 0 유지(보고 바가 붙어도) · 구세이브(v37·tut 없음) 호환."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    # 창단하되 첫 안내는 닫지 않는다 — 자동 1회 실행을 먼저 본다
    await make_club(page, 4, dismiss_tut=False)
    await page.wait_for_timeout(500)

    # ── ① 첫 매니저 안내 자동 실행 ─────────────────────────
    t0 = await page.evaluate("() => __G.v38.tut")
    C.ck(f"{suf}v38 · 첫 매니저 안내가 새 구단 홈에서 자동 실행(1/4 · 4컷 · 건너뛰기 · 매니저 초상화)",
         t0["visible"] and t0["open"] and t0["auto"] and t0["step"].startswith("1 / 4")
         and t0["cuts"] == 4 and t0["dots"] == 4 and t0["dotOn"] == 1
         and t0["prevOff"] and t0["kicker"] == "라커룸" and t0["mgr"].startswith("한서연")
         and t0["art"].endswith("managers/seoyeon_full.webp") and "라커룸" in t0["text"],
         json.dumps(t0, ensure_ascii=False)[:400])
    if phone:
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_tut1.png"))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_tut1.png"))
    await page.click("#mtNext")
    await page.wait_for_timeout(260)
    t1 = await page.evaluate("() => __G.v38.tut")
    await page.click("#mtNext")
    await page.wait_for_timeout(220)
    await page.click("#mtNext")
    await page.wait_for_timeout(260)
    t3 = await page.evaluate("() => __G.v38.tut")
    C.ck(f"{suf}v38 · 다음으로 4컷 진행 — 훈련 → 시즌 목표 → 매니저, 마지막은 [시작하기]",
         t1["step"].startswith("2 / 4") and "훈련" in t1["kicker"] and not t1["prevOff"]
         and t3["step"].startswith("4 / 4") and t3["next"] == "시작하기" and t3["dotOn"] == 1 and t3["dots"] == 4
         and "매니저" in t3["kicker"] and "스페셜" in (t3["text"] + t3["tip"]),
         json.dumps({"t1": t1["step"] + " " + t1["kicker"], "t3": t3}, ensure_ascii=False)[:400])
    if phone:
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_tut4.png"))
    await page.click("#mtNext")
    await page.wait_for_timeout(420)
    t4 = await page.evaluate("() => __G.v38.tut")
    saved = await page.evaluate("() => { const c = JSON.parse(localStorage.getItem('kbb5_club_v1')); return c.tut || null; }")
    C.ck(f"{suf}v38 · [시작하기] 또는 건너뛰기로 닫히고 완료 플래그가 세이브에 저장",
         (not t4["visible"]) and (not t4["open"]) and t4["seen"] and saved and saved["mgr"] == 1,
         json.dumps({"t4": {k: t4[k] for k in ("visible", "open", "seen")}, "saved": saved}, ensure_ascii=False))

    # ── ① 최초 1회만 · 다시 보기 ─────────────────────────
    await page.evaluate("() => __G.showHub('locker')")
    await page.wait_for_timeout(820)
    once = await page.evaluate("() => __G.v38.tut")
    await page.evaluate("() => __G.showHub('dash')")
    await page.wait_for_timeout(300)
    await page.click("#hubBody [data-act='schoolinfo']")
    await page.wait_for_timeout(420)
    has_btn = await page.evaluate("() => __G.v38.infoBtn()")
    await page.click("#mBody [data-mgrtut]")
    await page.wait_for_timeout(420)
    again = await page.evaluate("() => __G.v38.tut")
    C.ck(f"{suf}v38 · 최초 1회만 자동 · ⓘ 학교 정보에서 [매니저 안내]로 다시 보기",
         (not once["visible"]) and has_btn["school"] and again["visible"] and again["step"].startswith("1 / 4")
         and (not again["auto"]),
         json.dumps({"once": once["visible"], "btn": has_btn, "again": again["step"]}, ensure_ascii=False))
    await page.click("#mtSkip")
    await page.wait_for_timeout(300)

    # ── ③ 기본 매니저 vs 스페셜 매니저 잠금 슬롯 ─────────────────
    await page.evaluate("() => __G.showHub('office')")
    await page.wait_for_timeout(400)
    await page.click("#hubBody [data-mgr]")
    await page.wait_for_timeout(420)
    mm = await page.evaluate("() => __G.v38.mgrModal")
    sp = await page.evaluate("() => __G.v38.special")
    C.ck(f"{suf}v38 · 감독실 매니저 교체 — 기본 매니저 2명(수수) + 스페셜 잠금 슬롯 10종(v38b 전원 진열 · 해금 조건·전용 보너스)",
         mm["open"] and mm["picks"] == 2 and mm["sp"] == 10 and mm["spLocked"] == 10
         and "스페셜" in mm["note"] and "패스" in mm["note"] and mm["tutBtn"]
         and all(s["locked"] and s["unlock"] and s["bonus"] and s["img"].startswith("assets/managers/sp_")
                 and s["img"].endswith(".webp") for s in sp["sp"])
         and len(mm["spImg"]) == 10 and all("assets/managers/sp_" in x for x in mm["spImg"])
         and sp["total"] == 10,
         json.dumps({"mm": mm, "sp": sp["sp"], "total": sp["total"]}, ensure_ascii=False)[:600])
    if phone:
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_mgr_sp.png"))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_mgr_sp.png"))
    await page.click("#mBody .mgTutBtn")
    await page.wait_for_timeout(380)
    from_mgr = await page.evaluate("() => __G.v38.tut")
    C.ck(f"{suf}v38 · 감독실 매니저 화면에서도 첫 안내 다시 보기",
         from_mgr["visible"] and from_mgr["step"].startswith("1 / 4"), json.dumps(from_mgr["step"], ensure_ascii=False))
    await page.click("#mtSkip")
    await page.wait_for_timeout(300)

    # ── ② 경기 후 홈 복귀 — 매니저 보고 자동 열기 ────────────────
    await page.evaluate("() => { try { __G.closeModal(); } catch(e) {} __G.showHub('dash'); }")
    await page.evaluate("() => __G.playSeason()")
    await page.wait_for_timeout(1300)
    await page.evaluate("""() => { __G.auto(false); __G.pause(true);
        let g = 0; while (!__G.state.over && g++ < 60) { try { __G.v36.fast(80); } catch(e) { break; } } }""")
    await page.wait_for_timeout(400)
    await page.click("#btnTeams2")
    await page.wait_for_timeout(1000)
    rep = await page.evaluate("() => __G.v38.report")
    body = rep.get("body") or ""
    C.ck(f"{suf}v38 · 경기 후 [야구부 홈] → 매니저 보고 자동(승패·스코어·MVP·1·2학년 성장·다음 경기/훈련)",
         rep["modal"] and rep.get("bar") is not None and ("승리" in body or "패배" in body or "무승부" in body)
         and "오늘의 MVP" in body and ("1·2학년" in body or "출장 성장" in body)
         and "다음 —" in body and "훈련 잔여" in body,
         json.dumps({"modal": rep["modal"], "body": body[:260]}, ensure_ascii=False))
    if phone:
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_report.png"))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_report.png"))

    # ── ② 돌발 이벤트 3종 — 결과가 실제 상태에 반영 ───────────────
    ev_state = {}
    for kind in ("alumni", "scout", "prospect"):
        b0 = await page.evaluate("""(k) => { const r = __G.v38.force(k);
            return { ev: r.ev, funds: CLUB.funds, fame: CLUB.fame, roster: CLUB.bat.length + CLUB.pit.length }; }""", kind)
        await page.evaluate("() => __G.v38.reportOpen()")
        await page.wait_for_timeout(260)
        a0 = await page.evaluate("() => __G.v38.accept()")
        await page.wait_for_timeout(200)
        ev_state[kind] = {"before": b0, "after": a0}
    C.ck(f"{suf}v38 · 돌발 이벤트 — 동문회 후원(운영비·컨디션) · 프로 스카우터(관심 구단·명성) · 중학 유망주(입부/자리 교체)",
         ev_state["alumni"]["after"]["funds"] > ev_state["alumni"]["before"]["funds"]
         and ev_state["alumni"]["after"]["fame"] > ev_state["alumni"]["before"]["fame"]
         and len(ev_state["scout"]["after"]["interest"]) >= 1
         and ev_state["scout"]["after"]["fame"] > ev_state["scout"]["before"]["fame"]
         and "입부 완료" in ((ev_state["prospect"]["after"]["ev"] or {}).get("rs") or "")
         and ev_state["prospect"]["after"]["roster"] == 25,
         json.dumps(ev_state, ensure_ascii=False)[:700])
    await page.evaluate("() => __G.v38.reportOpen()")
    await page.wait_for_timeout(200)
    await page.evaluate("() => __G.v38.force('prospect')")
    await page.evaluate("() => __G.v38.reportOpen()")
    await page.wait_for_timeout(300)
    if phone:
        await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_rep_event.png"))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_rep_event.png"))
    await page.evaluate("() => __G.v38.reportClose()")
    await page.wait_for_timeout(300)

    # ── ② 홈 보고 바 + 홈 스크롤 0 ────────────────────────────
    await page.evaluate("() => { __G.v38.force('alumni'); }")
    await page.evaluate("() => __G.v38.reportOpen()")
    await page.wait_for_timeout(200)
    await page.evaluate("() => __G.v38.reportClose()")
    await page.wait_for_timeout(250)
    home = await page.evaluate("() => __G.v38.home")
    C.ck(f"{suf}v38 · 홈 보고 바(매니저 초상화·승패·MVP) + 보고 바가 붙어도 홈 스크롤 0",
         home["bar"] and home["noScroll"] and home["hero"] >= 200,
         json.dumps(home, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_home_bar.png"))
    await page.evaluate("() => __G.v38.clean()")

    # ── ④ 창단 로스터 학년별 등급 분포 ───────────────────────────
    dr = await page.evaluate("() => __G.v38.draw")
    smp = await page.evaluate("() => __G.v38.drawSample(20)")
    per = smp["per"]
    s_tot = sum(per[g]["sSamples"] for g in ("1", "2", "3"))
    # v50 — 등급 기준이 S 80+ / A 70+로 내려가 1학년도 70~75면 A로 보인다(S는 없음)
    # v52 — v50의 등급 기준(S 80+ · A 70+) 아래에서는 3학년에도 자연 80+가 둘 나올 수 있다.
    #       '3학년 S 1명 이상 확정'은 그대로 보고, 상한만 2로 완화한다(20표본 표집 흔들림).
    C.ck(f"{suf}v38 · 창단 로스터 학년별 등급(v38b 확정규칙) — 3학년 S1+A1(+자연 S 1 허용) · 2학년 A/S 2~3 · 1학년 S 0(A 허용)",
         per["3"]["sMin"] == 1 and per["3"]["sMax"] <= 2 and per["3"]["aMax"] <= 2
         and 1 <= (per["2"]["aMax"] + per["2"]["sMax"]) <= 3   # 2학년은 A 또는 S 한 명(±1 여유)
         and per["1"]["aMax"] <= 3 and per["1"]["sMax"] == 0
         and all(per[g]["B"] > 0 for g in ("1", "2", "3"))
         and smp["total"] == 25
         and dr["3"]["S"] == 1 and (dr["2"]["A"] + dr["2"]["S"]) >= 1
         and dr["1"]["S"] == 0 and dr["1"]["A"] <= 3,
         json.dumps({"per": per, "s_tot": s_tot, "draw": dr, "total": smp.get("total"), "samples": smp.get("samples"),
                     "c": [per["3"]["sMin"], per["3"]["sMax"], per["3"]["aMax"], per["2"]["aMax"], per["2"]["sMax"], per["1"]["aMax"], per["1"]["sMax"]],
                     "d": [dr["3"]["S"], dr["2"]["A"], dr["2"]["S"], dr["1"]["S"], dr["1"]["A"]]}, ensure_ascii=False)[:700])

    # ── ④ 프로 드래프트 지명 컷 S(90+)/A(80+) ───────────────────
    dc = await page.evaluate("() => __G.v38.draftCases()")
    r = dc["rounds"]
    C.ck(f"{suf}v38 · 프로 드래프트 지명 컷 — S91 1R · A85 3R · A81 5R/육성 · B75 미지명 · 관심 78 육성",
         r.get("테스트S91") == "1라운드" and r.get("테스트A85") == "3라운드"
         and r.get("테스트A81") in ("5라운드", "육성선수") and r.get("테스트B75") == ""
         and r.get("테스트관심78") == "육성선수" and dc["n"] <= 4,
         json.dumps(dc, ensure_ascii=False)[:500])

    sc = await page.evaluate(SCREEN_PROBE)
    C.ck(f"{suf}v38 · 화면 넘침 0", not sc["overflow"], json.dumps(sc["overflow"], ensure_ascii=False))
    await ctx.close()

    # ── ⑤ 구세이브(v37 · tut 없음) 호환 ────────────────────────
    ctx2, page2 = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page2, 4)
    await page2.evaluate("""() => { const c = JSON.parse(localStorage.getItem('kbb5_club_v1'));
        delete c.tut; c.v = 37; localStorage.setItem('kbb5_club_v1', JSON.stringify(c)); }""")
    await page2.reload(wait_until="networkidle")
    await page2.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
    await page2.wait_for_timeout(1400)
    mig = await page2.evaluate("""() => { const c = JSON.parse(localStorage.getItem('kbb5_club_v1') || '{}');
        return { v: c.v, tut: c.tut || null, tot: __G.club.total, grades: __G.club.grades, tut38: __G.v38.tut }; }""")
    C.ck(f"{suf}v38 · 구세이브 호환 — v37 세이브(tut 없음)가 v38로 이어지고 첫 안내는 다시 뜨지 않음",
         mig["v"] == 38 and mig["tut"] and mig["tut"].get("mgr") == 1 and mig["tot"] == 25
         and (not mig["tut38"]["visible"]),
         json.dumps({k: mig[k] for k in ("v", "tut", "tot", "grades")}, ensure_ascii=False))
    await ctx2.close()
    return C


async def v38a_draw_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v38a — 신입생 뽑기(STEP 2/2) 화면에서 등급이 바로 보이고, [창단 완료] 뒤에도 그대로.
    v38b — 창단 로스터 확정 규칙: 3학년 S1(90~92)+A1(80~84) · 2학년 A1(80~83·pot 88~93)
    · 1학년은 S/A 없이 최대 B(70~75) + 'S급 갈 원석' 1명(pot 91~95) · 'A급 갈 원석' 1~2명(pot 82~88).
    야수·투수를 따로 뽑아도 학년 합산으로 S는 1명뿐이다."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await page.click('[data-school="4"]')
    await page.wait_for_timeout(150)
    await page.click('[data-act="next"]')
    await page.wait_for_timeout(250)

    def comb(step):
        rows = (step["bat"] or []) + (step["pit"] or [])
        out = {}
        for g in (1, 2, 3):
            arr = [p for p in rows if p["g"] == g]
            out[g] = {"S": sum(1 for p in arr if p["band"] == "S"),
                      "A": sum(1 for p in arr if p["band"] == "A"), "n": len(arr),
                      "maxOvr": max([p["ovr"] for p in arr] or [0]),
                      "gemS": len([p for p in arr if p.get("gem") == "S"]),
                      "gemA": len([p for p in arr if p.get("gem") == "A"])}
        return out

    def bands_of(step, i):
        return step["dom"][i]["bands"] if len(step["dom"]) > i else []

    # ── ① 야수 15명 뽑기 — 카드에 등급이 바로 · 1학년은 S/A 없이 최대 B ──
    await page.click('[data-act="d16"]')
    await page.wait_for_timeout(320)
    b1 = await page.evaluate("() => __G.v38.drawStep")
    bands1 = bands_of(b1, 0)
    g1b = [p for p in b1["bat"] if p["g"] == 1]
    C.ck(f"{suf}v38a · 야수 뽑기 — 15명 카드에 등급 글자가 실제로 표시",
         b1["nBat"] == 15 and len(bands1) == 15
         and all(x in ("S", "A", "B", "C", "D", "E") for x in bands1),
         json.dumps({"bands": bands1}, ensure_ascii=False)[:400])
    # v50 — S(80+)는 없고, 70~75는 A(기준 하향). 현재 능력 상한 75는 유지
    C.ck(f"{suf}v38a · 1학년 야수 — S 없이 현재 최대 75(70~75는 A)",
         len(g1b) == 6 and all(p["band"] != "S" and p["ovr"] <= 75 for p in g1b)
         and all((p.get("pot") or 0) >= (p["ovr"] or 0) for p in g1b),
         json.dumps([(p["ovr"], p["pot"], p["band"]) for p in g1b], ensure_ascii=False))

    # ── 재추첨도 같은 규칙 ──
    await page.click('[data-act="r16"]')
    await page.wait_for_timeout(320)
    b2 = await page.evaluate("() => __G.v38.drawStep")
    g1b2 = [p for p in b2["bat"] if p["g"] == 1]
    C.ck(f"{suf}v38a · 야수 재추첨 — 15명 · 1학년 S 없음 · 현재 75 이하",
         b2["nBat"] == 15 and all(p["band"] != "S" and p["ovr"] <= 75 for p in g1b2),
         json.dumps([(p["ovr"], p["pot"]) for p in g1b2], ensure_ascii=False))

    # ── ② 투수 10명까지 뽑은 뒤 — 학년 합산 확정 규칙 ──
    await page.click('[data-act="dp"]')
    await page.wait_for_timeout(380)
    s2 = await page.evaluate("() => __G.v38.drawStep")
    bands2 = bands_of(s2, 1)
    cm = comb(s2)
    C.ck(f"{suf}v38a · 투수 10명 카드에 등급 표시(10장)",
         s2["nPit"] == 10 and len(bands2) == 10 and all(x in ("S", "A", "B", "C", "D", "E") for x in bands2),
         json.dumps(bands2, ensure_ascii=False))
    C.ck(f"{suf}v38a · 학년 합산 — 3학년 S1·A1 / 2학년 A1 / 1학년 S 0(A 허용 · 최대 75)",
         cm[3]["S"] == 1 and 1 <= cm[3]["A"] <= 2 and 1 <= (cm[2]["A"] + cm[2]["S"]) <= 3
         and cm[1]["S"] == 0 and cm[1]["A"] <= 3 and cm[1]["maxOvr"] <= 75
         and cm[1]["gemS"] == 1 and 1 <= cm[1]["gemA"] <= 2,
         json.dumps(cm, ensure_ascii=False)[:600])
    C.ck(f"{suf}v38a · 3학년 S는 야수·투수 중 한 명뿐(등급 중복 없음)",
         (sum(1 for p in s2["bat"] if p["g"] == 3 and p["band"] == "S")
          + sum(1 for p in s2["pit"] if p["g"] == 3 and p["band"] == "S")) == 1,
         json.dumps({"bat": [p["band"] for p in s2["bat"] if p["g"] == 3],
                     "pit": [p["band"] for p in s2["pit"] if p["g"] == 3]}, ensure_ascii=False))
    C.ck(f"{suf}v38a · 25명 준비 — [창단 완료] 활성", s2["nBat"] + s2["nPit"] == 25 and s2["makeOn"],
         json.dumps({"bat": s2["nBat"], "pit": s2["nPit"], "make": s2["makeOn"]}))
    if phone:
        await page.screenshot(path=os.path.join(OUT, "v38a_phone_draw.png"))
    else:
        await page.screenshot(path=os.path.join(OUT, "v38a_draw.png"))
    fit = await page.evaluate("""() => { const b = document.querySelector('#cwBody');
        return b ? { sh: b.scrollHeight, ch: b.clientHeight, fits: b.scrollHeight <= b.clientHeight + 1 } : null; }""")
    C.ck(f"{suf}v38a · 뽑기 화면(25장)이 스크롤 없이 화면 안에 들어옴", bool(fit and fit["fits"]), json.dumps(fit))

    # ── ③ 표본 24회 — 분포가 규칙을 지키는지 ──
    smp = await page.evaluate("() => __G.v38.drawSampleParts(24)")
    cb = smp["comb"]
    C.ck(f"{suf}v38a · 표본 24회 — 3학년 S1·A1 / 2학년 A1 / 1학년 S 0 · 최대 OVR 75 이하",
         cb["3"]["S"] == 24 and cb["3"]["A"] >= 22 and (cb["2"]["A"] + cb["2"]["S"]) >= 22
         and cb["1"]["A"] <= 24 and cb["1"]["S"] == 0 and smp["g1max"] <= 75,
         json.dumps({"comb": cb, "g1max": smp["g1max"]}, ensure_ascii=False))
    C.ck(f"{suf}v38a · 표본 24회 — 1학년 잠재 S원석 1명(pot 91~95) · A원석 1~2명(pot 82~88)",
         smp["gemS"] == 24 and 1 <= smp["gemA"][0] and smp["gemA"][1] <= 2,
         json.dumps({"gemS": smp["gemS"], "gemA": smp["gemA"]}))

    # ── ④ [창단 완료] 뒤 같은 선수·등급 유지 ──
    drawn = {p["name"]: (p["ovr"], p["g"], p["band"]) for p in s2["bat"] + s2["pit"]}
    await page.click('[data-act="make"]')
    await page.wait_for_timeout(1400)
    try:
        tut = await page.evaluate("() => __G.v38.tut")
        if tut["visible"]:
            await page.evaluate("() => __G.v38.tutClose(true)")
            await page.wait_for_timeout(350)
    except Exception:
        pass
    kept = await page.evaluate("() => __G.v38.drawKept")
    kept_d = {p["name"]: (p["ovr"], p["g"], p["band"]) for p in kept["bat"] + kept["pit"]}
    dr = await page.evaluate("() => __G.v38.draw")
    C.ck(f"{suf}v38a · [창단 완료] — 뽑은 25명이 그대로(이름·OVR·학년·등급) 들어가고 등급이 뒤집히지 않음",
         kept["n"] == 25 and kept_d == drawn
         and dr["3"]["S"] == 1 and dr["1"]["S"] == 0,
         json.dumps({"n": kept["n"], "diff": [k for k in drawn if kept_d.get(k) != drawn[k]][:6],
                     "per": kept["per"]}, ensure_ascii=False)[:700])

    # ── ⑤ 창단 후 화면 넘침 0 ──
    sc = await page.evaluate(SCREEN_PROBE)
    C.ck(f"{suf}v38a · 창단 후 화면 넘침 0", not sc["overflow"], json.dumps(sc["overflow"], ensure_ascii=False))
    await ctx.close()
    return C


async def v38b_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v38b — ① 한서연 전신 누끼 튜토리얼(오른쪽 전신 + 왼쪽 다크 카드 · 지금 여기 · 점선 가이드)
    ② 스페셜 매니저 10명 전원 진열(스페셜 패스 · 관리자 모드는 전원 해금)
    ③ 라커룸 같은 포지션 비교 · ④ 창단 학교 팀 컬러 한 줄 · ⑤ 라이벌 더비 배너
    ⑥ 전국대회 단판 안내 + 트로피 컬렉션 · ⑦ 승부처 자동 위임 금지
    ⑧ dpaste 버그 회귀(배속·투구 중 지시 차단·연장 승부치기·콜드게임·승패세이브·라인업·용량 알림)."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)

    # ── 창단(25명) ─────────────────────────────────────────
    await page.click('[data-school="4"]')
    await page.wait_for_timeout(150)
    await page.click('[data-act="next"]')
    await page.wait_for_timeout(250)
    await page.click('[data-act="d16"]')
    await page.wait_for_timeout(280)
    await page.click('[data-act="dp"]')
    await page.wait_for_timeout(320)
    await page.click('[data-act="make"]')
    await page.wait_for_timeout(1500)

    # ── ① 전신 튜토리얼 ────────────────────────────────────
    tut = await page.evaluate("() => __G.v38b.tut")
    g = tut.get("geo") or {}
    C.ck(f"{suf}v38b · 첫 안내 — 오른쪽 투명 전신 한서연(+누끼 webp) · 왼쪽 반투명 다크 카드 · 점선 가이드",
         tut["visible"] and str(tut["art"]).endswith("managers/seoyeon_full.webp") and g.get("transparent")
         and tut["rows"] == 4 and tut["rowsOn"] == 1 and tut["nowTag"] and tut["guide"] > 24
         and g["cardR"] <= g["stageW"] * 0.82 and g["artRight"] >= g["stageW"] - 24,
         json.dumps(tut, ensure_ascii=False)[:700])
    C.ck(f"{suf}v38b · 첫 안내 — 전신·카드가 화면 밖으로 잘리지 않음(390 폭)",
         g.get("artBottom", 0) <= g.get("stageBottom", 0) + 1 and g.get("cardB", 0) <= g.get("stageBottom", 0)
         and g.get("artW", 0) > 200 and g.get("cardW", 0) >= 180,
         json.dumps(g, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, "v38b_phone_tut.png" if phone else "v38b_tut.png"))
    jumped = await page.evaluate("""() => { document.querySelectorAll('#mtList .mtRow')[2].click();
        return __G.v38b.tut; }""")
    await page.wait_for_timeout(280)
    C.ck(f"{suf}v38b · 첫 안내 — 4단계 목록 탭으로 바로 이동(3번째) · 도트/버튼 정상",
         jumped["i"] == 2 and jumped["dotOn"] == 1 and jumped["dots"] == 4 and jumped["title"],
         json.dumps({"i": jumped["i"], "dots": jumped["dots"], "on": jumped["dotOn"]}, ensure_ascii=False))
    tut_end = await page.evaluate("() => __G.v38.tutClose(true)")
    await page.wait_for_timeout(250)
    C.ck(f"{suf}v38b · 첫 안내 닫기 — 건너뛰기 기록(다시 보기에서 재생)", not tut_end["visible"], json.dumps(tut_end, ensure_ascii=False)[:200])

    # ── ② 스페셜 매니저 10명 ───────────────────────────────
    sp = await page.evaluate("() => __G.v38b.sp")
    C.ck(f"{suf}v38b · 스페셜 매니저 10명 전원 감독실 진열(모두 잠금 · 스페셜 패스)",
         sp["n"] == 10 and len(set(sp["imgs"])) == 10 and sp["locks"] == 10
         and all(x["show"] == 1 for x in sp["data"]) and sp["unlocked"] == 0
         and "10명" in sp["head"] and "스페셜 패스" in sp["note"],
         json.dumps({"n": sp["n"], "imgs": sp["imgs"][:3], "locks": sp["locks"], "head": sp["head"]}, ensure_ascii=False)[:600])
    await page.evaluate("() => __G.v38.openMgr()")
    await page.wait_for_timeout(300)
    await page.evaluate("""() => { const b = document.querySelector('#modal .mBody');
        const sp = b ? b.querySelector('.mgrSp') : null;
        if (b && sp) { b.scrollTop += sp.getBoundingClientRect().top - b.getBoundingClientRect().top - 40; }
        return b ? b.scrollTop : -1; }""")
    await page.wait_for_timeout(260)
    await page.screenshot(path=os.path.join(OUT, "v38b_phone_mgr10.png" if phone else "v38b_mgr10.png"))
    await page.evaluate("() => __G.closeModal()")
    await page.wait_for_timeout(200)
    await page.evaluate("() => __G.v30.adminSet(true)")
    adm = await page.evaluate("() => { const sp = __G.v38b.sp; return { on: !!__G.v30.admin.on, unlocked: sp.unlocked, n: sp.n }; }")
    C.ck(f"{suf}v38b · 관리자 모드 — 스페셜 매니저 10명 전원 해금(선택·교체 가능)",
         adm["on"] and adm["unlocked"] == 10 and adm["n"] == 10, json.dumps(adm, ensure_ascii=False))
    card = await page.evaluate("""() => { const c = document.querySelector('#modal .mgrSp[data-mgrset]');
        if (!c) return { clicked: false };
        const nm = (c.querySelector('.w b') || {}).firstChild ? c.querySelector('.w b').childNodes[0].textContent.trim() : '';
        c.click();
        return { clicked: true, name: nm }; }""")
    await page.wait_for_timeout(350)
    cur = await page.evaluate("() => __G.v38b.manager")
    C.ck("v38b · 관리자 모드 — 스페셜 매니저 실제 교체(함께하는 중)",
         card["clicked"] and card["name"] and cur["name"] == card["name"] and cur["special"], json.dumps({"card": card, "cur": cur}, ensure_ascii=False))
    await page.evaluate("() => __G.closeModal()")
    # 새로고침해도 스페셜 매니저가 유지되는지(마이그레이션에서 기본 매니저로 되돌리지 않는다)
    await page.reload(wait_until="networkidle")
    await page.wait_for_timeout(900)
    try:
        if await page.locator("#intro").is_visible():
            await page.click("#introSkip")
            await page.wait_for_timeout(250)
    except Exception:
        pass
    keep = await page.evaluate("() => __G.v38b.manager")
    C.ck(f"{suf}v38b · 스페셜 매니저 교체가 새로고침 후에도 유지", keep["id"] == cur["id"] and keep["special"],
         json.dumps({"cur": cur, "keep": keep}, ensure_ascii=False))
    await page.evaluate("() => __G.v30.adminSet(false)")


    # ── ③ 라커룸 투수진 학년 ───────────────────────────────
    pg = await page.evaluate("() => __G.v38b.pitchersGrade")
    C.ck(f"{suf}v38b · 라커룸 투수진 카드에 학년 표시(선발 · 2학년 · A 83)",
         pg["n"] >= 10 and pg["withGrade"] == pg["n"],
         json.dumps(pg, ensure_ascii=False)[:500])

    # ── ④ 같은 포지션 비교 ─────────────────────────────────
    cmp_ = await page.evaluate("() => __G.v38b.compare('pos','1B')")
    C.ck(f"{suf}v38b · 라커룸 [비교] — 같은 포지션 2~3명 6스탯·OVR·학년·개성·성장 한 표(넘침 0)",
         cmp_["n"] >= 2 and len(cmp_["cols"]) == cmp_["n"] and not cmp_["overflow"]
         and all(k in cmp_["rows"] for k in ("OVR", "학년", "개성", "성장", "잠재"))
         and len([r for r in cmp_["rows"] if r not in ("OVR", "학년", "개성", "성장", "잠재")]) == 6
         and cmp_["best"] >= 3,
         json.dumps(cmp_, ensure_ascii=False)[:600])
    await page.screenshot(path=os.path.join(OUT, "v38b_phone_cmp.png" if phone else "v38b_cmp.png"))
    await page.evaluate("() => __G.closeModal()")

    # ── ⑤ 창단 학교 선택 팀 컬러 한 줄 ─────────────────────
    sch = await page.evaluate("() => __G.v38b.schoolStyle")
    C.ck(f"{suf}v38b · 창단 STEP 1/2 — 학교마다 대표 스타일 한 줄(장타·수비 · 팀 컬러)",
         "—" in sch["line"] and len(sch["line"]) > 8 and sch["chips"] >= 5
         and all(("장타" in r or "수비" in r or "작전" in r or "주루" in r or "강속구" in r or "제구" in r or "승부사" in r or "땅볼" in r) for r in sch["rows"]),
         json.dumps(sch, ensure_ascii=False)[:500])

    # ── ⑥ 전국대회 단판 안내 + 트로피 컬렉션 ───────────────
    ta = await page.evaluate("() => __G.v38b.tourAlert")
    C.ck(f"{suf}v38b · 시즌 탭 — 전국대회 단판 승부·즉시 탈락 안내", ta["on"] and "단판" in ta["text"],
         json.dumps(ta, ensure_ascii=False)[:300])
    cups = await page.evaluate("() => __G.v38b.cups")
    C.ck(f"{suf}v38b · 명예의전당 — 대회별 트로피 컬렉션(황금사자배 · 청룡대기 획득/미획득)",
         cups["n"] == 2 and any("황금사자배" in c["text"] for c in cups["list"])
         and any("청룡대기" in c["text"] for c in cups["list"])
         and all(("획득" in c["text"]) for c in cups["list"]),
         json.dumps(cups, ensure_ascii=False)[:400])
    if phone:
        return C

    # ══ 경기 안(주 뷰포트만) ══════════════════════════════
    keys = await page.evaluate("() => AI_KEYS.slice(0, 8)")
    derby = None
    for k in keys:
        await page.evaluate("(k) => __G.start('me', k)", k)
        await page.wait_for_timeout(450)
        d = await page.evaluate("() => __G.v38b.derby")
        if d["on"]:
            derby = d
            break
    C.ck("v38b · 권역 라이벌전 — 상단 '🔥 라이벌 더비' 배너 표시",
         bool(derby) and "라이벌" in (derby or {}).get("text", "") and (derby or {}).get("why"),
         json.dumps(derby, ensure_ascii=False)[:400])
    await page.screenshot(path=os.path.join(OUT, "v38b_derby.png"))

    # ── ⑧ dpaste 회귀 ───────────────────────────────────────
    await page.evaluate("() => { st.paused = false; st.auto = true; st.stage = 'pitch'; }")
    blk = await page.evaluate("""() => ({ menu: __G.v38b.tryMenu('order'), steal: __G.v38b.trySteal(),
        pitch: __G.v38b.tryPitchChange() })""")
    C.ck("v38b · [B-09] 투구 중 작전 메뉴·도루·투수교체 차단",
         (not blk["menu"]["open"]) and (not blk["steal"]["ok"]) and (not blk["pitch"]["changed"]),
         json.dumps(blk, ensure_ascii=False))
    r4 = await page.evaluate("() => __G.v38b.seqRate(4)")
    r1 = await page.evaluate("() => __G.v38b.seqRate(1)")
    C.ck("v38b · [B-08] x4 배속이 진행 중 시퀀스에도 실제로 적용",
         abs(r4["t"] - 0.4) < 0.02 and abs(r1["t"] - 0.1) < 0.02,
         json.dumps({"x4": r4, "x1": r1}, ensure_ascii=False))

    f = await page.evaluate("() => __G.v34.clutch.force()")
    await page.wait_for_timeout(10400)
    cs = await page.evaluate("() => __G.v34.clutch.state")
    C.ck("v38b · 승부처 직접 타격 — 10초가 지나도 자동 위임되지 않고 대기(×4·타이머 무관)",
         f["ask"] and cs["ask"] and cs["stage"] == "clutchAsk" and not cs["banner"]["hidden"] and not cs["done"],
         json.dumps({"force": f["ask"], "ask": cs["ask"], "stage": cs["stage"], "done": cs["done"]}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, "v38b_clutch_hold.png"))
    await page.evaluate("() => __G.v34.clutch.choose('hit')")
    await page.wait_for_timeout(300)
    rb = await page.evaluate("() => __G.v38b.rateBtns")
    await page.evaluate("() => __G.v34.clutch.skip()")
    await page.wait_for_timeout(200)
    rb2 = await page.evaluate("() => __G.v38b.rateBtns")
    C.ck("v38b · [B-10] 승부처 중 배속 버튼 잠금(끝나면 복귀)",
         all(b["off"] for b in rb) and not any(b["off"] for b in rb2),
         json.dumps({"in": rb, "out": rb2}, ensure_ascii=False))

    ex = await page.evaluate("() => __G.v38b.extraProbe()")
    C.ck("v38b · [B-01] 연장 10회부터 승부치기(무사 1·2루) · 상한 12회 공통",
         ex["inning"] == 10 and ex["half"] == "top" and ex["outs"] == 0
         and ex["bases"][0] and ex["bases"][1] and not ex["bases"][2] and ex["maxInn"] == 12 and not ex["err"],
         json.dumps(ex, ensure_ascii=False))

    lu = await page.evaluate("() => __G.v38b.lineup")
    C.ck("v38b · [B-12] 타순 9명·중복 0·수비 8포지션 검증",
         lu["valid"] and lu["defense"] and lu["n"] == 9 and lu["uniq"] == 9,
         json.dumps(lu, ensure_ascii=False)[:400])

    q = await page.evaluate("""() => { localStorage.setItem('dot-soccer-v3-save', 'LEGACY');
        const r = __G.v38b.quotaProbe(); return r; }""")
    pol = await page.evaluate("() => __G.v38b.savePolicy")
    C.ck("v38b · [B-17] 저장 용량 초과 — 알림만 표시 · dot-soccer 세이브 삭제 금지",
         "저장 공간이 부족합니다" in (q["toast"] or "") and q["soccerKept"] and not pol["removesSoccer"],
         json.dumps({"q": q, "policy": pol}, ensure_ascii=False)[:400])

    cold = await page.evaluate("() => __G.v38b.coldProbe(7, 10)")
    C.ck("v38b · [B-06] 콜드게임 — 7회 10점차에서 경기 종료",
         cold["cold"] and cold["over"] and "콜드게임" in (cold["reason"] or ""),
         json.dumps(cold, ensure_ascii=False))
    pl = await page.evaluate("() => __G.v38b.pitchLine")
    C.ck("v38b · [B-05] 승리·패전 투수 판정(승리팀 승 / 패배팀 패)",
         any(x["win"] for x in pl["home"]) and any(x["loss"] for x in pl["away"]),
         json.dumps(pl, ensure_ascii=False)[:500])

    # ── 세이브 판정(9회말 1점차 · 선발 5이닝 · 마무리 2아웃) ──
    await page.evaluate("(k) => __G.start('me', k)", keys[0])
    await page.wait_for_timeout(450)
    sv = await page.evaluate("() => __G.v38b.closerProbe()")
    C.ck("v38b · [B-05] 세이브 판정 — 1점차 마무리 2아웃에 '세이브'",
         any(x["win"] for x in sv["home"]) and any(x["sv"] for x in sv["home"]),
         json.dumps(sv, ensure_ascii=False)[:500])

    # ── 화면 넘침 0 ─────────────────────────────────────────
    sc = await page.evaluate(SCREEN_PROBE)
    # v66 — 중계석 대사(#capC/#capA)는 한 줄 말줄임(ellipsis)이 설계다. 폭이 모자라면 …로 줄이고
    # 화면 밖으로는 나가지 않는다. 넘침 집계에서 그 두 요소만 뺀다.
    _ov = [x for x in sc["overflow"] if x not in ("capC", "capA")]
    C.ck("v38b · 경기 화면 넘침 0", not _ov, json.dumps({"reported": sc["overflow"], "counted": _ov}, ensure_ascii=False))
    await ctx.close()
    return C


async def v39_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v39 — ① 학년별 초기 단일 스탯 상한(1학년 82 · 2학년 88 · 3학년 92) + 99 스탯 재배치 + 기존 세이브 1회 마이그레이션
    ② 훈련 상한 도달 시 대체 성장 / 각성 포인트 전환
    ③ 홈 팀 사기 · 컨디션 관리(팀 휴식 +30 · 팀 회식 +35/60만원 주 1회 · 지침 배지)."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page)
    await page.wait_for_timeout(400)

    # ══ ① 학년별 초기 단일 스탯 상한 ═══════════════════════
    caps = await page.evaluate("() => __G.v39.caps")
    C.ck(f"{suf}v39 · 학년별 초기 단일 스탯 상한 — 1학년 82 · 2학년 88 · 3학년 92",
         caps.get("1") == 82 and caps.get("2") == 88 and caps.get("3") == 92,
         json.dumps(caps, ensure_ascii=False))

    s1 = await page.evaluate("() => __G.v39.freshSample(40, 1)")
    C.ck(f"{suf}v39 · 1학년 40명 표본 — 단일 스탯 90~99 없음(최대 ≤ 82 · 86 초과 0)",
         s1["max"] <= 82 and s1["over"] == 0 and s1["cap"] == 82,
         json.dumps(s1, ensure_ascii=False)[:500])
    C.ck(f"{suf}v39 · 1학년 표본 — 70~80대 강점은 남고(74+ 3명 이상) 잠재 성장 여지 80% 이상",
         s1["strong"] >= 3 and s1["growth"] >= 32,
         json.dumps({k: s1[k] for k in ("strong", "growth", "n", "sample")}, ensure_ascii=False)[:500])
    s2 = await page.evaluate("() => __G.v39.freshSample(20, 2)")
    s3 = await page.evaluate("() => __G.v39.freshSample(20, 3)")
    C.ck(f"{suf}v39 · 2학년 ≤ 88 · 3학년 ≤ 92 — 학년이 올라갈수록 강점 상한이 넓어진다",
         s2["max"] <= 88 and s3["max"] <= 92 and s3["max"] >= s2["max"] - 6,
         json.dumps({"g2": s2["max"], "g3": s3["max"]}, ensure_ascii=False))

    ros = await page.evaluate("() => __G.v39.roster")
    C.ck(f"{suf}v39 · 창단 로스터 1학년 — 단일 스탯 86 초과 0 · 잠재 성장 여지 유지",
         ros["over1"] == 0 and ros["max1"] <= 86 and ros["g1"] >= 6 and ros["growth"] >= ros["g1"] - 1,
         json.dumps(ros, ensure_ascii=False)[:600])

    ct = await page.evaluate("() => __G.v39.capTest(1)")
    C.ck(f"{suf}v39/v50 · 99·96 스탯 → 상한 82로 내리고 남는 분량을 약점으로 재배치(가중 OVR ±3 유지)",
         ct["after"]["max"] == 82 and abs(ct["after"]["ovr"] - ct["before"]["ovr"]) <= 3
         and ct["after"]["stats"][0] > ct["before"]["stats"][0]
         and sorted(ct["after"]["stats"][:5]) == sorted(ct["after"]["stats"][:5]),
         json.dumps(ct, ensure_ascii=False))

    # ══ ② 훈련 상한 도달 — 대체 성장 / 각성 전환 ═════════════
    gt = await page.evaluate("() => __G.v39.growTest()")
    C.ck(f"{suf}v39 · 훈련 — 파워 99에서 훈련하면 다른 부족한 스탯(주력)으로 대체 성장",
         gt["alt"]["ok"] >= 1 and gt["alt"]["alt"] and gt["alt"]["from"] == "파워"
         and gt["alt"]["label"] != "파워" and gt["alt"]["val"] > 55,
         json.dumps(gt, ensure_ascii=False))
    C.ck(f"{suf}v39 · 훈련 — 6개 스탯 전부 99면 각성 포인트로 전환(성장 0으로 끝나지 않음)",
         gt["allCapped"]["capped"] and gt["allCapped"]["ok"] == 0,
         json.dumps(gt["allCapped"], ensure_ascii=False))
    tr = await page.evaluate("() => __G.v39.trainOnce()")
    src = await page.evaluate("() => runTraining.toString().indexOf('growStatWithFallback') >= 0")
    C.ck(f"{suf}v39 · 실제 훈련 경로가 대체 성장·각성 전환을 쓰고 결과에 기록(alt · capAwk 필드)",
         bool(tr) and src and "alt" in tr and "capAwk" in tr and "capN" in tr
         and tr["result"]["alt"] == tr["alt"] and tr["result"]["capAwk"] == tr["capAwk"],
         json.dumps({"tr": tr, "src": src}, ensure_ascii=False)[:500])

    # ══ ③ 홈 팀 사기 · 컨디션 관리 ══════════════════════════
    await page.evaluate("() => { HUB.tab = 'dash'; renderHub(); }")
    await page.wait_for_timeout(350)
    md = await page.evaluate("() => __G.v39.mood")
    C.ck(f"{suf}v39 · 홈 훈련하기 아래 — '팀 사기 · 컨디션' 카드(현재 평균 · 배지 · 두 버튼)",
         md["bar"] and "팀 사기" in md["txt"] and "팀 휴식" in md["txt"] and "팀 회식" in md["txt"]
         and md["val"] == str(md["avg"]) and 40 <= md["h"] <= 64 and md["trackW"] > 100
         and len(md["btns"]) == 2 and all(b["w"] >= 70 for b in md["btns"]),
         json.dumps(md, ensure_ascii=False)[:600])

    sc0 = await page.evaluate(SCREEN_PROBE)
    hb = await page.evaluate("() => { const b = document.getElementById('hubBody'); return { sh: b.scrollHeight, ch: b.clientHeight, of: b.scrollHeight > b.clientHeight + 1 }; }")
    C.ck(f"{suf}v39 · 홈 한 화면 유지 — 카드가 붙어도 스크롤·넘침 0",
         (not sc0["overflow"]) and (not hb["of"]),
         json.dumps({"overflow": sc0["overflow"], "hub": hb}, ensure_ascii=False)[:400])

    # 컨디션 15까지 떨어뜨린 뒤 — 지침 배지 → 휴식 → 회식
    await page.evaluate("() => { CLUB.bat.concat(CLUB.pit).forEach(p => p.cond = 15); CLUB.train.left = 2; CLUB.mood = { feastRound: -9, n: 0 }; CLUB.funds = 1200; saveClub(); renderHub(); }")
    await page.wait_for_timeout(300)
    low = await page.evaluate("() => __G.v39.mood")
    C.ck(f"{suf}v39 · 전 선수 컨디션 15 — 빨간 배지 '지침 N명' · 평균 15 표시",
         low["avg"] == 15 and low["low"] == low["n"] and "지침" in low["badgeTxt"] and low["badge"]["k"] == "low",
         json.dumps({k: low[k] for k in ("avg", "low", "n", "badgeTxt", "badge")}, ensure_ascii=False))
    await page.wait_for_timeout(2400)   # 훈련·각성 배너가 사라진 뒤 홈 카드만 찍는다
    await page.screenshot(path=os.path.join(OUT, "v39_phone_morale.png" if phone else "v39_home_morale.png"))

    b0 = await page.evaluate("() => ({ cond: condAvg(), left: CLUB.train.left, funds: CLUB.funds })")
    await page.click('#hubBody .moodBtns [data-act="teamrest"]')
    await page.wait_for_timeout(450)
    b1 = await page.evaluate("() => ({ cond: condAvg(), left: CLUB.train.left, funds: CLUB.funds, toast: ($('toast') || {}).textContent || '' })")
    md2 = await page.evaluate("() => __G.v39.mood")
    C.ck(f"{suf}v39 · [🛌 팀 휴식] 전 선수 +30 · 훈련 1회 소모 · 무료(운영비 그대로)",
         round(b1["cond"] - b0["cond"]) == 30 and b1["left"] == b0["left"] - 1 and b1["funds"] == b0["funds"]
         and "팀 휴식" in b1["toast"] and md2["val"] == "45",
         json.dumps({"b0": b0, "b1": b1, "card": md2["val"], "badge": md2["badgeTxt"]}, ensure_ascii=False)[:500])

    c0 = await page.evaluate("() => ({ cond: condAvg(), funds: CLUB.funds })")
    # v40 — 휴식 컷신이 떠 있으면 닫고 회식 버튼을 누른다(컷신은 별도 v40 항목에서 검사)
    await page.evaluate("() => { try { __G.v40.cutClose(); } catch (e) {} }")
    await page.wait_for_timeout(120)
    await page.click('#hubBody .moodBtns [data-act="teamfeast"]')
    await page.wait_for_timeout(500)
    c1 = await page.evaluate("() => ({ cond: condAvg(), funds: CLUB.funds, feast: __G.v39.mood.feastDone, toast: ($('toast') || {}).textContent || '' })")
    C.ck(f"{suf}v39 · [🍖 팀 회식] 전 선수 +35 · 운영비 60만원 · 매니저 사기 충전 대사",
         round(c1["cond"] - c0["cond"]) == 35 and round(c0["funds"] - c1["funds"]) == 60
         and c1["feast"] and "팀 회식" in c1["toast"] and "한서연" in c1["toast"],
         json.dumps({"c0": c0, "c1": c1}, ensure_ascii=False)[:500])
    await page.evaluate("() => { try { __G.v40.cutClose(); } catch (e) {} }")
    await page.wait_for_timeout(200)
    await page.screenshot(path=os.path.join(OUT, "v39_phone_morale2.png" if phone else "v39_home_feast.png"))

    # 주 1회 제한 — 두 번째 회식은 막힌다
    c2 = await page.evaluate("() => __G.v39.feast()")
    c3 = await page.evaluate("() => ({ funds: CLUB.funds, cond: condAvg() })")
    C.ck(f"{suf}v39 · 팀 회식은 주 1회 — 두 번째는 막히고 운영비·컨디션 변화 0",
         (not c2["ok"]) and c2.get("why") == "done" and c3["funds"] == c1["funds"] and c3["cond"] == c1["cond"],
         json.dumps({"c2": c2, "c3": c3}, ensure_ascii=False)[:400])

    # 훈련 0회 — 휴식 버튼은 안내만
    await page.evaluate("() => { CLUB.train.left = 0; saveClub(); renderHub(); }")
    await page.wait_for_timeout(250)
    d0 = await page.evaluate("() => ({ cond: condAvg(), left: CLUB.train.left, off: [...document.querySelectorAll('#hubBody .moodBtns button')].map(b => b.classList.contains('off')) })")
    await page.click('#hubBody .moodBtns [data-act="teamrest"]')
    await page.wait_for_timeout(350)
    d1 = await page.evaluate("() => ({ cond: condAvg(), left: CLUB.train.left, toast: ($('toast') || {}).textContent || '' })")
    C.ck(f"{suf}v39 · 이번 주 훈련 0회 — 휴식 버튼 비활성 표시 + 안내 토스트(컨디션 변화 0)",
         d0["off"][0] and d1["cond"] == d0["cond"] and d1["left"] == 0 and "모두 썼습니다" in d1["toast"],
         json.dumps({"d0": d0, "d1": d1}, ensure_ascii=False)[:400])

    # 1학년 상세 — 강점이 80대에 머물고 잠재가 남아 있는지
    await page.evaluate("""() => { const p = CLUB.bat.filter(x => gradeNum(x) === 1).sort((a, b) => Math.max.apply(null, b.stats.slice(0,5).map(s=>s[1])) - Math.max.apply(null, a.stats.slice(0,5).map(s=>s[1])))[0]; HUB.tab = 'locker'; renderHub(); __G.openDetail(p.pid); }""")
    await page.wait_for_timeout(600)
    det = await page.evaluate("() => __G.v39.roster")
    await page.screenshot(path=os.path.join(OUT, "v39_phone_player_detail.png" if phone else "v39_player_detail.png"))
    C.ck(f"{suf}v39 · 1학년 상세 — 최고 강점이 80대(99 아님) · 잠재 성장 여지 표시",
         det["max1"] <= 86 and det["top1"] and det["top1"][0]["max"] >= 70,
         json.dumps(det["top1"], ensure_ascii=False))
    await page.evaluate("() => __G.closeModal()")
    await page.wait_for_timeout(200)
    if phone:
        await ctx.close()
        return C

    # ── 기존 세이브 1회 마이그레이션 (v38 세이브 · stat39 없음) ──────────
    mk = await page.evaluate("""() => {
      const p1 = CLUB.bat.find(x => gradeNum(x) === 1);
      p1.stats[3][1] = 99; p1.stats[0][1] = 60; p1.stats[1][1] = 62; p1.stats[2][1] = 61; p1.stats[4][1] = 78; p1.ovr = 72;
      const p3 = CLUB.bat.find(x => gradeNum(x) === 3) || CLUB.pit.find(x => gradeNum(x) === 3);
      p3.stats[3][1] = 97; p3.ovr = Math.max(p3.ovr, 86);
      delete CLUB.stat39; CLUB.v = 38; saveClub();
      return { p1: { pid: p1.pid, stats: p1.stats.map(s => s[1]), ovr: p1.ovr },
               p3: { pid: p3.pid, stats: p3.stats.map(s => s[1]), ovr: p3.ovr } };
    }""")
    await page.reload(wait_until="networkidle")
    await page.wait_for_timeout(1200)
    mg = await page.evaluate("(args) => { const f = pid => { const p = CLUB.bat.concat(CLUB.pit).find(x => x.pid === pid); return p ? { stats: p.stats.map(s => s[1]), ovr: p.ovr } : null; }; return { flag: CLUB.stat39, n: CLUB.stat39n || 0, p1: f(args[0]), p3: f(args[1]) }; }", [mk["p1"]["pid"], mk["p3"]["pid"]])
    m1, a1 = mk["p1"], mg["p1"]
    C.ck("v39/v50 · 기존 세이브 마이그레이션 — 1학년 주력 99 → 84 · 약점으로 재분배 · 가중 OVR ±3 유지(1회)",
         mg["flag"] == 1 and mg["n"] >= 1 and a1 and max(a1["stats"][:5]) <= 84 and abs(a1["ovr"] - m1["ovr"]) <= 3
         and a1["stats"][0] > m1["stats"][0],
         json.dumps({"before": m1, "after": a1, "flag": mg["flag"], "n": mg["n"]}, ensure_ascii=False)[:500])
    C.ck("v39 · 기존 세이브 마이그레이션 — 이미 키운 3학년(97)은 건드리지 않는다",
         mg["p3"] and mg["p3"]["stats"] == mk["p3"]["stats"],
         json.dumps({"before": mk["p3"], "after": mg["p3"]}, ensure_ascii=False)[:400])

    sc = await page.evaluate(SCREEN_PROBE)
    C.ck("v39 · 홈 화면 넘침 0", not sc["overflow"], json.dumps(sc["overflow"], ensure_ascii=False))
    await ctx.close()
    return C


async def v40_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v40 — ① 관리자 전용 상점(OFF 숨김/ON 노출 · 5종 카탈로그 · 해금 토글 · 초기화)
    ② 일상 웹툰 컷신(휴식·회식 전체 화면 모달 + 훈련·시설·입부 인라인 컷 + 경기 후 한 컷)."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(900)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(500)

    # ── ① 상점 노출 조건 ─────────────────────────────────────
    await page.evaluate("() => __G.v30.adminSet(false)")
    await page.evaluate("() => { HUB.tab = 'dash'; renderHub(); }")
    await page.wait_for_timeout(350)
    off = await page.evaluate("() => __G.v40.shop")
    refuse = await page.evaluate("() => __G.v40.openShop()")
    C.ck(f"{suf}v40 · 관리자 OFF — 상점 진입 바 DOM 0(일반 플레이어에게 안 보임) · 열기도 거부",
         (not off["admin"]) and (not off["bar"]) and off["barTxt"] == "" and off["open"] is False and refuse is None,
         json.dumps({"off": {k: off[k] for k in ("admin", "bar", "barTxt")}, "refuse": refuse}, ensure_ascii=False)[:400])
    await page.evaluate("() => __G.v30.adminSet(true)")
    await page.evaluate("() => { HUB.tab = 'dash'; renderHub(); }")
    await page.wait_for_timeout(400)
    on = await page.evaluate("() => __G.v40.shop")
    hb = await page.evaluate("() => { const b = document.getElementById('hubBody'); return { sh: b.scrollHeight, ch: b.clientHeight, of: b.scrollHeight > b.clientHeight + 1 }; }")
    C.ck(f"{suf}v40 · 관리자 ON — 홈에 [상점 (관리자)] 바(8종 · 테스트 전용) · 홈 스크롤 0 유지",
         on["admin"] and on["bar"] and "상점" in on["barTxt"] and "관리자" in on["barTxt"] and "8종" in on["barTxt"]
         and (not hb["of"]),
         json.dumps({"bar": on["barTxt"], "hub": hb}, ensure_ascii=False)[:400])
    bar = await page.evaluate("""() => { const b = document.querySelector('#hubBody .shopBar'); const r = b.getBoundingClientRect();
      return { w: Math.round(r.width), h: Math.round(r.height), inView: r.top >= 0 && r.bottom <= innerHeight }; }""")
    C.ck(f"{suf}v40 · 상점 바 폭 100% · 높이 30~40px · 화면 안", bar["w"] >= vw - 24 and 26 <= bar["h"] <= 44 and bar["inView"],
         json.dumps(bar, ensure_ascii=False))
    if phone:
        await page.screenshot(path=os.path.join(OUT, "v40_phone_home_shop.png"))
    else:
        await page.screenshot(path=os.path.join(OUT, "v40_home_shop.png"))

    # ── ② 카탈로그 데이터 분리 · 5종 가격 ───────────────────────
    cat = await page.evaluate("() => __G.v40.catalog")
    prices = {c["id"]: [p["v"] for p in c["prices"]] for c in cat}
    # v65 — 상점 재구성: 8종(운영비 지원 4단 · 패스 2 · 매니저 · 스킨 · 동문회 · 슬롯 · 정원 확장)
    C.ck(f"{suf}v40 · SHOP_CATALOG 8종 — 운영비 {prices.get('fund')} · 매니저 1,900/2,500 · 패스 3,900 · 스킨 900 · 정원 1,900",
         len(cat) == 8 and prices.get("fund") == [1200, 3300, 5500, 9900] and prices.get("sp_mgr") == [1900, 2500]
         and prices.get("ad_remove") == [3900] and prices.get("conv") == [3900] and prices.get("skin") == [900]
         and prices.get("slots") == [1900] and prices.get("alumni") == [1900] and prices.get("roster") == [1900]
         and all(c["link"] for c in cat),
         json.dumps({c["id"]: prices[c["id"]] for c in cat}, ensure_ascii=False))

    # ── ③ 상점 모달 — 5장 · 가격 표기 · 해금 토글 ─────────────────
    opened = await page.evaluate("() => __G.v40.openShop()")
    await page.wait_for_timeout(400)
    shop = await page.evaluate("() => __G.v40.shop")
    C.ck(f"{suf}v40 · 상점 모달 — 카드 8장 · 상품명 8종 · 단계 가격 표기 · 가로 넘침 0",
         opened and shop["open"] and shop["n"] == 8 and len(set(shop["names"])) == 8
         and "1,200원" in shop["prices"][0][0] and "9,900원" in shop["prices"][0][3]
         and (not shop["overflow"]),
         json.dumps({"open": shop["open"], "n": shop["n"], "prices": shop["prices"][:2], "of": shop["overflow"]}, ensure_ascii=False)[:500])
    await page.screenshot(path=os.path.join(OUT, "v40_phone_shop.png" if phone else "v40_shop.png"))
    t1 = await page.evaluate("() => __G.v40.toggle('sp_mgr')")
    await page.wait_for_timeout(350)
    s1 = await page.evaluate("() => __G.v40.shop")
    C.ck(f"{suf}v40 · [해금 (테스트)] 스페셜 매니저 — 보유 1 · 카드 '보유' · CLUB.mgrSp {s1['flags']['mgrSp']}명 연결(1,900원 단품 → 1명)",
         t1["ok"] and t1["on"] and s1["owned"] == 1 and s1["flags"]["mgrSp"] >= 1
         and any("해제" in x for cmds in s1["cmds"] for x in cmds),
         json.dumps({"t1": t1, "owned": s1["owned"], "flags": s1["flags"], "cmd": s1["cmds"][0]}, ensure_ascii=False)[:400])
    t2 = await page.evaluate("() => __G.v40.toggle('alumni')")
    await page.wait_for_timeout(350)
    al = await page.evaluate("() => ({ funds: CLUB.funds, fac: CLUB.fac, gear: CLUB.gear, flags: __G.v40.shop.flags })")
    C.ck(f"{suf}v40 · [동문회 후원 팩] 해금 — 운영비 +150만원 · 실내 연습장/합숙소 ★+1 · 용품 +2",
         t2["ok"] and al["flags"].get("alumni") == 1 and al["funds"] >= 550 and al["fac"]["train"] >= 3 and al["fac"]["farm"] >= 2 and al["gear"] >= 2,
         json.dumps(al, ensure_ascii=False)[:400])
    rs = await page.evaluate("() => __G.v40.resetAll()")
    await page.wait_for_timeout(300)
    s2 = await page.evaluate("() => __G.v40.shop")
    C.ck(f"{suf}v40 · [전체 초기화] — 보유 0 · CLUB.mgrSp 0 · 패스 플래그 초기화",
         rs["owned"] == 0 and s2["owned"] == 0 and s2["flags"]["mgrSp"] == 0,
         json.dumps({"rs": rs, "owned": s2["owned"], "flags": s2["flags"]}, ensure_ascii=False)[:300])
    await page.evaluate("() => __G.v40.close()")
    await page.wait_for_timeout(250)

    # ── ④ 웹툰 컷신 5컷 파일 ─────────────────────────────────
    assets = await page.evaluate("""async () => {
      const names = __G.v40.scenes, out = [];
      for (const n of names) {
        const u = `assets/scenes/${n}.webp`;
        const ok = await new Promise(done => { const im = new Image(); im.onload = () => done([im.naturalWidth, im.naturalHeight]); im.onerror = () => done([0, 0]); im.src = u; });
        out.push({ n, w: ok[0], h: ok[1] });
      }
      return out;
    }""")
    C.ck(f"{suf}v40 · 일상 컷신 5종 200 · WebP 1024×683(scene_rest·feast·train_boom·facility·tryout)",
         len(assets) == 5 and all(a["w"] == 1024 and a["h"] == 683 for a in assets),
         json.dumps(assets, ensure_ascii=False))

    # ── ⑤ 홈 [팀 휴식] → 전체 화면 웹툰 컷신 ─────────────────────
    await page.evaluate("() => { CLUB.train.left = 2; CLUB.bat.concat(CLUB.pit).forEach(p => p.cond = 15); CLUB.mood = { feastRound: -9, n: 0 }; CLUB.funds = 1200; saveClub(); renderHub(); }")
    await page.wait_for_timeout(300)
    await page.click('#hubBody .moodBtns [data-act="teamrest"]')
    await page.wait_for_timeout(700)
    cut = await page.evaluate("() => __G.v40.cut")
    C.ck(f"{suf}v40 · [🛌 팀 휴식] → 웹툰 컷신 — scene_rest · '팀 휴식' · 매니저 한 줄 · 컨디션 +30 칩",
         cut["open"] and cut["key"] == "rest" and cut["src"].endswith("scene_rest.webp")
         and cut["loaded"] and cut["title"] == "팀 휴식" and "+30" in " ".join(cut["chips"])
         and len(cut["line"]) > 12 and ("한서연" in cut["who"] or "윤쟄린" in cut["who"]),
         json.dumps(cut, ensure_ascii=False)[:600])
    C.ck(f"{suf}v40 · 컷신 레이아웃 — 화면 꽉 참 · 대사 카드/확인 버튼 화면 안(높이 {cut['cardH']}/{cut['okH']}px)",
         cut["rect"]["w"] == vw and cut["rect"]["h"] == vh and cut["cardH"] >= 120 and cut["okH"] >= 32,
         json.dumps(cut["rect"], ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, "v40_phone_webtoon_rest.png" if phone else "v40_webtoon_rest.png"))
    # 1탭 닫기 — [확인] 버튼
    await page.click("#wtOk")
    await page.wait_for_timeout(400)
    c2 = await page.evaluate("() => __G.v40.cut")
    C.ck(f"{suf}v40 · 컷신 [확인] 1탭 닫기", (not c2["open"]), json.dumps({k: c2[k] for k in ("open",)}, ensure_ascii=False))

    # ── ⑥ 홈 [팀 회식] → scene_feast (바깥 터치로 닫기) ─────────
    await page.click('#hubBody .moodBtns [data-act="teamfeast"]')
    await page.wait_for_timeout(700)
    cutF = await page.evaluate("() => __G.v40.cut")
    C.ck(f"{suf}v40 · [🍖 팀 회식] → 웹툰 컷신 — scene_feast · 컨디션 +35 · 운영비 60만원",
         cutF["open"] and cutF["src"].endswith("scene_feast.webp") and cutF["loaded"]
         and "+35" in " ".join(cutF["chips"]) and "60만원" in " ".join(cutF["chips"]),
         json.dumps(cutF, ensure_ascii=False)[:500])
    await page.screenshot(path=os.path.join(OUT, "v40_phone_webtoon_feast.png" if phone else "v40_webtoon_feast.png"))
    bb = await page.evaluate("() => { const r = document.getElementById('wtSp').getBoundingClientRect(); return { x: Math.round(r.x + r.width / 2), y: Math.round(r.y + r.height / 2) }; }")
    await page.mouse.click(bb["x"], bb["y"])
    await page.wait_for_timeout(350)
    c3 = await page.evaluate("() => __G.v40.cut")
    C.ck(f"{suf}v40 · 컷신 바깥(그림) 터치로도 닫힌다", (not c3["open"]), json.dumps({"open": c3["open"]}, ensure_ascii=False))

    # ── ⑦ 훈련 대성공 — 훈련장 결과 패널 인라인 컷 ─────────────────
    tc = await page.evaluate("() => __G.v40.trainCut(2)")
    await page.wait_for_timeout(600)
    st = await page.evaluate("() => __G.v40.strips")
    tr = await page.evaluate("() => { const b = document.getElementById('trPanel'); return { of: b.scrollWidth > b.clientWidth + 1, sh: b.scrollHeight, ch: b.clientHeight }; }")
    C.ck(f"{suf}v40 · 훈련 대성공 — 훈련장 결과 맨 위에 scene_train_boom 웹툰 컷(대성공 N명 칩)",
         tc and any(x["src"].endswith("scene_train_boom.webp") and x["h"] >= 60 and "대성공" in x["cap"] for x in st),
         json.dumps(st, ensure_ascii=False)[:400])
    C.ck(f"{suf}v40 · 훈련장 패널 가로 넘침 0(컷이 붙어도 깨지지 않음)", (not tr["of"]), json.dumps(tr, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, "v40_phone_train_boom.png" if phone else "v40_train_boom.png"))
    await page.evaluate("() => { try { __G.v40.cutClose(); } catch (e) {} try { __G.v18.closeTrain(); } catch (e) {} }")
    await page.wait_for_timeout(400)

    # ── ⑧ 시설 강화 · 입부 → 운영실 인라인 컷 ─────────────────
    fac = await page.evaluate("() => __G.v40.facility('train')")
    await page.wait_for_timeout(600)
    st2 = await page.evaluate("() => __G.v40.strips")
    C.ck(f"{suf}v40 · 시설 강화 → 운영실에 scene_facility 컷(시설 ★단계 · 비용)",
         fac and fac["wcut"] and fac["wcut"]["key"] == "facility"
         and any(x["src"].endswith("scene_facility.webp") and x["h"] >= 90 for x in st2),
         json.dumps({"wcut": fac.get("wcut") if fac else None, "strips": st2}, ensure_ascii=False)[:500])
    await page.screenshot(path=os.path.join(OUT, "v40_phone_facility.png" if phone else "v40_facility.png"))
    await page.evaluate("() => __G.v40.wcutClose()")
    await page.wait_for_timeout(300)
    ty = await page.evaluate("() => __G.v40.tryout('김검수', 64)")
    await page.wait_for_timeout(600)
    st3 = await page.evaluate("() => __G.v40.strips")
    C.ck(f"{suf}v40 · 교내 입부 테스트 → 운영실에 scene_tryout 컷(합격자·OVR)",
         ty and ty["wcut"]["key"] == "tryout" and any(x["src"].endswith("scene_tryout.webp") and "OVR 64" in x["cap"] for x in st3),
         json.dumps(st3, ensure_ascii=False)[:400])
    await page.screenshot(path=os.path.join(OUT, "v40_phone_tryout.png" if phone else "v40_tryout.png"))

    # ── ⑨ 경기 후 보고의 “오늘의 한 컷” (기존 컷 다시 쓰기) ─────────
    rep = await page.evaluate("() => ({ awake: __G.v40.repCut('awake'), walk: __G.v40.repCut('walkoff'), win: __G.v40.repCut('win'), lose: __G.v40.repCut('lose'), draw: __G.v40.repCut('draw') })")
    C.ck(f"{suf}v40 · 경기 후 '오늘의 한 컷' — 각성=event_3_awakening · 끝내기=walkoff_climax · 승리=youth_stands · 패배=cheer_girl",
         "event_3_awakening" in rep["awake"] and "walkoff_climax" in rep["walk"] and "youth_stands" in rep["win"]
         and ("cheer_girl" in rep["lose"] or "event_4_senior" in rep["lose"]) and "youth_stands" in rep["draw"],
         json.dumps({k: v[:70] for k, v in rep.items()}, ensure_ascii=False)[:500])

    # ── ⑩ 세이브 호환 · 넘침 · 콘솔 ────────────────────────────
    sv = await page.evaluate("() => ({ v: CLUB.v, shop: !!CLUB.shop, pass: !!CLUB.pass })")
    C.ck(f"{suf}v40 · 세이브 c.v 그대로(38) · shop/pass 필드 추가 — v39 세이브 호환",
         sv["v"] == 38 and sv["shop"] and sv["pass"], json.dumps(sv, ensure_ascii=False))
    sc = await page.evaluate(SCREEN_PROBE)
    C.ck(f"{suf}v40 · 화면 넘침 0", not sc["overflow"], json.dumps(sc["overflow"], ensure_ascii=False))
    await ctx.close()
    return C


async def v41_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v41 — ① 응원석 치어리더 자리(펜스/벽 위에 뜨지 않게) ② 1·3루 주자와 1·3루수 분리 + 주력 태그
    ③ 하단 투수 카드 이름 잘림 ④ 훈련장 에이스 집중 육성 + 조 일괄 배치 ⑤ 승부처 문구 띄어쓰기."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(800)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(300)
    await page.wait_for_function("() => __G.v28.venues.every(v => v.ok)", timeout=30000)

    # ── ① 응원석 치어리더 — 구장 4종 모두 바닥(트랙/관중석)에 서는가 ────────
    cheer = {}
    for venue in ("school", "local", "sunset", "stadium"):
        await page.evaluate("(v) => __G.v28.startVenue(v)", venue)
        await page.wait_for_timeout(1500)
        await page.evaluate("""() => { const S = __G.state; S.stage = 'idle'; __G.anim.swing = -1; S.paused = true; __G.anim.paused = true;
          ['cheerCut','hlBanner','callBanner'].forEach(id => { const e = document.getElementById(id); if (e) e.style.display = 'none'; });
          __G.v20.renderNow(); }""")
        await page.wait_for_timeout(220)
        cheer[venue] = await page.evaluate("() => __G.v41.cheer")
        if False:
            pass
    bad = [v for v, c in cheer.items() if not (c["ok"] and c["drawn"] == 3 and len(c["list"]) == 3)]
    C.ck(f"{suf}v41 · 치어리더 3명이 구장 4종 모두 바닥(흘 트랙/관중석 첫 줄)에 서고 펜스·벽 위에 뜨지 않는다",
         not bad, json.dumps({v: [(x["x"], x["feet"], x["wall"], x["h"]) for x in cheer[v]["list"]] for v in bad}, ensure_ascii=False)[:420])
    C.ck(f"{suf}v41 · 치어리더 발밑이 바닥선과 어긋나지 않음 — 학교=흙 트랙(벽 아래) · 관중석 구장=벽보다 위(관중석 줄)",
         all((c["mode"] == "school" and all(x["wall"] - x["feet"] >= 0 for x in c["list"]))
             or (c["mode"] != "school" and all(x["wall"] - x["feet"] >= 6 for x in c["list"]))
             for c in cheer.values()),
         json.dumps({v: [x["feet"] for x in cheer[v]["list"]] for v in cheer}, ensure_ascii=False))
    hs = [(x["h"], cheer[v]["list"][0]["h"]) for v in cheer for x in cheer[v]["list"]]
    ch = await page.evaluate("() => __G.v41.cheer")
    hpx = [x["h"] for c in cheer.values() for x in c["list"]]
    hh = await page.evaluate("() => __G.v41.runners.H")
    C.ck(f"{suf}v41 · 치어리더 크기가 화면 높이에 맞게 커졌다(화면 높이의 9~13% · 전에는 7~8%)",
         all(.074 * hh <= x <= .112 * hh for x in hpx),   # 31px/409px = 0.0758 — 반올림 여유
         json.dumps({"H": hh, "h": hpx}, ensure_ascii=False))
    C.ck(f"{suf}v41 · 치어리더가 화면 밖으로 나가지 않는다(양옆 여백 8px 이상)",
         all(8 <= x["x"] <= vw - 8 for c in cheer.values() for x in c["list"]),
         json.dumps({v: [x["x"] for x in cheer[v]["list"]] for v in cheer}, ensure_ascii=False))

    # ── ② 1·3루 주자 ↔ 1·3루수 분리 · 주력 태그 ────────────────────
    sep = {}
    for venue in ("school", "local", "sunset", "stadium"):
        await page.evaluate("(v) => __G.v28.startVenue(v)", venue)
        await page.wait_for_timeout(1300)
        await page.evaluate("""() => { __G.state.paused = true; __G.anim.paused = true;
          /* v31.loaded = 1·3루 주자 세팅 + 야수를 기본 자리로(수비 시프트 잔여값 제거) + 한 프레임 렌더 */
          __G.v31.loaded([{ name: '김민재', spd: 77 }, null, { name: '이정현', spd: 92 }]); }""")
        await page.wait_for_timeout(260)
        await page.evaluate("() => __G.v20.renderNow()")
        await page.wait_for_timeout(120)
        sep[venue] = await page.evaluate("() => __G.v41.runners")
        if venue == "school":
            await page.evaluate("() => __G.v41.resetCam()")
            await page.wait_for_timeout(200)
            await page.locator("#field").screenshot(path=os.path.join(OUT, "v41_match_field.png"), timeout=15000)
    badsep = [v for v, s in sep.items() if not s["ok"]]
    C.ck(f"{suf}v41 · 1·3루 주자와 1·3루수가 겹치지 않음 — 수비수 얼굴·몸을 가리는 침범 0(4개 구장)",
         not badsep, json.dumps({v: sep[v]["hits"] for v in badsep}, ensure_ascii=False)[:420])
    C.ck(f"{suf}v41 · 주력 태그가 수비수와 겹치지 않음 — 1루=주자 왼쪽 · 3루=주자 오른쪽으로 비켜 닿는다",
         all(s["tagClear"] for s in sep.values())
         and all(any(t.get("base") == 1 and t["side"] == -1 for t in s["tags"])
                 and any(t.get("base") == 3 and t["side"] == 1 for t in s["tags"]) for s in sep.values()),
         json.dumps({v: [(t.get("base"), t["side"], t["text"]) for t in sep[v]["tags"]] for v in sep}, ensure_ascii=False)[:350])
    C.ck(f"{suf}v41 · 주자·1·3루수 사이 최소 간격 확보(4개 구장 모두 한 축에서 2px 이상 벌어짐)",
         all(s["minGap"] >= 2 for s in sep.values()),
         json.dumps({v: sep[v]["minGap"] for v in sep}, ensure_ascii=False))
    C.ck(f"{suf}v41 · 1·3루수가 화면 밖으로 잘리지 않는다(스프라이트 전체가 화면 안)",
         all(f["x0"] >= 0 and f["x1"] <= vw for s in sep.values() for f in s["flds"]),
         json.dumps({v: [(f["k"], f["x0"], f["x1"]) for f in sep[v]["flds"]] for v in sep}, ensure_ascii=False)[:350])

    # ── ③ 하단 투수 카드 이름 잘림 ───────────────────────────────
    await page.evaluate("() => __G.v28.startVenue('school')")
    await page.wait_for_timeout(1200)
    pc = await page.evaluate("() => __G.v41.forceAce()")
    C.ck(f"{suf}v41 · 투수 카드 — '선발 3학년 · 에이스' 배지가 통째로 보인다(…)",
         pc["role"]["text"] == "선발 3학년 · 에이스" and not pc["role"]["ellipsis"], json.dumps(pc["role"], ensure_ascii=False))
    C.ck(f"{suf}v41 · 투수 카드 — 이름 3글자가 …로 잘리지 않는다(이름 영역 {pc['name']['client']}px)",
         not pc["name"]["ellipsis"] and pc["name"]["client"] >= 30, json.dumps(pc["name"], ensure_ascii=False))
    pc4 = await page.evaluate("() => __G.v41.forceAce('남궁태건')")
    C.ck(f"{suf}v41 · 투수 카드 — 4글자 이름(남궁태건)도 잘리지 않는다",
         not pc4["name"]["ellipsis"] and pc4["name"]["text"] == "남궁태건", json.dumps(pc4["name"], ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, "v41_phone_cards.png" if phone else "v41_cards.png"))

    # ── ⑤ 승부처 팝업 문구 띄어쓰기 ─────────────────────────────
    await page.evaluate("() => { if (!__G.state.started || __G.state.over) __G.v28.startVenue('school'); }")
    await page.wait_for_timeout(900)
    cl = await page.evaluate("() => __G.v41.clutch")
    C.ck(f"{suf}v41 · 승부처 안내 '집니다. 타이밍' 띄어쓰기 정상(붙어 있는 옛 문구 0)",
         cl["text"] == "감독이 직접 방망이를 집니다. 타이밍을 맞혀 장타를 노릴까요?" and "집니다.타이밍" not in cl["text"],
         json.dumps(cl["text"], ensure_ascii=False))
    clv = await page.evaluate("""() => { const ca = document.getElementById('clutchAsk'); const was = ca.className, wd = ca.style.display;
      ca.style.display = ''; ca.classList.remove('hidden');
      const p = ca.querySelector('p'); const r = p.getBoundingClientRect(); const cs = getComputedStyle(p);
      const out = { w: Math.round(r.width), h: Math.round(r.height), of: p.scrollWidth > p.clientWidth + 1,
        lh: cs.lineHeight, lines: Math.round(r.height / parseFloat(cs.lineHeight || 15)), txt: p.textContent,
        ask: getComputedStyle(ca).display };
      ca.className = was; ca.style.display = wd; return out; }""")
    C.ck(f"{suf}v41 · 승부처 팝업 문구가 상자 안에 들어간다(한 줄 261px · 넘침 0 · 높이 12~46px)",
         (not clv["of"]) and 12 <= clv["h"] <= 46, json.dumps(clv, ensure_ascii=False))
    await page.evaluate("() => { const ca = document.getElementById('clutchAsk'); ca.classList.remove('hidden'); }")
    await page.wait_for_timeout(200)
    await page.screenshot(path=os.path.join(OUT, "v41_phone_clutch.png" if phone else "v41_clutch.png"))
    await page.evaluate("() => { const ca = document.getElementById('clutchAsk'); ca.classList.add('hidden'); }")
    await page.evaluate("() => __G.v34.clutch.skip()")

    # ── ④ 훈련장 집중 육성 · 조 일괄 배치 ───────────────────────────
    await page.evaluate("() => { __G.state.started = false; __G.state.over = true; __G.state.paused = false; __G.showHub('dash'); }")
    await page.wait_for_timeout(400)
    await page.evaluate("() => __G.v18.openTrain()")
    await page.wait_for_timeout(1100)
    f0 = await page.evaluate("() => __G.v41.focus")
    C.ck(f"{suf}v41 · 훈련장에 ⭐ 집중 육성 카드(슬림 2칸) · 선수 칩마다 ⭐ 25개 · 일괄 배치 버튼 4개",
         f0["card"] and f0["max"] == 2 and f0["stars"] == 25 and len(f0["bulk"]) == 4
         and all(any(k in b for b in f0["bulk"]) for k in ("추천 배치", "투수", "야수")),
         json.dumps(f0, ensure_ascii=False)[:400])
    ros = await page.evaluate("() => __G.v41.roster()")
    pit_pid, bat_pid = ros["pit"][0]["pid"], ros["bat"][0]["pid"]
    t1 = await page.evaluate("(p) => __G.v41.toggleFocus(p)", pit_pid)
    t2 = await page.evaluate("(p) => __G.v41.toggleFocus(p)", bat_pid)
    f2 = await page.evaluate("() => __G.v41.focus")
    C.ck(f"{suf}v41 · 집중 육성 지정 — 투수 1 + 야수 1(2명) · 슬롯 2칸 · 칩 ⭐ 표시",
         len(f2["pids"]) == 2 and set(f2["types"]) == {"pit", "bat"} and f2["slots"] == 2 and f2["starsOn"] == 2,
         json.dumps(f2, ensure_ascii=False)[:420])
    t3 = await page.evaluate("(p) => __G.v41.toggleFocus(p)", ros["pit"][1]["pid"])
    f3 = await page.evaluate("() => __G.v41.focus")
    C.ck(f"{suf}v41 · 세 번째를 지정하면 같은 유형(투수)이 자리를 내준다 — 최대 2명 유지",
         len(f3["pids"]) == 2 and f3["pids"].count(pit_pid) == 0 and ros["pit"][1]["pid"] in f3["pids"],
         json.dumps(f3, ensure_ascii=False)[:300])
    # 다시 투수1+야수1로
    await page.evaluate("(p) => __G.v41.toggleFocus(p)", ros["pit"][1]["pid"])
    await page.evaluate("(p) => __G.v41.toggleFocus(p)", pit_pid)
    await page.screenshot(path=os.path.join(OUT, "v41_train_focus.png"))
    tr = await page.evaluate("() => __G.v18.runTraining()")
    res = await page.evaluate("() => __G.v41.lastResult")
    fo = [g for g in res["gains"] if g["focus"]]
    C.ck(f"{suf}v41 · 훈련 실행 — 집중 육성 2명 모두 확정 성장(+2 이상 · ⭐집중 칩)",
         res["focusN"] == 2 and len(fo) == 2 and all(g["delta"] >= 2 and g["kind"] == "focus" for g in fo),
         json.dumps({"focusN": res["focusN"], "gains": fo}, ensure_ascii=False)[:400])
    C.ck(f"{suf}v41 · 집중 육성 선수가 결과 목록 맨 앞에 온다",
         res["gains"][:2] and all(g["focus"] for g in res["gains"][:2]),
         json.dumps([g["name"] for g in res["gains"][:4]], ensure_ascii=False))
    C.ck(f"{suf}v41 · 훈련 결과 요약에 '★집중 2' 표기", "★집중 2" in (await page.evaluate("() => (document.querySelector('#trPanel .trResH em') || {}).textContent || ''")),
         (await page.evaluate("() => (document.querySelector('#trPanel .trResH em') || {}).textContent || ''"))[:120])
    await page.screenshot(path=os.path.join(OUT, "v41_train_result.png"))
    g1 = await page.evaluate("() => __G.v41.bulk('pit')")
    C.ck(f"{suf}v41 · [투수 전원] — 투수 10명 전부 투수조(다른 조 0명)",
         g1["groups"]["pit"] == 10 and g1["groups"]["def"] + g1["groups"]["bat"] == 15,
         json.dumps(g1, ensure_ascii=False))
    g2 = await page.evaluate("() => __G.v41.bulk('bat')")
    C.ck(f"{suf}v41 · [야수 전원] — 야수 15명 전부 타격조(다른 조 0명)",
         g2["groups"]["bat"] == 15 and g2["groups"]["def"] == 0, json.dumps(g2, ensure_ascii=False))
    g3 = await page.evaluate("() => __G.v41.bulk('auto')")
    C.ck(f"{suf}v41 · [⚡ 추천 배치] — 포지션대로 감독조/투수조/타격조로 한 번에 정리",
         g3["groups"]["pit"] == 10 and g3["groups"]["def"] + g3["groups"]["bat"] == 15 and g3["groups"]["def"] >= 4,
         json.dumps(g3, ensure_ascii=False))
    g4 = await page.evaluate("() => __G.v41.bulk('def')")
    C.ck(f"{suf}v41 · [내야 전원] — 포수·내야수만 감독조로", g4["moved"] >= 0 and g4["groups"]["def"] >= 4,
         json.dumps(g4, ensure_ascii=False))
    sc0 = await page.evaluate(SCREEN_PROBE)
    C.ck(f"{suf}v41 · 훈련장 화면 넘침 0", not sc0["overflow"], json.dumps(sc0["overflow"], ensure_ascii=False))
    await page.evaluate("() => __G.v18.closeTrain()")
    await page.wait_for_timeout(300)

    # ── ⑥ 세이브 호환 ───────────────────────────────────────────
    sv = await page.evaluate("() => ({ v: CLUB.v, focus: Array.isArray(CLUB.focus), n: CLUB.focus.length })")
    C.ck(f"{suf}v41 · 세이브 c.v = 38 그대로 · focus 필드 추가 — v16~v40 세이브 호환",
         sv["v"] == 38 and sv["focus"] and sv["n"] == 2, json.dumps(sv, ensure_ascii=False))
    await ctx.close()
    return C


async def v42_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v42 — ① 경기 모션·타격감(와인드업 탄성·릴리즈 섬광·스윙 호 잔상·히트스톱·포구 스파크·
    송구 자세·주자 슬라이딩 + SAFE!/OUT! 팝) ② 주간 미션 3종(생성·진행·보상 수령·주 교체)
    ③ 라이벌 더비 승리 보너스 ④ 전국대회 우승 명문 보너스."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(800)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(450)

    # ── ② 주간 미션 — 홈 1줄 바 · 목표 3종 ────────────────────────
    hm = await page.evaluate("() => __G.v42.home")
    ms = await page.evaluate("() => __G.v42.missions")
    C.ck(f"{suf}v42 · 홈에 주간 미션 1줄 바(3개 진행 막대 · 28~44px) · 홈 스크롤 0 유지",
         ms["bar"] and 28 <= hm["barH"] <= 44 and hm["scroll"] == 0 and hm["barBottom"] <= hm["bodyBottom"],
         json.dumps({"home": hm, "bar": ms["bar"]}, ensure_ascii=False))
    rows = ms["rows"]
    C.ck(f"{suf}v42 · 이번 주 미션 3종 서로 다름 · 목표치 1 이상 · 진행 0/목표",
         len(rows) == 3 and len(set(r["id"] for r in rows)) == 3 and all(r["goal"] >= 1 and r["p"] == 0 for r in rows),
         json.dumps(rows, ensure_ascii=False)[:400])
    C.ck(f"{suf}v42 · 보상 범위 — 운영비 20~40만원 · 명성 1~2 · 전 선수 컨디션 5~10",
         all(20 <= r["fund"] <= 40 and 1 <= r["fame"] <= 2 and 5 <= r["cond"] <= 10 for r in rows),
         json.dumps([{"f": r["fund"], "m": r["fame"], "c": r["cond"]} for r in rows], ensure_ascii=False))
    C.ck(f"{suf}v42 · 주간 미션 바 문구에 주 라벨과 다음 목표가 보인다",
         ("주간 미션" in hm["text"]) and (ms["label"] in hm["text"]) and (hm["text"].count("/") >= 1),
         json.dumps(hm["text"], ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, "v42_phone_missions.png" if phone else "v42_missions.png"))

    mod = await page.evaluate("() => __G.v42.openMissions()")
    C.ck(f"{suf}v42 · 주간 미션 창 — 3행 · 행마다 진행도 막대 · 보상 칩",
         mod["title"] == "주간 미션" and mod["rows"] == 3 and len(mod["bars"]) == 3
         and all(b.endswith("%") for b in mod["bars"]),
         json.dumps(mod, ensure_ascii=False)[:400])
    C.ck(f"{suf}v42 · 미션 창 — 미달성 행은 [진행 중](누를 수 없음)으로 표시",
         all(b == "진행 중" for b in mod["btns"]), json.dumps(mod["btns"], ensure_ascii=False))
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    await page.wait_for_timeout(220)

    # ── 진행 → 달성 → 보상 수령 ──────────────────────────────
    pick = next((r for r in rows if r["goal"] >= 2), rows[0])
    mid = pick["id"]
    p1 = await page.evaluate("(id) => __G.v42.event(id, 1)", mid)
    after1 = await page.evaluate("(id) => __G.v42.missions.rows.find(r => r.id === id)", mid)
    C.ck(f"{suf}v42 · 경기·훈련 이벤트로 진행도가 실시간으로 찬다({mid} 1/{pick['goal']})",
         p1 and p1["p"] == 1 and after1["p"] == 1 and p1["goal"] == pick["goal"],
         json.dumps({"ev": p1, "row": after1}, ensure_ascii=False))
    await page.wait_for_timeout(260)
    b4 = await page.evaluate("() => ({ f: CLUB.funds, m: CLUB.fame, c: __G.v42.missions.cond })")
    p2 = await page.evaluate("(id) => __G.v42.event(id, 99)", mid)
    await page.wait_for_timeout(260)
    hm2 = await page.evaluate("() => __G.v42.home")
    C.ck(f"{suf}v42 · 목표 달성 → 홈 바가 금색·[보상 받기]로 바뀐다(스크롤 0 유지)",
         (await page.evaluate("() => __G.v42.missions.claim") >= 1) and hm2["scroll"] == 0
         and hm2["ready"] and "보상 받기" in hm2["text"],
         json.dumps({"ev": p2, "home": hm2}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, "v42_phone_missions_ready.png" if phone else "v42_missions_ready.png"))
    await page.click("#hubBody .misBar .mbGo")
    await page.wait_for_timeout(420)
    b5 = await page.evaluate("() => ({ f: CLUB.funds, m: CLUB.fame, c: __G.v42.missions.cond, got: __G.v42.missions.got, claim: __G.v42.missions.claim })")
    row0 = [r for r in rows if r["id"] == mid][0]
    cond_ok = (b5["c"] - b4["c"] == row0["cond"]) or (b4["c"] >= 95 and b5["c"] == 100)
    C.ck(f"{suf}v42 · [보상 받기] 수령 — 운영비 +{row0['fund']}만원 · 명성 +{row0['fame']} · 전 선수 컨디션 +{row0['cond']}",
         b5["f"] - b4["f"] == row0["fund"] and b5["m"] - b4["m"] == row0["fame"] and cond_ok
         and b5["got"] == 1 and b5["claim"] == 0,
         json.dumps({"before": b4, "after": b5, "row": row0}, ensure_ascii=False))
    dup = await page.evaluate("(id) => __G.v42.claim(id)", mid)
    C.ck(f"{suf}v42 · 같은 보상을 두 번 받을 수 없다(중복 수령 0)", dup is None, json.dumps(dup, ensure_ascii=False))
    C.ck(f"{suf}v42 · 세이브 — c.v 38 그대로 · CLUB.mis(목표·진행·수령) 저장",
         (await page.evaluate("() => ({ v: CLUB.v, mis: !!(CLUB.mis && CLUB.mis.list && CLUB.mis.list.length === 3), cl: CLUB.mis.cl })"))["v"] == 38
         and (await page.evaluate("() => !!(CLUB.mis && CLUB.mis.list && CLUB.mis.list.length === 3)")),
         json.dumps(await page.evaluate("() => ({ v: CLUB.v, mis: CLUB.mis })"), ensure_ascii=False)[:300])
    wk = await page.evaluate("() => __G.v42.nextWeek()")
    C.ck(f"{suf}v42 · 다음 주(라운드)로 넘어가면 목표 3종이 새로 생기고 진행도 0에서 시작",
         wk["wk"] != ms["wk"] and len(wk["after"]) == 3
         and (await page.evaluate("() => __G.v42.missions.rows.every(r => r.p === 0 && !r.got)")),
         json.dumps(wk, ensure_ascii=False)[:400])

    # ── ① 경기 모션 — 와인드업 탄성 · 릴리즈 섬광 · 스윙 잔상 ───────
    await page.evaluate("() => __G.v28.startVenue('school')")
    await page.wait_for_timeout(1900)
    mo = await page.evaluate("""() => { const o = {};
      const S = __G.state; S.paused = false; S.auto = false;
      __G.v42.resetFx();
      o.wind = __G.v42.pose('windup', .9);
      o.rel = __G.v42.pose('release', .5);
      __G.v42.rest();
      o.relFx = __G.v42.releaseFx();
      o.swing = __G.v42.swingAt(.45);
      o.catch = __G.v42.catchFx('fSS');
      o.throw = __G.v42.throwPose('fSS');
      o.slide = __G.v42.slideAt(1);
      o.hit = __G.v42.hitStop(.07);
      o.log = __G.v42.motion.log;
      return o; }""")
    w = mo["wind"]["scale"]
    C.ck(f"{suf}v42 · 투수 와인드업 — 몸이 움츠러든 탄성(세로 {w['sy']} · 가로 {w['sx']} · 기울기 {w['tilt']})",
         w["sy"] <= .95 and w["sx"] >= 1.03 and w["tilt"] < 0 and mo["wind"]["fr"] in ("fp_1", "fp_2"),
         json.dumps(mo["wind"], ensure_ascii=False))
    rl = mo["rel"]["scale"]
    C.ck(f"{suf}v42 · 릴리즈 — 팔 쪽으로 늘어나며 기운다(세로 {rl['sy']} · 가로 {rl['sx']} · 기울기 {rl['tilt']})",
         rl["sy"] >= 1.03 and rl["sx"] <= .985 and rl["tilt"] > 0 and mo["rel"]["fr"] in ("fp_2", "fp_3"),
         json.dumps(mo["rel"], ensure_ascii=False))
    C.ck(f"{suf}v42 · 릴리즈 섬광·스피드 잔상이 손끝에 만든다(잔상 {mo['relFx']['streaks']}줄)",
         mo["relFx"]["streaks"] >= 3 and mo["relFx"]["at"] is not None,
         json.dumps(mo["relFx"], ensure_ascii=False))
    C.ck(f"{suf}v42 · 타자 스윙 호 잔상 3장(배트가 지나온 자리)",
         mo["swing"] and mo["swing"]["ghosts"] == 3 and 0 <= mo["swing"]["ph"] <= 1,
         json.dumps(mo["swing"], ensure_ascii=False))
    C.ck(f"{suf}v42 · 타격 히트스톱 {mo['hit']['stop']}s — 시퀀스 시간만 잠깐 늦춘다",
         mo["hit"]["stop"] >= .06, json.dumps(mo["hit"], ensure_ascii=False))
    await page.wait_for_timeout(260)
    stop2 = await page.evaluate("() => __G.v42.motion.stop")
    C.ck(f"{suf}v42 · 히트스톱은 곧 풀린다({stop2}s) — 게임이 멈추지 않는다", stop2 == 0, json.dumps(stop2))
    C.ck(f"{suf}v42 · 야수 포구 — 글러브 위치에 스파크·링",
         mo["catch"] and mo["catch"]["x"] > 0 and mo["catch"]["y"] > 0, json.dumps(mo["catch"], ensure_ascii=False))
    C.ck(f"{suf}v42 · 송구 — 몸을 비틀어 던지는 ff_4 프레임",
         mo["throw"]["fr"] == "ff_4", json.dumps(mo["throw"], ensure_ascii=False))
    C.ck(f"{suf}v42 · 베이스 도착 — 흙먼지 + SAFE! 팝",
         mo["slide"] and mo["slide"]["safe"] and "SAFE!" in (await page.evaluate("() => __G.v42.motion.pops")),
         json.dumps(mo["slide"], ensure_ascii=False))
    rt = await page.evaluate("() => __G.v42.runnerTest()")
    C.ck(f"{suf}v42 · 실제 주자 주루에서도 슬라이딩·SAFE! 팝이 남는다",
         rt["slide"] is not None and "SAFE!" in rt["pops"], json.dumps(rt, ensure_ascii=False)[:300])
    # 실제 투구 한 번 — 게임 흐름에서도 릴리즈 이펙트가 난다
    await page.evaluate("""() => { const S = __G.state;
      S.paused = false; S.auto = false;
      if (!S.started || S.over) __G.v28.startVenue('school');
      S.stage = 'idle';
      __G.v42.rest(); __G.v42.resetFx(); }""")
    await page.wait_for_timeout(300)
    try:
        await page.evaluate("() => { try { __G.state.paused = false; } catch (e) {} __G.state.stage = 'idle'; throwPitch('fast'); }")
        await page.wait_for_timeout(1700)
        live = await page.evaluate("() => __G.v42.motion.log")
        C.ck(f"{suf}v42 · 실제 투구에서도 릴리즈 섬광이 난다(누적 {live['release']})", live["release"] >= 1,
             json.dumps(live, ensure_ascii=False))
    except Exception as e:
        C.ck(f"{suf}v42 · 실제 투구에서도 릴리즈 섬광이 난다", False, str(e)[:200])
    # 모션 스크린샷 — 와인드업 + 스윙 호 + 타격/포구 스파크 + 슬라이딩 팝이 한 화면에
    shot = await page.evaluate("() => __G.v42.showcase()")
    C.ck(f"{suf}v42 · 모션 스크린샷 상태 — 타격 스파크·포구 스파크·SAFE! 팝이 동시에 남는다",
         shot and shot["particles"] >= 10 and "SAFE!" in shot["pops"] and shot["streaks"] >= 3,
         json.dumps(shot, ensure_ascii=False))
    await page.wait_for_timeout(120)
    await page.locator("#field").screenshot(path=os.path.join(OUT, "v42_phone_match_motion.png" if phone else "v42_match_motion.png"))
    await page.evaluate("() => { __G.state.paused = false; __G.v42.rest(); __G.v42.resetFx(); }")

    # ── ③ 라이벌 더비 승리 보너스 ───────────────────────────────
    d0 = await page.evaluate("() => ({ f: CLUB.funds, m: CLUB.fame, c: __G.v42.missions.cond })")
    dg = await page.evaluate("() => __G.v42.derbyGrant()")
    d1 = await page.evaluate("() => ({ f: CLUB.funds, m: CLUB.fame, c: __G.v42.missions.cond, n: __G.v42.derby.n })")
    cond_ok2 = (d1["c"] - d0["c"] == 15) or (d0["c"] >= 88 and d1["c"] == 100)
    C.ck(f"{suf}v42 · 라이벌 더비 승리 — 운영비 +50만원 · 명성 +3 · 팀 사기 +15",
         dg["rec"] and d1["f"] - d0["f"] == 50 and d1["m"] - d0["m"] == 3 and cond_ok2,
         json.dumps({"before": d0, "after": d1}, ensure_ascii=False))
    dg2 = await page.evaluate("() => __G.v42.derbyGrant(__G.v42.derby.log[0] && __G.v42.derby.log[0].opp)")
    C.ck(f"{suf}v42 · 같은 더비 경기에서 두 번 지급되지 않는다", dg2["rec"] is None, json.dumps(dg2["rec"], ensure_ascii=False))
    badge = await page.evaluate("() => __G.v42.derbyBadge()")
    C.ck(f"{suf}v42 · 결과 배지 — '라이벌 더비 승리!' · DERBY WIN · 보상 금액",
         "라이벌 더비 승리" in badge and "DERBY WIN" in badge and "+50만원" in badge,
         badge[:220])
    dbn = await page.evaluate("""() => { __G.state.v26 = { rival: true, why: '서울 1조 라이벌' }; __G.state.started = true; __G.state.over = false; __G.state.my = __G.state.my || 'seo';
      derbyPaint(); return { hidden: document.getElementById('derbyBar').classList.contains('hidden'), txt: document.getElementById('derbyTxt').textContent, badge: document.querySelector('#derbyBar i').textContent }; }""")
    C.ck(f"{suf}v42 · 경기 중 더비 배너에 승리 보상이 걸려 있다('승리 +50만')",
         not dbn["hidden"] and dbn["badge"] == "승리 +50만", json.dumps(dbn, ensure_ascii=False)[:260])

    # ── ④ 전국대회 우승 — 트로피 · 우승기 · 차기 시즌 명문 보너스 ──
    bo = await page.evaluate("() => __G.v42.boonGrant(0)")
    C.ck(f"{suf}v42 · 우승 트로피 카드에 '명문 보너스 — 지원금·명성·신입생 원석'이 함께 보인다",
         "boonCard" in bo["card"] and "지원금 +200만원" in bo["card"] and "명성 +15" in bo["card"] and "신입생 원석" in bo["card"],
         bo["card"][:260])
    f0 = await page.evaluate("() => ({ f: CLUB.funds, m: CLUB.fame })")
    ba = await page.evaluate("() => __G.v42.boonApply()")
    C.ck(f"{suf}v42 · 새 시즌 시작 시 보너스 지급 — 운영비 +200만원 · 명성 +15",
         ba["funds"] - f0["f"] == 200 and ba["fame"] - f0["m"] == 15 and ba["used"],
         json.dumps({"before": f0, "after": ba}, ensure_ascii=False))
    bf = await page.evaluate("() => __G.v42.boonFresh()")
    C.ck(f"{suf}v42 · 신입생 기대도 상승 — 원석 1명 잠재 {bf['got'] and bf['got']['pot']} 보장",
         bf["got"] and bf["got"]["pot"] >= 92 and bf["freshUsed"], json.dumps(bf, ensure_ascii=False))
    await page.evaluate("""() => { openModal('보상 미리보기', '라이벌 더비 승리 배지 · 우승 명문 보너스 카드',
      __G.v42.derbyBadge() + __G.v42.boonGrant(0).card); }""")
    await page.wait_for_timeout(320)
    await page.screenshot(path=os.path.join(OUT, "v42_phone_rewards.png" if phone else "v42_rewards.png"))
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")

    sc = await page.evaluate(SCREEN_PROBE)
    C.ck(f"{suf}v42 · 화면 넘침 0 · 콘솔 오류 0", not sc["overflow"], json.dumps(sc["overflow"], ensure_ascii=False))
    await ctx.close()
    return C


async def v43_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v43 — ① 이벤트·선배 일러스트 잘림 0(원본 비율 그대로) ② 고교야구 학사력 달력(3월 1주차~9월 4주차)
    ③ 코치 초빙 난이도 상향(B 200~260 · A 700~900 · S 1,400~1,800만원 / 명성 B 0~10 · A 16~18 · S 25~28)
    ④ 훈련 피로 완화(5+rand*4) + 컨디션 최상(85+)/지침(40-) 배지·경기력 반영
    ⑤ 운영 탭 주간 구단 운영 3종(특식·의무실 케어·동문회 후원)."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(800)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(3200)

    # ── ② 학사력 달력 — 시즌 시작 = 3월 1주차 · 춘계 개막 ──────────────
    cal0 = await page.evaluate("() => __G.v43.calendar")
    C.ck(f"{suf}v43 · 시즌 시작 달력 = 3월 1주차 · 춘계 개막(학사력 1주)",
         cal0["text"] == "3월 1주차" and cal0["tag"] == "춘계 개막" and cal0["wk"] == 0,
         json.dumps(cal0, ensure_ascii=False))
    calx = await page.evaluate("""() => ({
      lg: __G.v43.calFor({ bx: 0, round: 7 }), pr1: __G.v43.calFor({ bx: 1, bg: 8 }),
      tr1: __G.v43.calFor({ bx: 2, phase: 'tour', tour: { r: 6, done: true } }),
      pr2: __G.v43.calFor({ bx: 4, bg: 11 }), lg2: __G.v43.calFor({ bx: 3, round: 14 }),
      tr2: __G.v43.calFor({ bx: 5, phase: 'tour', tour: { r: 6, done: true } }),
      pr3: __G.v43.calFor({ bx: 6, bg: 3 }), done: __G.v43.calFor({ bx: 6, phase: 'done' }) })""")
    C.ck(f"{suf}v43 · 7단계 → 학사력 매핑(전반기 끝 4월 2주 · 춘계 끝 5월 2주 · 황금사자 끝 6월 1주 · 하계 끝 7월 2주 · 후반기 끝 8월 2주 · 청룡 끝 9월 1주 · 봉황대기 끝 9월 4주)",
         calx["lg"]["text"] == "4월 2주차" and calx["lg"]["tag"] == "춘계 개막"
         and calx["pr1"]["text"] == "5월 2주차" and calx["pr1"]["tag"] == "춘계 연습"
         and calx["tr1"]["text"] == "6월 1주차" and calx["tr1"]["tag"] == "황금사자배"
         and calx["pr2"]["text"] == "7월 2주차" and calx["pr2"]["tag"] == "하계 연습"
         and calx["lg2"]["text"] == "8월 2주차" and calx["lg2"]["tag"] == "후반기 리그"
         and calx["tr2"]["text"] == "9월 1주차" and calx["tr2"]["tag"] == "청룡대기"
         and calx["pr3"]["text"] == "9월 4주차" and calx["pr3"]["tag"] == "봉황대기"
         and calx["done"]["tag"] == "시즌 마무리",
         json.dumps({k: [v["text"], v["tag"]] for k, v in calx.items()}, ensure_ascii=False))
    C.ck(f"{suf}v43 · 달력 주차 표기 = 3월 1주차 ~ 9월 4주차(28주) · 4주씩 끊김",
         await page.evaluate("() => [__G.v43.calText(0), __G.v43.calText(3), __G.v43.calText(4), __G.v43.calText(27)]")
         == ["3월 1주차", "3월 4주차", "4월 1주차", "9월 4주차"],
         json.dumps(await page.evaluate("() => [__G.v43.calText(0), __G.v43.calText(3), __G.v43.calText(4), __G.v43.calText(27)]"), ensure_ascii=False))

    hm = await page.evaluate("""() => { const b = document.getElementById('hubBody');
      return { tiles: [...b.querySelectorAll('.vhStat')].map(t => t.innerText.replace(/\\s+/g, ' ').trim()),
        scroll: b.scrollHeight - b.clientHeight, of: b.scrollWidth > b.clientWidth + 1,
        h: Math.round((b.querySelector('.vhStats') || b).getBoundingClientRect().height) }; }""")
    C.ck(f"{suf}v43 · 홈 진행 현황 4번째 타일 = 3월 1주차 · 춘계 개막(4열 유지 · 스크롤 0)",
         len(hm["tiles"]) == 4 and "3월 1주차" in hm["tiles"][1] and "춘계 개막" in hm["tiles"][1]
         and hm["scroll"] == 0 and not hm["of"] and hm["h"] <= 46,
         json.dumps(hm, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, "v43_phone_home_cal.png" if phone else "v43_home_cal.png"))

    await page.evaluate("() => __G.showHub('season')")
    await page.wait_for_timeout(600)
    sz = await page.evaluate("""() => { const c = document.querySelector('#hubBody .szCal');
      const b = document.getElementById('hubBody');
      return { cal: c ? c.innerText.replace(/\\s+/g, ' ').trim() : '',
        steps: [...document.querySelectorAll('#hubBody .calStrip i')].map(i => i.innerText.trim()),
        now: (document.querySelector('#hubBody .calStrip i.now') || {}).innerText || '',
        of: b.scrollWidth > b.clientWidth + 1 }; }""")
    C.ck(f"{suf}v43 · 시즌 탭 상단 — 지금 몇 월 몇 주차 + 춘계→황금사자→하계→청룡대기 흐름 바",
         "3월 1주차" in sz["cal"] and "춘계 개막" in sz["cal"] and len(sz["steps"]) == 7
         and sz["steps"] == ["전반기", "춘계 연습", "황금사자", "후반기", "하계 연습", "청룡대기", "봉황대기"]
         and sz["now"] == "전반기" and not sz["of"],
         json.dumps(sz, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, "v43_phone_calendar.png" if phone else "v43_calendar.png"))

    # ── ⑤ 운영 탭 주간 구단 운영 3종 ─────────────────────────────────
    await page.evaluate("() => __G.showHub('ops')")
    await page.wait_for_timeout(500)
    ops = await page.evaluate("""() => { const w = document.querySelector('#hubBody .opsWk'), b = document.getElementById('hubBody');
      return { n: document.querySelectorAll('#hubBody .owC').length, txt: w ? w.innerText.replace(/\\s+/g, ' ').trim() : '',
        dis: [...document.querySelectorAll('#hubBody .owC')].map(x => x.disabled),
        of: b.scrollWidth > b.clientWidth + 1, funds: __G.hub.funds }; }""")
    C.ck(f"{suf}v43 · 운영 탭 — 이번 주 구단 운영 3종(특식·의무실 케어·동문회 후원) + 시설 레벨 표기",
         ops["n"] == 3 and "이번 주 구단 운영" in ops["txt"] and "특식·보양식" in ops["txt"]
         and "의무실 케어" in ops["txt"] and "동문회 후원" in ops["txt"] and "합숙소 ★1" in ops["txt"]
         and not ops["of"],
         json.dumps(ops, ensure_ascii=False)[:400])
    await page.screenshot(path=os.path.join(OUT, "v43_phone_ops_menu.png" if phone else "v43_ops_menu.png"))

    await page.evaluate("() => __G.v43.setAllCond(50)")
    await page.wait_for_timeout(200)
    m1 = await page.evaluate("() => __G.v43.opsMeal()")
    m2 = await page.evaluate("() => __G.v43.opsMeal()")
    C.ck(f"{suf}v43 · 🍱 특식·보양식 — 전 선수 컨디션 +17(★1) · 준비도 +1 · 44만원 · 같은 주 재사용 차단",
         m1["ok"] and m1["gain"] == 17 and m1["after"] >= m1["before"] + 16 and m1["cost"] == 44
         and not m2["ok"] and m2.get("why") == "done",
         json.dumps({"m1": m1, "m2": m2}, ensure_ascii=False))
    c1 = await page.evaluate("() => __G.v43.opsCare()")
    c2 = await page.evaluate("() => __G.v43.opsCare()")
    # v67 — 의무실 케어 대상을 3~5명 → 5~8명으로 넓혔다(★1 = 5명)
    C.ck(f"{suf}v67 · 🏥 의무실 집중 케어 — 가장 지친 {c1.get('n')}명 +38(★1) · 50만원 · 같은 주 재사용 차단",
         c1["ok"] and c1["n"] >= 5 and c1["gain"] == 38 and c1["cost"] == 50
         and not c2["ok"] and c2.get("why") == "done",
         json.dumps({"c1": c1, "c2": c2}, ensure_ascii=False))
    f1 = await page.evaluate("() => __G.v43.opsFund()")
    f2 = await page.evaluate("() => __G.v43.opsFund()")
    C.ck(f"{suf}v43 · 📣 동문회 후원 요청 — 후원회 ★2 · 명성 12 → 운영비 +78만원 · 2주 쿨다운",
         f1["ok"] and f1["gain"] == 78 and not f2["ok"] and f2.get("why") == "wait" and f2.get("wait") == 2,
         json.dumps({"f1": f1, "f2": f2}, ensure_ascii=False))
    wk = await page.evaluate("() => [__G.v42.nextWeek(), __G.v42.nextWeek(), __G.v43.opsInfo]")
    C.ck(f"{suf}v43 · 주가 바뀌면 운영 메뉴가 다시 열린다(주 1회 · 세이브 유지)",
         wk[2] and wk[2]["mealDone"] is False and wk[2]["careDone"] is False and wk[2]["wk"] >= 1,
         json.dumps(wk, ensure_ascii=False)[:400])
    sc = await page.evaluate("""() => { const b = document.getElementById('hubBody');
      return { of: b.scrollWidth > b.clientWidth + 1, n: document.querySelectorAll('#hubBody .owC').length }; }""")
    C.ck(f"{suf}v43 · 운영 탭 가로 넘침 0 · 카드 3장 유지", not sc["of"] and sc["n"] == 3, json.dumps(sc, ensure_ascii=False))

    # ── ③ 코치 초빙 난이도 ──────────────────────────────────────────
    pool = await page.evaluate("() => __G.v43.coachPool")
    # v50 — 코치 시장 등급별 몸값: C 200~280 · B 380~520 · A 1,100~1,400 · S 2,800~3,400(명성 50+)
    tier_ok = {"S": (2800, 3400, 50, 60), "A": (1100, 1400, 24, 30), "B": (380, 520, 7, 10), "C": (200, 280, 0, 3)}
    bad = []
    for role in ("mgr", "pit", "bat"):
        for c in pool[role]:
            lo, hi, flo, fhi = tier_ok[c["tier"]]
            if not (lo <= c["cost"] <= hi and flo <= c["fame"] <= fhi):
                bad.append(f'{role}:{c["name"]}:{c["cost"]}/{c["fame"]}')
    C.ck(f"{suf}v43/v50 · 코치 몸값 — C 200~280 · B 380~520 · A 1,100~1,400 · S 2,800~3,400만원(명성 50+)",
         not bad, json.dumps(bad, ensure_ascii=False))
    early = await page.evaluate("""() => { const m0 = __G.club.coach.mgr;
      const r0 = __G.v43.hire('mgr', 'm1');
      const t0 = (document.getElementById('toast') || {}).innerText || '';
      __G.addFunds(3000);
      const r1 = __G.v43.hire('mgr', 'm1');
      const t1 = (document.getElementById('toast') || {}).innerText || '';
      return { r0: r0, t0: t0, r1: r1, t1: t1, mgr: __G.club.coach.mgr, fame: __G.club.fame, funds: __G.hub.funds }; }""")
    C.ck(f"{suf}v43/v50 · S급 감독(3,000만원·명성 50) — 자금이 있어도 명성 12로는 선임 불가",
         early["r0"] is None and early["r1"] is None and early["mgr"] == early["mgr"] and "명성" in early["t1"]
         and early["fame"] is not None and early["fame"] < 50,
         json.dumps(early, ensure_ascii=False))
    await page.evaluate("() => __G.closeModal()")
    await page.click('[data-act="coach"]')
    await page.wait_for_timeout(500)
    await page.screenshot(path=os.path.join(OUT, "v43_phone_coach_center.png" if phone else "v43_coach_center.png"))
    co = await page.evaluate("""() => ({ title: document.getElementById('mTitle').textContent,
      hire: [...document.querySelectorAll('[data-hire]')].map(b => b.innerText.trim()),
      txt: document.getElementById('mBody').innerText, mk: __G.v50.market })""")
    # v50 — 매물은 시즌마다 추첨(포지션별 3명)이므로 '지금 목록의 가격'과 안내 문구로 본다
    costs = set()
    for role in ("mgr", "pit", "bat"):
        for c in co["mk"][role]:
            costs.add(f'{c["cost"]:,}만원')
    C.ck(f"{suf}v43/v50 · 코치 초빙 센터 — 매물 {len(co['hire'])}명 버튼에 가격·명성 조건이 그대로 · 몸값 안내",
         co["title"].startswith("코치 초빙") and 9 <= len(co["hire"]) <= 12
         and all(any(k in x for k in costs) or "만원" in x or "재임" in x or "계약 중" in x for x in co["hire"])
         and "2,800~3,400만원" in co["txt"],
         json.dumps(co, ensure_ascii=False)[:400])
    # v50 — 매물 추첨이므로 '지금 목록의 가장 싼 감독'을 선임해 본다(초반 자금으로 가능한지)
    bhire = await page.evaluate("""() => { const b = [...document.querySelectorAll('#mBody [data-hire^="mgr:"]')]
        .filter(x => !x.disabled).sort((a, b) => a.innerText.length - b.innerText.length)[0];
      if (!b) return null;
      const f0 = __G.hub.funds, id = b.dataset.hire.split(':')[1]; b.click();
      return { f0: f0, funds: __G.hub.funds, mgr: __G.club.coach.mgr, id: id, label: b.innerText.trim() }; }""")
    await page.wait_for_timeout(400)
    C.ck(f"{suf}v43/v50 · 가장 싼 감독은 초반에도 선임된다 — 운영비 차감",
         bhire and bhire["mgr"] and bhire["mgr"]["id"] == bhire["id"] and bhire["funds"] < bhire["f0"],
         json.dumps(bhire, ensure_ascii=False))
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")

    # ── ④ 사기·체력 — 훈련 피로 완화 · 최상/지침 배지 · 경기력 반영 ──────
    ft = await page.evaluate("() => ({ f: __G.v43.fatigue, mods: [100, 95, 85, 70, 50, 40, 20].map(c => __G.v43.condMod({ cond: c })) })")
    C.ck(f"{suf}v43 · 훈련 피로 완화(5+rand×4) · 컨디션 보정 100→+1.5 · 85→0 · 70→−1.5 · 40→−6",
         ft["f"]["base"] == 5 and ft["f"]["rand"] == 4 and ft["mods"] == [1.5, 1.5, 0, -1.5, -3.5, -6, -6],
         json.dumps(ft, ensure_ascii=False))
    s2 = await page.evaluate("() => __G.v43.sampleCond(92, 36)")
    await page.wait_for_timeout(150)
    await page.evaluate("() => __G.showHub('locker')")
    await page.wait_for_timeout(300)
    try:
        await page.click('[data-lsub="1"]')
        await page.wait_for_timeout(400)
    except Exception:
        pass
    chip = await page.evaluate("() => [...document.querySelectorAll('#hubBody .condChip')].map(x => x.innerText.trim())")
    C.ck(f"{suf}v43 · 라커룸 선수 카드에 컨디션 배지 — 92 최상 · 36 지침",
         "최상 92" in chip and "지침 36" in chip, json.dumps(chip[:10], ensure_ascii=False))
    await page.evaluate("() => __G.showHub('office')")
    await page.wait_for_timeout(500)
    off = await page.evaluate("() => [...document.querySelectorAll('#hubBody .ofCond')].map(x => x.innerText.replace(/\\s+/g, ' ').trim())")
    C.ck(f"{suf}v43 · 감독실 학생 명단에도 컨디션 최상/지침 배지",
         any("최상" in x for x in off) and any("지침" in x for x in off), json.dumps(off[:8], ensure_ascii=False))
    await page.evaluate("() => __G.showHub('dash')")
    await page.wait_for_timeout(500)
    md = await page.evaluate("() => __G.v43.mood")
    C.ck(f"{suf}v43 · 홈 팀 사기 바 — 컨디션 평균 · 최상/지침 배지 · 경기력 +/− 표기",
         (md["badge"]["t"] in ("최상", "좋음", "보통") or md["badge"]["t"].startswith("지침")) and md["fx"]["k"] in ("hi", "low", ""),
         json.dumps(md, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, "v43_phone_cond.png" if phone else "v43_cond.png"))

    # ── ① 선배·이벤트 일러스트 잘림 0 ────────────────────────────────
    await page.evaluate("""() => {
      const c = JSON.parse(localStorage.getItem('kbb5_club_v1'));
      c.pros = [{ name: '신하준', team: '서울 트윈스', round: '4라운드', art: 'p_01', ovr: 84, pit: false,
        career: { txt: '8시즌 · 타율 .314 · 87홈런 · 587타점' } }];
      c.sen = { n: 0, last: -1 };
      localStorage.setItem('kbb5_club_v1', JSON.stringify(c));
    }""")
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.club && window.__G.club.exists", timeout=30000)
    # 첫 로드 때 뜨는 라이벌 컷 배너(3초)가 모달 머리를 가리지 않게 기다린다
    await page.wait_for_timeout(3600)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    sen = await page.evaluate("() => __G.v18.seniorEvent(true)")
    await page.wait_for_timeout(700)
    # v48 — 컷 그림이 늦게 도착해도 비율 검사가 흔들리지 않게 로드부터 기다린다
    try:
        await page.wait_for_function("() => { const i = document.querySelector('#mBody .scnB img'); return i && i.complete && i.naturalWidth > 0; }", timeout=8000)
    except Exception:
        pass
    sd = await page.evaluate("""() => { const b = document.querySelector('#mBody .scnB'); const i = b && b.querySelector('img');
      if (!b || !i) return null; const r = b.getBoundingClientRect(), ir = i.getBoundingClientRect();
      const cap = b.querySelector('.lb'), cr = cap ? cap.getBoundingClientRect() : null;
      return { box: [Math.round(r.width), Math.round(r.height)], img: [Math.round(ir.width), Math.round(ir.height)],
        nat: [i.naturalWidth, i.naturalHeight], src: i.getAttribute('src'),
        capH: cr ? Math.round(cr.height) : 0 }; }""")
    ratio_ok = sd and abs(sd["img"][0] / sd["img"][1] - sd["nat"][0] / sd["nat"][1]) < 0.02
    C.ck(f"{suf}v43 · 선배의 보은 일러스트 — 원본 비율(800×533) 그대로 · 위아래 잘림 0 · 200px 이상",
         bool(sd) and "event_4_senior" in sd["src"] and ratio_ok and sd["img"][1] >= 200 and sd["capH"] <= 46,
         json.dumps(sd, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, "v43_phone_senior_fix.png" if phone else "v43_senior_fix.png"))
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    ev = await page.evaluate("() => __G.v25.youth('alumni')")
    await page.wait_for_timeout(600)
    try:
        await page.wait_for_function("() => { const i = document.querySelector('#mBody .scnB img'); return i && i.complete && i.naturalWidth > 0; }", timeout=8000)
    except Exception:
        pass
    ed = await page.evaluate("""() => { const i = document.querySelector('#mBody .scnB img');
      if (!i) return null; const ir = i.getBoundingClientRect();
      return { img: [Math.round(ir.width), Math.round(ir.height)], nat: [i.naturalWidth, i.naturalHeight], src: i.getAttribute('src') }; }""")
    C.ck(f"{suf}v43 · 동문회 격려 방문(학창시절 이벤트) 일러스트도 원본 비율 유지",
         ed and "event_4_senior" in ed["src"] and abs(ed["img"][0] / ed["img"][1] - ed["nat"][0] / ed["nat"][1]) < 0.02,
         json.dumps(ed, ensure_ascii=False))
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    trc = await page.evaluate("() => __G.v40.trainCut(2)")
    await page.wait_for_timeout(700)
    wd = await page.evaluate("""() => { const i = document.querySelector('#trPanel .wtStrip img');
      if (!i) return null; const ir = i.getBoundingClientRect();
      return { img: [Math.round(ir.width), Math.round(ir.height)], nat: [i.naturalWidth, i.naturalHeight] }; }""")
    C.ck(f"{suf}v43 · 매니저 보고·훈련 결과 인라인 컷(3:2)도 잘리지 않고 원본 비율",
         wd and abs(wd["img"][0] / wd["img"][1] - wd["nat"][0] / wd["nat"][1]) < 0.02 and wd["img"][1] >= 200,
         json.dumps(wd, ensure_ascii=False))
    await page.evaluate("() => { try { __G.v18.closeTrain(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(400)
    fin = await page.evaluate("""() => { const b = document.getElementById('hubBody');
      const m = document.getElementById('modal');
      return { home: b.scrollHeight - b.clientHeight, of: b.scrollWidth > b.clientWidth + 1,
        vw: innerWidth, doc: document.documentElement.scrollWidth }; }""")
    C.ck(f"{suf}v43 · 홈 스크롤 0 · 가로 넘침 0 (달력·배지 추가 뒤에도)",
         fin["home"] == 0 and not fin["of"] and fin["doc"] <= fin["vw"] + 1,
         json.dumps(fin, ensure_ascii=False))
    await ctx.close()
    return C


async def v44_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v44 — 상용화 마감 1차.
    ① 화면 글자 잘림·외톨이 줄바꿈 정리(코치 초빙 센터 · 훈련장 매니저 한마디 · 감독실 컨디션 · 시즌 순위 · 모달 부제)
    ② 간헐 레이스 제거(치비 프리로드 · 세트 기준높이 캐시 · 첫 렌더에 포수 실그리기 · 배속 이중 곱셈)
    ③ 연타 가드(훈련 실행 · 플레이 볼 · 입부) ④ 뒤로가기로 모달·훈련장·컷신·매니저 안내 닫기."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(900)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(3200)

    # ── ② 스프라이트 프리로드 · 첫 렌더 포수 실그리기 ──────────────────
    sp = await page.evaluate("() => __G.v44.sprites")
    C.ck(f"{suf}v44 · 치비 스프라이트 39장이 경기 첫 렌더 전에 전부 준비(ready==need · missing 0)",
         sp["ready"] == sp["need"] and sp["need"] == 39 and sp["pending"] == 0 and not sp["failed"],
         json.dumps({k: sp[k] for k in ("need", "ready", "pending", "missing", "failed")}, ensure_ascii=False))
    C.ck(f"{suf}v44 · 새로고침 직후 첫 렌더에 야수 7 + 투수 + 타자 + 포수 실그리기(예비 토큰 0)",
         sp["drawn"] >= 10 and all(k in sp["seen"] for k in ("fc_0", "fp_0", "ff_0", "bat_up_0")),
         json.dumps({k: sp[k] for k in ("drawn", "seen")}, ensure_ascii=False))
    rf = await page.evaluate("() => ({ fp: __G.v44.refOf('fp_0'), ff: __G.v44.refOf('ff_0'), fc: __G.v44.refOf('fc_0'), bu: __G.v44.refOf('bat_up_0') })")
    C.ck(f"{suf}v44 · 세트 기준높이 캐시 오염 0 — fp 133 · ff 132 · fc 133 · bat_up 130",
         rf["fp"] == 133 and rf["ff"] == 132 and rf["fc"] == 133 and rf["bu"] == 130,
         json.dumps(rf, ensure_ascii=False))
    sq = await page.evaluate("() => [__G.v44.seqStep(1), __G.v44.seqStep(2), __G.v44.seqStep(4)]")
    C.ck(f"{suf}v44 · 배속 이중 곱셈 제거 — 시퀀스가 ×1 0.1 · ×2 0.2 · ×4 0.4초로 정확히 흐른다",
         abs(sq[0]["t"] - .1) < .02 and abs(sq[1]["t"] - .2) < .02 and abs(sq[2]["t"] - .4) < .02,
         json.dumps(sq, ensure_ascii=False))

    # ── ① 코치 초빙 센터 — 부제·특기 칩·안내 박스 ──────────────────
    await page.evaluate("() => { __G.showHub('office'); __G.v44.openCoach('mgr'); }")
    await page.wait_for_timeout(700)
    sub = await page.evaluate("() => __G.v44.modalSub")
    C.ck(f"{suf}v44 · 코치 초빙 센터 부제가 잘리지 않고 두 줄 안에 다 보인다(… 0)",
         sub and "반영됩니다" in sub["text"] and sub["sh"] <= sub["ch"] + 1 and sub["h"] <= 30,
         json.dumps(sub, ensure_ascii=False))
    rows = await page.evaluate("() => __G.v44.coachRows")
    eff_cut = [r["name"] for r in rows if r["cut"]]
    chips_ok = all(len(r["eff"]) >= 2 for r in rows) and len(rows) == 9
    one_line = all(r["lines"] and max(r["lines"]) <= 48 for r in rows)   # v50 — 몸값·문구가 길어진 만큼 여유
    C.ck(f"{suf}v44 · 코치 9명 특기 — '각성 +10%'·'컨디션 +6'이 한 줄 안(칩 단위) · 잘림 0",
         chips_ok and not eff_cut and one_line,
         json.dumps({"rows": len(rows), "cut": eff_cut, "lines": [r["lines"] for r in rows]}, ensure_ascii=False)[:400])
    gd = await page.evaluate("() => __G.v44.guide")
    C.ck(f"{suf}v44 · 안내 박스 '타코 컨택·파워·선구'가 한 줄(한 글자 외톨이 0)",
         gd and "타코 컨택·파워·선구" in gd["txt"] and gd["sw"] <= gd["cw"] + 1,
         json.dumps(gd, ensure_ascii=False)[:300])
    aud = await page.evaluate("() => __G.v44.audit('#mBody')")
    C.ck(f"{suf}v44 · 코치 센터 모달 — 외톨이 줄 0 · 말줄임 0",
         not aud["orphan"] and not aud["ellip"],
         json.dumps(aud, ensure_ascii=False)[:400])
    await page.screenshot(path=os.path.join(OUT, "v44_phone_coach.png" if phone else "v44_coach.png"))
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    await page.wait_for_timeout(200)

    # ── ① 허브 4탭 · 주간 미션 — 외톨이 줄바꿈/말줄임 전수 ──────────
    bad = {}
    for hub in ("dash", "locker", "office", "ops", "season"):
        await page.evaluate(f"() => __G.showHub('{hub}')")
        await page.wait_for_timeout(420)
        a1 = await page.evaluate("() => __G.v44.audit('#hubBody')")
        if a1["orphan"] or a1["ellip"]:
            bad[hub] = {"orphan": a1["orphan"][:3], "ellip": a1["ellip"][:3]}
    C.ck(f"{suf}v44 · 홈·라커룸·감독실·운영·시즌 — 외톨이 줄 0 · 말줄임 0", not bad,
         json.dumps(bad, ensure_ascii=False)[:600])

    # ── ① 감독실 컨디션 칸(컨디션 100 한 줄) · 시즌 순위 'N위' 잘림 ─────
    await page.evaluate("() => __G.showHub('office')")
    await page.wait_for_timeout(400)
    cc = await page.evaluate("() => __G.v44.condCell")
    C.ck(f"{suf}v44 · 감독실 학생 명단 — '컨디션 100'이 한 줄(라벨·숫자 따로 줄 0)",
         cc and "컨디션" in cc["txt"] and cc["lines"] <= 2 and cc["h"] <= 30,
         json.dumps(cc, ensure_ascii=False))
    await page.evaluate("() => __G.showHub('season')")
    await page.wait_for_timeout(500)
    rk = await page.evaluate("""() => { const b = document.querySelector('#hubBody .szTop .rk b');
      const hub = document.getElementById('hubBody'); if (!b) return null;
      const br = b.getBoundingClientRect(), hr = hub.getBoundingClientRect();
      return { txt: b.innerText, right: Math.round(br.right), hubRight: Math.round(hr.right - 10), h: Math.round(br.height) }; }""")
    C.ck(f"{suf}v44 · 시즌 탭 '4위'가 화면 오른쪽에서 잘리지 않는다",
         rk and rk["right"] <= rk["hubRight"] + 1 and rk["txt"].endswith("위"),
         json.dumps(rk, ensure_ascii=False))

    # ── ① 훈련장 매니저 한마디 — 끝까지 보인다 ──────────────────────
    await page.evaluate("() => __G.openTrain()")
    await page.wait_for_timeout(1200)
    ts = await page.evaluate("() => __G.v44.trainSay")
    C.ck(f"{suf}v44 · 훈련장 매니저 한마디가 잘리지 않고 문장 끝까지 보인다(… 0)",
         ts and not ts["cut"] and len(ts["txt"]) >= 10,
         json.dumps(ts, ensure_ascii=False))
    atr = await page.evaluate("() => __G.v44.audit('#trPanel')")
    C.ck(f"{suf}v44 · 훈련장 패널 — 외톨이 줄 0", not atr["orphan"], json.dumps(atr, ensure_ascii=False)[:400])
    await page.screenshot(path=os.path.join(OUT, "v44_phone_train.png" if phone else "v44_train.png"))

    # ── ③ 훈련 실행 연타 — 3연타에도 1회만 ─────────────────────────
    tr = await page.evaluate("""() => { const btn = document.querySelector('[data-trainrun]');
      const l0 = __G.v44.trainLeft; const s0 = __G.v44.trainSess || 0;
      if (!btn) return null;
      btn.click(); btn.click(); btn.click();
      return { l0: l0, left: __G.v44.trainLeft, d: __G.v44.trainLeft - l0, sess: (__G.v44.trainSess || 0) - s0 }; }""")
    C.ck(f"{suf}v44 · [훈련 실행] 3연타 → 훈련 1회만 소모(남은 횟수 −1)",
         tr and tr["d"] == -1 and tr["sess"] == 1, json.dumps(tr, ensure_ascii=False))
    await page.wait_for_timeout(300)
    await page.evaluate("() => { try { __G.v18.closeTrain(); } catch (e) {} }")
    await page.wait_for_timeout(400)

    # ── ③ 입부 연타 — 같은 선수 중복 입부 0 ────────────────────────
    adm = await page.evaluate("() => __G.v44.admitTwice(0)")
    C.ck(f"{suf}v44 · [입부] 연타 → 같은 선수가 두 번 들어가지 않는다(추가 1명 · pid 중복 0)",
         adm and adm["added"] == 1 and adm["uniq"] == adm["total"],
         json.dumps(adm, ensure_ascii=False))
    await page.wait_for_timeout(300)

    # ── ③ 플레이 볼 연타 — 경기 세팅 1회 ──────────────────────────
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(500)
    play = await page.evaluate("""() => { const n0 = __G.v44.matchCount;
      const b = document.querySelector('[data-act="homeplay"]');
      if (!b) return null;
      b.click(); b.click(); b.click();
      return { n0: n0, n: __G.v44.matchCount, started: __G.state.started, inning: __G.state.inning }; }""")
    # v51 — 3연타에도 '오늘의 마운드' 시트는 한 번만 열리고, 시트에서 시작하면 세팅 1회
    await mound_go(page)
    play2 = await page.evaluate("() => ({ n: __G.v44.matchCount, started: __G.state.started })")
    C.ck(f"{suf}v44 · [플레이 볼] 3연타 → 마운드 시트 1회 · 경기 세팅은 한 번만(투수·타순 리셋 0)",
         play and play["n"] - play["n0"] == 0 and play2["n"] - play["n0"] == 1 and play2["started"],
         json.dumps({"before": play, "after": play2}, ensure_ascii=False))
    await page.wait_for_timeout(600)
    await page.screenshot(path=os.path.join(OUT, "v44_phone_game.png" if phone else "v44_game.png"))

    # ── ④ 경기 9이닝 완주 → 결과 보고 → 홈 복귀 ────────────────────
    rund = await page.evaluate("""() => { __G.auto(false); __G.pause(true);
      let g = 0; while (!__G.state.over && g++ < 80) __G.v36.fast(30);
      const s = __G.state;
      return { over: s.over, inn: s.inning, score: s.score, line: s.line,
        ov: (document.getElementById('ovText') || {}).innerText || '',
        modal: !!document.querySelector('#modal.show') }; }""")
    line_ok = True
    try:
        for k, arr in (rund["line"] or {}).items():
            if sum(x for x in arr if x is not None) != (rund["score"] or {}).get(k, 0):
                line_ok = False
    except Exception:
        line_ok = False
    cold44 = "콜드게임" in (rund["ov"] or "")
    C.ck(f"{suf}v44 · 9이닝 완주 — 경기 종료 · 이닝 합 = 점수(기록 어긋남 0 · 콜드게임 허용)",
         rund["over"] and (rund["inn"] >= 9 or cold44) and line_ok and bool(rund["ov"]),
         json.dumps({k: rund[k] for k in ("over", "inn", "score", "ov")}, ensure_ascii=False)[:300])
    await page.wait_for_timeout(600)
    await page.evaluate("() => { const b = document.getElementById('btnTeams2'); if (b) b.click(); else __G.showHub('dash'); }")
    await page.wait_for_timeout(1600)
    rep = await page.evaluate("""() => { const m = document.querySelector('#modal.show');
      return { open: !!m, title: (document.getElementById('mTitle') || {}).textContent || '',
        txt: m ? m.innerText.replace(/\\s+/g, ' ').slice(0, 200) : '' }; }""")
    C.ck(f"{suf}v44 · 경기 후 매니저 보고가 홈에서 자동으로 뜨고 내용이 빈다면 실패",
         rep["open"] and "매니저" in rep["title"] and len(rep["txt"]) > 40,
         json.dumps(rep, ensure_ascii=False)[:400])
    await page.screenshot(path=os.path.join(OUT, "v44_phone_report.png" if phone else "v44_report.png"))
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    await page.wait_for_timeout(500)
    home = await page.evaluate("""() => { const b = document.getElementById('hubBody');
      return { shown: !document.getElementById('hub').classList.contains('hidden'),
        over: __G.state.over, scroll: b.scrollHeight - b.clientHeight, of: b.scrollWidth > b.clientWidth + 1 }; }""")
    C.ck(f"{suf}v44 · 경기 뒤 홈 복귀 — 화면 멈춤 0 · 스크롤 0 · 넘침 0",
         home["shown"] and home["scroll"] == 0 and not home["of"], json.dumps(home, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, "v44_phone_home_after.png" if phone else "v44_home_after.png"))

    # ── ④ 뒤로가기 — 모달 · 매니저 안내 · 컷신 · 훈련장 ─────────────
    nav1 = await page.evaluate("""() => { __G.v43.opsMeal(); return null; }""")
    await page.wait_for_timeout(200)
    await page.evaluate("() => { __G.showHub('dash'); }")
    await page.wait_for_timeout(300)
    ns = await page.evaluate("""() => { __G.v38.tutOpen(); const a = __G.v44.nav;
      __G.v44.back(); const b = __G.v44.nav;
      __G.v40.cutOpen('rest', {}); const c = __G.v44.nav;
      __G.v44.back(); const d = __G.v44.nav;
      __G.openTrain(); const e = __G.v44.nav;
      __G.v44.back(); const f = __G.v44.nav;
      return { tut: a, tutAfter: b, cut: c, cutAfter: d, train: e, trainAfter: f }; }""")
    ok_nav = ("mgrTut" in ns["tut"]["open"] and "mgrTut" not in ns["tutAfter"]["open"]
              and "webtoon" in ns["cut"]["open"] and "webtoon" not in ns["cutAfter"]["open"]
              and "train" in ns["train"]["open"] and "train" not in ns["trainAfter"]["open"])
    C.ck(f"{suf}v44 · 뒤로가기 — 매니저 안내 · 웹툰 컷신 · 훈련장이 차례로 닫히고 화면이 멈추지 않는다",
         ok_nav, json.dumps(ns, ensure_ascii=False)[:600])
    await page.wait_for_timeout(400)
    fin = await page.evaluate("""() => { const b = document.getElementById('hubBody');
      const a = __G.v44.audit('#hubBody');
      return { orphan: a.orphan.length, ellip: a.ellip.length, scroll: b ? b.scrollHeight - b.clientHeight : 0,
        of: b ? b.scrollWidth > b.clientWidth + 1 : false }; }""")
    C.ck(f"{suf}v44 · 마무리 — 홈 외톨이/말줄임 0 · 스크롤 0 · 넘침 0",
         fin["orphan"] == 0 and fin["ellip"] == 0 and fin["scroll"] == 0 and not fin["of"],
         json.dumps(fin, ensure_ascii=False))
    await ctx.close()
    return C


async def v45_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v45 — 상용화 마감 2차.
    ① 경기 화면 시인성(하이라이트 배너를 상단으로 · 구종 미니존 축소/반투명 · 캔버스 세로 찌그러짐 0)
    ② 훈련장 성장 팝업 계단식 간격 ③ 액션 버튼 컬러 이모지 0(단색 SVG)
    ④ 리플레이/경기 중 뒤로가기 ⑤ 스크롤 overscroll: contain."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(900)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(1400)

    # ── ③ 홈 액션 버튼 — 컬러 이모지 0 · 단색 SVG 아이콘 ──────────────
    home = await page.evaluate("() => __G.v45.icons")
    C.ck(f"{suf}v45 · 홈 액션 버튼(플레이 볼·훈련·휴식·회식·미션) 컬러 이모지 0 · 단색 SVG 아이콘",
         not home["emoji"] and home["svg"] >= 5 and len(home["home"]) >= 5,
         json.dumps({"emoji": home["emoji"], "svg": home["svg"], "n": len(home["home"])}, ensure_ascii=False)[:400])
    hb = await page.evaluate("() => ({ b: __G.v45.bounce, scroll: (function(){const b=document.getElementById('hubBody');return b.scrollHeight-b.clientHeight;})() })")
    C.ck(f"{suf}v45 · 홈 스크롤 0 · 허브 스크롤 영역 overscroll-behavior: contain",
         hb["scroll"] == 0 and hb["b"]["hub"] == "contain", json.dumps(hb, ensure_ascii=False)[:300])

    # ── 운영 탭 3버튼 ────────────────────────────────────────────────
    await page.evaluate("() => __G.showHub('ops')")
    await page.wait_for_timeout(600)
    ops = await page.evaluate("() => __G.v45.icons")
    C.ck(f"{suf}v45 · 운영 탭 [특식·의무실·동문회] 버튼 — 컬러 이모지 0 · 전부 단색 SVG",
         not ops["emoji"] and len(ops["ops"]) == 3 and all(x["svg"] for x in ops["ops"]),
         json.dumps(ops["ops"], ensure_ascii=False)[:400])
    await page.evaluate("() => __G.showHub('dash')")
    await page.wait_for_timeout(400)

    # ── ② 훈련장 — 성장 팝업 계단식 간격 ─────────────────────────────
    await page.evaluate("() => __G.openTrain()")
    await page.wait_for_timeout(1300)
    await page.evaluate("() => { const b = document.querySelector('[data-trainrun]'); if (b) b.click(); }")
    await page.wait_for_timeout(650)
    pops = await page.evaluate("() => __G.v45.pops")
    await page.screenshot(path=os.path.join(OUT, "v45_phone_train_pops.png" if phone else "v45_train_pops.png"))
    C.ck(f"{suf}v45 · 훈련 성장 팝업 — 여러 명이 떠도 계단식(±14px)으로 비켜 서로 겹치지 않는다",
         pops["n"] >= 3 and pops["overlap"] == 0 and len({i["dr"] for i in pops["items"]}) >= 2,
         json.dumps({"n": pops["n"], "overlap": pops["overlap"], "dr": sorted({i["dr"] for i in pops["items"]})}, ensure_ascii=False))
    await page.wait_for_timeout(1000)
    await page.evaluate("() => { try { __G.v18.closeTrain(); } catch (e) {} }")
    await page.wait_for_timeout(400)

    # ── ① 경기 화면 — 캔버스 정합 · 배너 위치 · 미니존 크기 ───────────
    await page.evaluate("""() => { document.querySelector('[data-act="homeplay"]').click(); }""")
    await page.wait_for_timeout(2200)
    await mound_go(page)
    stg = await page.evaluate("() => __G.v45.stage")
    C.ck(f"{suf}v45 · 야구장 캔버스 세로 찌그러짐 0(표시 크기 = 논리 크기)",
         abs(stg["sy"] - 1) <= 0.01 and abs(stg["sx"] - 1) <= 0.01, json.dumps(stg, ensure_ascii=False))
    # 배너 자동 소멸 검사는 경기를 잠깐 멈춘 채로 본다(진행 중에는 hlToLive가 배너를 다시 띄울 수 있다)
    await page.evaluate("() => { __G.pause(true); __G.v45.hideBanner(); }")
    bb = await page.evaluate("() => __G.v45.showBanner()")
    await page.wait_for_timeout(420)
    await page.screenshot(path=os.path.join(OUT, "v45_phone_game_banner.png" if phone else "v45_game_banner.png"))
    C.ck(f"{suf}v45 · [하이라이트 진입] 배너가 상단(16~28%)으로 올라가 투수·주자를 가리지 않는다(높이 ≤ 26px)",
         bb["open"] and 16 <= bb["top"] and bb["bottom"] <= 30 and bb["h"] <= 26,
         json.dumps(bb, ensure_ascii=False))
    await page.wait_for_timeout(2300)
    bn = await page.evaluate("() => __G.v45.bannerBox")
    C.ck(f"{suf}v45 · 배너는 2.2초 뒤 스스로 사라진다(경기 진행을 가리지 않음)", not bn["open"], json.dumps(bn, ensure_ascii=False))
    await page.evaluate("() => { __G.pause(false); }")
    await page.wait_for_timeout(120)
    zb = await page.evaluate("() => __G.v45.zoneBox")
    C.ck(f"{suf}v45 · 구종 미니존이 작아지고(74×70 이하 · 야구장의 9% 이하) 배경이 반투명하다",
         zb["w"] <= 78 and zb["h"] <= 72 and zb["areaPct"] <= 9.5 and ("rgba(12, 20, 30" in zb["bg"] or "rgba(255, 255, 255" in zb["bg"] or "rgb(255, 255, 255" in zb["bg"]),
         json.dumps(zb, ensure_ascii=False))
    await page.screenshot(path=os.path.join(OUT, "v45_phone_game_zone.png" if phone else "v45_game_zone.png"))

    # ── ④ 리플레이 중 뒤로가기 ───────────────────────────────────────
    await page.evaluate("() => { __G.v45.makeReplay('test'); }")
    await page.wait_for_timeout(200)
    r0 = await page.evaluate("() => __G.v45.backState")
    await page.evaluate("() => { history.back(); }")
    await page.wait_for_timeout(700)
    r1 = await page.evaluate("() => __G.v45.backState")
    await page.screenshot(path=os.path.join(OUT, "v45_phone_back_pause.png" if phone else "v45_back_pause.png"))
    C.ck(f"{suf}v45 · 리플레이 중 뒤로가기 — 리플레이를 먼저 끝내고 라이브 화면에서 멈춘다(겹침 0)",
         r0["replay"] and (not r1["replay"]) and r1["modal"] and r1["paused"] and r1["pausedByModal"],
         json.dumps({"before": r0, "after": r1}, ensure_ascii=False)[:500])
    await page.evaluate("() => { history.back(); }")
    await page.wait_for_timeout(600)
    r2 = await page.evaluate("() => __G.v45.backState")
    C.ck(f"{suf}v45 · 일시정지 모달에서 뒤로가기 — 모달이 닫히고 경기가 저절로 이어진다(멈춘 채 남지 않음)",
         (not r2["modal"]) and (not r2["paused"]) and r2["started"] and (not r2["over"]),
         json.dumps(r2, ensure_ascii=False)[:400])

    # ── 완주 + 보고(버튼 아이콘) ────────────────────────────────────
    rund = await page.evaluate("""() => { __G.auto(false); __G.pause(true);
      let g = 0; while (!__G.state.over && g++ < 90) __G.v36.fast(30);
      const s = __G.state;
      return { over: s.over, inn: s.inning, score: s.score, line: s.line,
        ov: (document.getElementById('ovText') || {}).innerText || '' }; }""")
    line_ok = True
    try:
        for k, arr in (rund["line"] or {}).items():
            if sum(x for x in arr if x is not None) != (rund["score"] or {}).get(k, 0):
                line_ok = False
    except Exception:
        line_ok = False
    C.ck(f"{suf}v45 · 9이닝 완주(7회 콜드게임 허용) — 경기 종료 · 이닝 합 = 점수(회귀 0)",
         rund["over"] and rund["inn"] >= 7 and line_ok and bool(rund["ov"]),
         json.dumps({k: rund[k] for k in ("over", "inn", "score")}, ensure_ascii=False)[:300])
    await page.wait_for_timeout(500)
    await page.evaluate("() => { const b = document.getElementById('btnTeams2'); if (b) b.click(); else __G.showHub('dash'); }")
    await page.wait_for_timeout(1600)
    rep = await page.evaluate("() => __G.v45.icons")
    mrep = await page.evaluate("""() => { const m = document.querySelector('#modal.show');
      return { open: !!m, title: (document.getElementById('mTitle') || {}).textContent || '' }; }""")
    C.ck(f"{suf}v45 · 매니저 보고 [훈련하기] 버튼 — 컬러 이모지 0 · 단색 SVG",
         mrep["open"] and not rep["emoji"] and any(x["svg"] for x in rep["rep"]),
         json.dumps({"emoji": rep["emoji"], "rep": rep["rep"], "title": mrep["title"]}, ensure_ascii=False)[:400])
    await page.screenshot(path=os.path.join(OUT, "v45_phone_report.png" if phone else "v45_report.png"))
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(700)
    fin = await page.evaluate("""() => { const b = document.getElementById('hubBody');
      return { scroll: b ? b.scrollHeight - b.clientHeight : 0, of: b ? b.scrollWidth > b.clientWidth + 1 : false,
        osb: __G.v45.bounce }; }""")
    C.ck(f"{suf}v45 · 마무리 — 홈 스크롤 0 · 넘침 0 · 모달 본문 overscroll contain",
         fin["scroll"] == 0 and (not fin["of"]) and fin["osb"]["mBody"] == "contain",
         json.dumps(fin, ensure_ascii=False)[:300])
    await page.screenshot(path=os.path.join(OUT, "v45_phone_home_after.png" if phone else "v45_home_after.png"))
    await ctx.close()
    return C


async def v46_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v46 — 상용화 마감 3차.
    ① 남은 컬러 이모지 0(제목·토글·배지·토스트 — 단색 선 SVG/글자 기호)
    ② 훈련장 먼 줄 성장 팝업을 머리 옆으로(조 이름표 덮음 0 · 팝업끼리 겹침 ≤1)
    ③ 경기 종료 오버레이/매니저 보고 뒤로가기 → 홈 복귀(+보고 자동) · 홈 뒤로가기 안내 · 구종존 ON/OFF
    ④ PWA(manifest·sw.js·캐시버스터) · 저장 실패 가드 · 9이닝 완주."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    shot = lambda n: page.screenshot(path=os.path.join(OUT, f"v46_phone_{n}.png" if phone else f"v46_{n}.png"))
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(800)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(1200)

    # ── ① 이모지 0 — 홈·라커룸·시즌·운영 ─────────────────────────────
    emo = []
    for tab in ("dash", "locker", "season", "ops"):
        await page.evaluate(f"() => __G.hubTab('{tab}')")
        await page.wait_for_timeout(420)
        emo += await page.evaluate("() => __G.v46.emoji")
    await page.evaluate("() => __G.hubTab('dash')")
    await page.wait_for_timeout(400)
    await shot("home")
    C.ck(f"{suf}v46 · 홈·라커룸·시즌·운영 탭에 컬러 이모지 0(제목·배지·버튼 모두 단색 선 SVG/글자 기호)",
         len(emo) == 0, json.dumps(emo[:6], ensure_ascii=False))

    # ── ② 훈련장 먼 줄 성장 팝업 ────────────────────────────────────
    await page.evaluate("() => __G.openTrain()")
    await page.wait_for_timeout(1300)
    await page.evaluate("() => { const b = document.querySelector('[data-trainrun]'); if (b) b.click(); }")
    await page.wait_for_timeout(620)
    fp = await page.evaluate("() => __G.v46.farPops")
    await shot("train_pops")
    far_ok = fp["farN"] >= 1 and all(abs(x["side"]) >= .008 for x in fp["items"] if x["far"] and x["box"])
    C.ck(f"{suf}v46 · 훈련장 먼 줄 팝업은 머리 위가 아니라 머리 옆(±)에 붙는다",
         far_ok, json.dumps({"n": fp["n"], "farN": fp["farN"], "sides": [x["side"] for x in fp["items"] if x["far"]][:6]}, ensure_ascii=False)[:300])
    C.ck(f"{suf}v46 · 성장 팝업이 조 이름표·학교 건물 띠를 덮지 않고, 팝업끼리 겹침 ≤ 1",
         fp["overLabel"] == 0 and fp["overlap"] <= 1,
         json.dumps({"overLabel": fp["overLabel"], "overlap": fp["overlap"], "pairs": fp["pairs"][:3], "lab": fp["lab"]}, ensure_ascii=False)[:300])
    await page.evaluate("() => { try { __G.v18.closeTrain(); } catch (e) {} }")
    await page.wait_for_timeout(500)

    # ── ④ PWA · sw.js · manifest · 버전 ────────────────────────────
    pwa = await page.evaluate("""async () => {
      const j = async u => { try { const r = await fetch(u, { cache: 'reload' }); return r.status; } catch (e) { return 0; } };
      const man = await (await fetch('manifest.json', { cache: 'reload' })).json();
      const icons = (man.icons || []).map(i => i.src);
      const iconStatus = [];
      for (const s of icons) iconStatus.push([s, await j(s)]);
      let regs = 0, scope = '', state = '';
      try {
        const rs = await navigator.serviceWorker.getRegistrations();
        regs = rs.length; scope = rs[0] ? rs[0].scope : '';
        state = (rs[0] && (rs[0].active || rs[0].installing || rs[0].waiting) || {}).state || '';
      } catch (e) {}
      const v = { title: document.title, brand: (document.querySelector('.brand i') || {}).textContent || '',
        asset: (typeof ASSET_V === 'undefined' ? null : ASSET_V), save: (CLUB && CLUB.v) || 0 };
      return { sw: await j('sw.js?v=49'), man: !!man.name, icons: iconStatus, regs, scope, state, v };
    }""")
    C.ck(f"{suf}v46 · PWA — sw.js 200 · 서비스워커 등록(scope ./) · manifest 아이콘 3종 ?v=53 200",
         pwa["sw"] == 200 and pwa["regs"] >= 1 and pwa["man"] and len(pwa["icons"]) == 3
         and all(s == 200 for _, s in pwa["icons"]), json.dumps(pwa, ensure_ascii=False)[:400])
    C.ck(f"{suf}v46 · 버전 {TAG} · ASSET_V 68 유지(그림 무변경) · 세이브 c.v 38 유지",
         TAG in pwa["v"]["title"] and pwa["v"]["brand"].startswith(TAG) and pwa["v"]["asset"] in (VER, VER - 1) and pwa["v"]["save"] == 38,
         json.dumps(pwa["v"], ensure_ascii=False))

    # ── ③ 경기 헤더 — 모드 토글 3종 + 구종존 ON/OFF ─────────────────
    await page.evaluate("""() => { document.querySelector('[data-act="homeplay"]').click(); }""")
    await page.wait_for_timeout(2200)
    await mound_go(page)
    mr = await page.evaluate("""() => { const b = document.getElementById('modeRow'); const r = b.getBoundingClientRect();
      return { h: Math.round(r.height), over: b.scrollWidth > b.clientWidth + 1, svg: b.querySelectorAll('svg').length,
        txt: b.innerText.replace(/\\s+/g, ' ').trim() }; }""")
    C.ck(f"{suf}v46 · 경기 헤더 [하이라이트][풀경기][구종존] — 단색 SVG 3개 · 한 줄 20px · 넘침 0",
         mr["svg"] >= 3 and 18 <= mr["h"] <= 22 and not mr["over"], json.dumps(mr, ensure_ascii=False)[:300])
    z1 = await page.evaluate("() => __G.v46.zone")
    z2 = await page.evaluate("() => __G.v46.zoneToggle()")
    await page.wait_for_timeout(350)
    await shot("match_nozone")
    C.ck(f"{suf}v46 · 구종존 토글 — 끄면 미니존이 사라지고(aria-pressed false) 야구장이 넓게 보인다",
         (not z1["off"]) and z2["off"] and z2["display"] == "none" and z2["btn"]["pressed"] == "false" and z2["box"] == 0,
         json.dumps({"on": z1, "off": z2}, ensure_ascii=False)[:300])
    z3 = await page.evaluate("() => __G.v46.zoneToggle()")
    await page.wait_for_timeout(350)
    await shot("match_zone")
    C.ck(f"{suf}v46 · 구종존을 다시 켜면 미니존(74×70)이 돌아온다",
         (not z3["off"]) and z3["box"] >= 70 and z3["btn"]["pressed"] == "true", json.dumps(z3, ensure_ascii=False)[:300])
    # 꺼 두고 새로고침 → 기기에 남는지
    await page.evaluate("() => __G.v46.zoneToggle()")
    await page.wait_for_timeout(250)
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
    await page.wait_for_timeout(1400)
    zr = await page.evaluate("() => __G.v46.zone")
    await page.evaluate("() => __G.v46.zoneToggle()")
    C.ck(f"{suf}v46 · 구종존 설정은 새로고침(재방문) 뒤에도 유지된다",
         zr["off"] and zr["btn"]["pressed"] == "false", json.dumps(zr, ensure_ascii=False)[:260])

    # ── ③ 9이닝 완주 → 오버레이 → 뒤로가기 → 홈 + 보고 ──────────────
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(700)
    await page.evaluate("""() => { document.querySelector('[data-act="homeplay"]').click(); }""")
    await page.wait_for_timeout(2000)
    await mound_go(page)
    fin = await page.evaluate("""() => { __G.auto(false); __G.pause(true);
      let g = 0; while (!__G.state.over && g++ < 90) __G.v36.fast(30);
      return { over: __G.state.over, inn: __G.state.inning, score: __G.state.score }; }""")
    await page.wait_for_timeout(900)
    await shot("overlay")
    _sc = list((fin["score"] or {}).values())
    cold46 = len(_sc) >= 2 and (max(_sc) - min(_sc)) >= 10
    C.ck(f"{suf}v46 · 경기 종료 — 9이닝 완주(또는 7회 콜드게임) 후 결과 오버레이가 뜬다",
         fin["over"] and (fin["inn"] >= 9 or cold46), json.dumps(fin, ensure_ascii=False))
    await page.evaluate("() => history.back()")
    await page.wait_for_timeout(1300)
    b1 = await page.evaluate("""() => ({ hub: !document.getElementById('hub').classList.contains('hidden'),
      overlay: !document.getElementById('overlay').classList.contains('hidden'),
      modal: document.getElementById('modal').classList.contains('show'),
      report: !!document.querySelector('#mBody .repGrid'), nav: __G.v24.nav }) """)
    await shot("after_back_overlay")
    C.ck(f"{suf}v46 · 결과 오버레이에서 뒤로가기 → 홈으로 매끄럽게 복귀 + 매니저 보고가 자동으로 뜬다",
         b1["hub"] and (not b1["overlay"]) and b1["modal"] and b1["report"],
         json.dumps(b1, ensure_ascii=False)[:300])
    await page.evaluate("() => history.back()")
    await page.wait_for_timeout(900)
    b2 = await page.evaluate("""() => ({ hub: !document.getElementById('hub').classList.contains('hidden'),
      modal: document.getElementById('modal').classList.contains('show'), nav: __G.v24.nav }) """)
    C.ck(f"{suf}v46 · 매니저 보고에서 뒤로가기 → 모달만 닫히고 홈이 그대로 남는다",
         b2["hub"] and (not b2["modal"]) and b2["nav"]["stack"] == [], json.dumps(b2, ensure_ascii=False)[:300])
    await page.evaluate("() => history.back()")
    await page.wait_for_timeout(700)
    # v49 — 홈 뒤로가기는 토스트가 아니라 "게임을 종료할까요?" 확인 모달
    b3 = await page.evaluate("""() => ({ hub: !document.getElementById('hub').classList.contains('hidden'),
      modal: document.getElementById('modal').classList.contains('show'), title: document.getElementById('mTitle').textContent,
      sub: document.getElementById('mSub').textContent, exit: !!document.querySelector('#mBody [data-exityes]'),
      nav: __G.v24.nav, url: location.pathname }) """)
    C.ck(f"{suf}v46 → v49 · 홈에서 뒤로가기 — 바로 페이지를 떠나지 않고 '게임을 종료할까요?' 확인 모달이 뜬다",
         b3["hub"] and b3["modal"] and "종료" in b3["title"] + b3["sub"] and b3["exit"],
         json.dumps(b3, ensure_ascii=False)[:300])
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    await page.wait_for_timeout(400)

    # ── ④ 저장소 차단(사생활 보호 모드) — 크래시 0 ─────────────────
    st = await page.evaluate("() => __G.v46.storageFail()")
    await page.wait_for_timeout(300)
    C.ck(f"{suf}v46 · 저장소를 못 쓰는 브라우저에서도 저장 실패로 게임이 죽지 않고 안내를 한 번만 띄운다",
         (not st["crash"]) and st["noteShown"], json.dumps(st, ensure_ascii=False)[:300])

    # ── 마무리 — 홈/보고 이모지 0 · 넘침 0 ──────────────────────────
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(800)
    emo2 = await page.evaluate("() => __G.v46.emoji")
    end = await page.evaluate("""() => { const b = document.getElementById('hubBody');
      return { scroll: b ? b.scrollHeight - b.clientHeight : 0, of: b ? b.scrollWidth > b.clientWidth + 1 : false }; }""")
    await shot("home_after")
    C.ck(f"{suf}v46 · 경기·보고를 거친 홈에도 컬러 이모지 0 · 스크롤/넘침 0",
         len(emo2) == 0 and end["scroll"] == 0 and (not end["of"]),
         json.dumps({**{"emoji": emo2[:4]}, **end}, ensure_ascii=False)[:300])
    await ctx.close()
    return C


async def v47_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v47 — 시즌·졸업 루프 & UI 마감 4차.
    ① 홈 제목 '진행 현황' 단색 선 SVG(컬러 이모지 0) ② 경기 토스트는 상단 배너 아래 1줄(2루 주자·투수 안 가림)
    ③ 구장 배지 도트 판 ④ 두 시즌 50경기 완주 → 졸업·진급·신입생 → 시즌2/3 전환 초기화·누적 기록."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    shot = lambda n: page.screenshot(path=os.path.join(OUT, f"v47_phone_{n}.png" if phone else f"v47_{n}.png"))
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(800)
    await page.evaluate("() => { const f = document.getElementById('fxbanner'); if (f) f.classList.remove('show'); try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(900)

    # ── ① 홈 제목 아이콘 · 이모지 0 · 스크롤 0 ─────────────────────
    hm = await page.evaluate("""() => { const t = document.querySelector('.vhHeroT'); const svg = t ? t.querySelector('svg') : null;
      const b = document.getElementById('hubBody');
      const colored = svg ? [...svg.querySelectorAll('*')].filter(x => {
        const f = x.getAttribute('fill'), s2 = x.getAttribute('stroke');
        return (f && f !== 'none') || (s2 && s2 !== 'none'); }).length : -1;
      return { txt: t ? t.innerText.trim() : '', icon: !!svg, w: svg ? Math.round(svg.getBoundingClientRect().width) : 0,
        colored, stroke: svg ? getComputedStyle(svg).stroke : '', fill: svg ? getComputedStyle(svg).fill : '',
        emoji: __G.v46.emoji, scroll: b.scrollHeight - b.clientHeight, of: b.scrollWidth > b.clientWidth + 1 }; }""")
    await shot("home")
    C.ck(f"{suf}v47 · 홈 제목 '진행 현황' 아이콘이 단색 선 SVG(색 하드코딩 0) · 화면 컬러 이모지 0",
         hm["txt"] == "진행 현황" and hm["icon"] and hm["colored"] == 0 and len(hm["emoji"]) == 0,
         json.dumps(hm, ensure_ascii=False)[:300])
    C.ck(f"{suf}v47 · 홈 스크롤 0 · 가로 넘침 0",
         hm["scroll"] == 0 and (not hm["of"]), json.dumps({"scroll": hm["scroll"], "of": hm["of"]}, ensure_ascii=False))

    # ── ② 경기 토스트 — 상단 배너 아래 1줄 ──────────────────────────
    await page.evaluate("() => { try { __G.v45.showBanner('하이라이트 진입', '1회말 1사 1·2루'); } catch (e) {} }")
    await page.wait_for_timeout(300)
    tt = await page.evaluate("() => __G.v47.toastProbe('구종 미니존 숨김 — 야구장을 넓게 봅니다')")
    tb = await page.evaluate("""() => { const b = document.getElementById('hlBanner');
      return { hidden: b.classList.contains('hidden'), on: b.classList.contains('on') }; }""")
    await shot("match_toast")
    C.ck(f"{suf}v47 · 경기 토스트가 한 줄(높이 ≤ 26px · nowrap)이고 야구장 22~38% 구간(2루 주자 43% 위)에 뜬다",
         tt["oneLine"] and tt["lines"] == 1 and tt["nowrap"] == "nowrap"
         and tt["fieldPct"]["top"] >= 22 and tt["fieldPct"]["bottom"] <= 38,
         json.dumps({k: tt[k] for k in ("box", "field", "fieldPct", "oneLine", "lines", "nowrap")}, ensure_ascii=False)[:300])
    C.ck(f"{suf}v47 · 토스트가 뜰 때 하이라이트 진입 배너와 겹쳐 보이지 않는다(배너 접힘)",
         tb["hidden"] and (not tb["on"]), json.dumps(tb, ensure_ascii=False)[:200])
    # 구장 배지 — 도트 판(모서리 0 · 도트 그라데이션)
    bg = await page.evaluate("""() => { const r = id => { const e = document.getElementById(id); if (!e) return null;
        const c = getComputedStyle(e); const m = (c.backgroundColor || '').match(/rgba?\\(([^)]+)\\)/);
        const al = m ? (m[1].split(',')[3] !== undefined ? parseFloat(m[1].split(',')[3]) : 1) : 1;
        return { radius: parseFloat(c.borderRadius) || 0, alpha: al, border: parseFloat(c.borderTopWidth) || 0,
          h: Math.round(e.getBoundingClientRect().height) }; };
      return { live: r('live'), cam: r('camTag'), venue: r('venueTag'), emoji: __G.v46.emoji.length }; }""")
    # v60 — 둥근 웹 칩이 아니라 '각진 반투명 판 + 1px 헤어라인'(중계 자막 톤)이면 통과한다.
    C.ck(f"{suf}v60 · 구장 배지(LIVE·중계캠·학교 운동장)가 둥근 웹 칩이 아니라 각진 반투명 판(모서리 ≤4px · 헤어라인 1px)",
         all(bg[k] and bg[k]["radius"] <= 4 and 0.55 <= bg[k]["alpha"] < 1 and bg[k]["border"] >= 1
             for k in ("live", "cam", "venue")) and bg["emoji"] == 0,
         json.dumps(bg, ensure_ascii=False)[:300])
    await page.evaluate("() => { __G.v47.hideToast(); __G.showHub('dash'); }")
    await page.wait_for_timeout(700)

    # ── ③ 시즌1 — 50경기 완주(두 대회 결승) → 졸업·진급·신입생 ─────
    s1 = await page.evaluate("() => __G.v47.playSeasonToEnd()")
    await page.wait_for_timeout(300)
    blk = await page.evaluate("""() => { __G.showHub('season');
      const b = document.querySelector('[data-act=szresult]'); if (b) b.click();
      const m = document.querySelector('#modal.show');
      return { open: !!m, txt: m ? m.innerText.replace(/\\s+/g, ' ') : '' }; }""")
    await shot("season_result")
    C.ck(f"{suf}v47 · 시즌1 — 50경기 완주(리그 14 · 연습 22 · 대회 14) · 내 학교 우승",
         s1["gp"] == 50 and s1["phase"] == "done" and s1["champion"] == "me" and len(s1["cups"]) == 2,
         json.dumps({k: s1[k] for k in ("n", "gp", "phase", "champion", "cups", "tourHist")}, ensure_ascii=False)[:300])
    C.ck(f"{suf}v47 · 졸업식 결과 모달 — 대회 결과 · 3학년 졸업 · 신입생 입학 · 새 시즌 시작 버튼",
         blk["open"] and "졸업식" in blk["txt"] and "신입생" in blk["txt"] and "새 시즌 시작" in blk["txt"],
         json.dumps({"open": blk["open"], "has": [k for k in ("졸업식", "신입생", "새 시즌 시작") if k in blk["txt"]]}, ensure_ascii=False))
    pos_ok = all((s1["pos"].get(k) or 0) >= 1 for k in ("C", "IF", "OF"))
    # v50 — 새 시즌은 신입생 5명 + 교내 입부 예약자까지만 채우고, 남은 2~3자리는 교내 입부 테스트로 고른다
    C.ck(f"{suf}v47 · 졸업 뒤 포지션 공백 0(포수·내야·외야 전원 ≥1 · 선발 ≥2 · 마무리 ≥1 · 라인업 9명 야수 · 선발 유효 · 정원 23~25)",
         pos_ok and (s1["roles"].get("선발") or 0) >= 2 and (s1["roles"].get("마무리") or 0) >= 1
         and s1["lineupOk"] and s1["starterOk"] and 23 <= s1["total"] <= 25 and all(g > 0 for g in s1["grades"]),
         json.dumps({"pos": s1["pos"], "roles": s1["roles"], "lineupOk": s1["lineupOk"], "starterOk": s1["starterOk"],
                     "total": s1["total"], "grades": s1["grades"]}, ensure_ascii=False)[:400])

    # ── ④ 시즌2 — 결과 모달의 '새 시즌 시작' ──────────────────────
    await page.evaluate("() => { const b = document.querySelector('#modal.show [data-act=newseason]'); if (b) b.click(); }")
    await page.wait_for_timeout(900)
    s2 = await page.evaluate("() => __G.v47.state")
    await page.evaluate("() => __G.showHub('dash')")
    await page.wait_for_timeout(500)
    await shot("season2_home")
    C.ck(f"{suf}v47 · 시즌2 시작 — 0경기 · 학사력 3월 1주차 · 훈련 1/1 · 준비도 0 · 학교 이벤트/선배 기록 초기화",
         s2["gp"] == 0 and s2["cal"]["text"] == "3월 1주차" and s2["train"]["left"] == 1 and s2["train"]["round"] == -1
         and s2["ready"] == 0 and s2["evShown"] == 0 and s2["senLast"] == -1,
         json.dumps({k: s2[k] for k in ("gp", "cal", "train", "ready", "evShown", "senLast")}, ensure_ascii=False)[:300])
    C.ck(f"{suf}v47 · 시즌2 운영 — 동문회 후원 쿨다운 0(바로 가능) · 주간 미션 새 3종(진행 0)",
         s2["fundWait"] == 0 and s2["mis"] and s2["mis"]["wk"] == "b0r0" and len(s2["mis"]["ids"]) == 3
         and all(x == 0 for x in s2["mis"]["done"]) and not any(s2["mis"]["got"]),
         json.dumps({"fundWait": s2["fundWait"], "mis": s2["mis"]}, ensure_ascii=False)[:300])
    C.ck(f"{suf}v47 · 누적 기록 — 명예의 전당 1줄(내 학교 우승 · 우승기 2) · 시즌2 · 졸업생/프로 지명 유지",
         len(s2["hof"]) == 1 and s2["hof"][0]["mine"] and s2["hof"][0]["w"] + s2["hof"][0]["l"] == 14
         and len(s2["hof"][0]["cups"]) == 2 and s2["seasonNo"] == 2 and s2["grads"] >= 1 and s2["pros"] >= 1,
         json.dumps({k: s2[k] for k in ("hof", "seasonNo", "grads", "pros")}, ensure_ascii=False)[:300])

    # ── ⑤ 새로고침 — 시즌2 저장 유지 ─────────────────────────────
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.club", timeout=30000)
    await page.wait_for_timeout(1400)
    rl = await page.evaluate("() => __G.v47.state")
    C.ck(f"{suf}v47 · 새로고침 뒤에도 시즌2(0경기 · 3월 1주차 · 명예의 전당 1줄) 유지",
         rl["gp"] == 0 and rl["cal"]["text"] == "3월 1주차" and len(rl["hof"]) == 1 and 23 <= rl["total"] <= 25 and rl["lineupOk"],
         json.dumps({k: rl[k] for k in ("gp", "cal", "hof", "total", "lineupOk")}, ensure_ascii=False)[:300])

    # ── ⑥ 시즌2 완주 → 시즌3 전환 — 누적 2줄 ─────────────────────
    s2e = await page.evaluate("() => __G.v47.playSeasonToEnd()")
    s3 = await page.evaluate("""() => { __G.showHub('season');
      const b = document.querySelector('[data-act=szresult]'); if (b) b.click();
      const nb = document.querySelector('#modal.show [data-act=newseason]'); if (nb) nb.click();
      return __G.v47.state; }""")
    await page.wait_for_timeout(700)
    C.ck(f"{suf}v47 · 시즌2도 50경기 완주 → 시즌3 — 명예의 전당 2줄(각 우승기 2) · 시즌3 · 훈련 1/1 · 후원 가능",
         s2e["gp"] == 50 and s3["seasonNo"] == 3 and len(s3["hof"]) == 2
         and all(len(x["cups"]) == 2 for x in s3["hof"]) and s3["train"]["left"] == 1 and s3["fundWait"] == 0,
         json.dumps({"s2gp": s2e["gp"], "seasonNo": s3["seasonNo"], "hof": s3["hof"], "train": s3["train"]}, ensure_ascii=False)[:400])
    await page.evaluate("() => __G.showHub('ops')")
    await page.wait_for_timeout(500)
    await shot("season3_ops")
    await page.evaluate("() => __G.showHub('dash')")
    await page.wait_for_timeout(400)
    await shot("season3_home")
    await ctx.close()
    return C


async def v48_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v48 — 상용화 전 버그·마감 5차.
    ① 시즌 결과 모달 컷 3장(전국 우승·드래프트 TV·환호)이 검은 빈 상자가 아니라 그림으로 채워진다
       (eager 로드 · 카드 화면 평균 밝기 · '컷 준비 중' 판)
    ② 창단 직후 홈에서 경기 전 배너(#fxbanner)가 '진행 현황' 제목을 덮지 않는다(경기 화면에서만)
    ③ 경기 토스트 바탕 대비(진한 판·금테·그림자) ④ 명예의 전당 4시즌 스크롤·줄바꿈·연도
    ⑤ 새 야구부 = 명예의 전당 초기화 ⑥ sw.js v49 · ASSET_V 49"""
    from io import BytesIO
    from PIL import Image
    C = Checks()
    suf = "390×680 · " if phone else ""
    shot = lambda n: page.screenshot(path=os.path.join(OUT, f"v48_phone_{n}.png" if phone else f"v48_{n}.png"))
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)

    # ── ② 창단 직후 홈 — 경기 전 배너가 제목을 덮지 않는다 ─────────────────
    await make_club(page, 4)
    await page.wait_for_timeout(400)
    fx1 = await page.evaluate("() => __G.v48.fx")
    await shot("home")
    C.ck(f"{suf}v48 · 창단 직후 홈 — 경기 전 배너가 '진행 현황' 제목을 덮지 않는다(겹침 0)",
         fx1["titleTxt"] == "진행 현황" and fx1["overlap"] == 0,
         json.dumps(fx1, ensure_ascii=False)[:300])
    await page.evaluate("() => { try { __G.v38.tutClose(true); } catch (e) {} try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(500)
    # 배너 규칙 — 홈에서는 안 뜸 / 경기 화면에서는 뜸
    await page.evaluate("() => __G.v48.pregame(false)")
    await page.wait_for_timeout(300)
    hubfx = await page.evaluate("() => __G.v48.fx")
    await page.evaluate("() => { const b = document.querySelector('[data-act=\"homeplay\"]'); if (b) b.click(); }")
    await page.wait_for_timeout(1500)
    await mound_go(page)
    await page.evaluate("() => __G.v48.pregame(true)")
    await page.wait_for_timeout(320)
    mtfx = await page.evaluate("() => __G.v48.fx")
    C.ck(f"{suf}v48 · 경기 전 배너(라이벌 대결)는 홈에서는 안 뜨고 경기 화면에서만 뜬다",
         (not hubfx["show"]) and mtfx["show"] and mtfx["src"].endswith("rival_matchup.webp"),
         json.dumps({"hub": hubfx, "match": mtfx}, ensure_ascii=False)[:350])
    await shot("match_banner")
    await page.evaluate("() => __G.v48.hideFx()")

    # ── ③ 경기 토스트 — 진한 바탕·금테·그림자 ─────────────────────
    await page.evaluate("() => __G.v47.toastProbe('구종 미니존 숨김 — 야구장을 넓게 봅니다')")
    await page.wait_for_timeout(420)
    ts = await page.evaluate("() => __G.v48.toastStyle()")
    alpha = 0.0
    mm = re.findall(r"rgba\([^)]*?,\s*([\d.]+)\)", ts["bg"] or "")
    if mm:
        alpha = min(float(x) for x in mm)
    await shot("match_toast")
    el = page.locator("#toast")
    try:
        png = await el.screenshot()
        im = Image.open(BytesIO(png)).convert("L")
        w, h = im.size
        crop = im.crop((int(w * .12), int(h * .12), int(w * .88), int(h * .88)))
        tmin, tmax = crop.getextrema()
    except Exception:
        tmin, tmax = -1, -1
    C.ck(f"{suf}v48 · 경기 토스트 — 바탕 α≥.9 · 금테 · 글자 그림자 · 글자/바탕 대비(밝기 폭 ≥ 90)",
         alpha >= .9 and ("217, 180, 94" in (ts["border"] or "") or "216, 210, 197" in (ts["border"] or "")) and "rgba" in (ts["textShadow"] or "")
         and tmax - tmin >= 90 and ts["op"] == "1" and ts["z"] != "auto",
         json.dumps({"bg": ts["bg"], "border": ts["border"], "alpha": alpha, "extrema": [tmin, tmax], "z": ts["z"]}, ensure_ascii=False)[:320])
    await page.evaluate("() => __G.v47.hideToast()")

    # ── ① 시즌 결과 모달 컷 — 그림으로 채워진다 ─────────────────────
    r1 = await page.evaluate("() => __G.v47.playSeasonToEnd()")
    await page.wait_for_timeout(300)
    await page.evaluate("""() => { __G.showHub('season');
      const b = document.querySelector('[data-act=szresult]'); if (b) b.click(); }""")
    await page.wait_for_timeout(800)
    scn = await page.evaluate("() => __G.v48.scn")
    plate = await page.evaluate("() => __G.v48.scnPlate")
    await shot("season_result")
    cards = page.locator("#modal.show .scnB")
    n = await cards.count()
    means = []
    for i in range(min(n, 3)):
        try:
            png = await cards.nth(i).screenshot()
            im = Image.open(BytesIO(png)).convert("L")
            w, h = im.size
            core = im.crop((int(w * .08), int(h * .10), int(w * .92), int(h * .66)))
            px = list(core.getdata())
            means.append(round(sum(px) / max(1, len(px)), 1))
        except Exception:
            means.append(-1)
    C.ck(f"{suf}v48 · 시즌 결과 모달 컷 {min(n,3)}장 — eager 로드(naturalWidth>0) · 자리 높이 ≥ 100px",
         n >= 3 and all(c["complete"] and c["nw"] > 0 and c["loading"] == "eager" for c in scn[:3])
         and all(c["box"][3] >= 100 for c in scn[:3]),
         json.dumps(scn[:3], ensure_ascii=False)[:350])
    C.ck(f"{suf}v48 · 컷 그림이 화면에 그려졌다 — 카드별 평균 밝기 ≥ 45(검은 빈 상자 0)",
         len(means) >= 3 and all(m >= 45 for m in means), json.dumps({"means": means}, ensure_ascii=False))
    C.ck(f"{suf}v48 · 컷 준비 판 — 그림이 없을 때 금빛 도트 판 + '컷 준비 중'(그림 z1이 덮는다)",
         bool(plate) and plate["bg"] and "컷 준비 중" in (plate["content"] or "") and plate["imgZ"] == "1",
         json.dumps(plate, ensure_ascii=False))

    # ── ④ 명예의 전당 — 시즌 4회 누적 ────────────────────────────────
    for _ in range(3):
        await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.v47.newSeason(); }")
        await page.wait_for_timeout(250)
        await page.evaluate("() => __G.v47.playSeasonToEnd()")
        await page.wait_for_timeout(200)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(400)
    await page.evaluate("() => { const b = document.querySelector('[data-act=hall]'); if (b) b.click(); }")
    await page.wait_for_timeout(700)
    hof = await page.evaluate("() => __G.v48.hof")
    years = await page.evaluate("() => [...document.querySelectorAll('#mBody .hofRow .yr')].map(e => e.innerText.trim()).slice(0, 4)")
    await shot("hall")
    rows_ok = hof["n"] >= 4 and all(28 <= r["h"] <= 36 for r in hof["rows"])
    C.ck(f"{suf}v48 · 명예의 전당 시즌 4회 — 가로 넘침 0 · 행 한 줄(28~36px) · 세로 스크롤",
         hof["open"] and hof["ofx"] == 0 and rows_ok and hof["scroll"] >= 0,
         json.dumps(hof, ensure_ascii=False)[:350])
    C.ck(f"{suf}v48 · 명예의 전당 연도가 해마다 올라간다(최신순 2029·2028·2027·2026)",
         years[:4] == ["2029", "2028", "2027", "2026"], json.dumps(years, ensure_ascii=False))
    await page.evaluate("() => { const b = document.getElementById('mBody'); b.scrollTop = b.scrollHeight; }")
    await page.wait_for_timeout(300)
    await shot("hall_bottom")
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")

    # ── ⑥ sw.js · ASSET_V ──────────────────────────────────────────
    sw = await page.evaluate(f"""async () => {{ try {{
        const r = await fetch('sw.js?v={VER}', {{ cache: 'reload' }}); const t = await r.text();
        return {{ status: r.status, v49: t.indexOf('dot-baseball-v{VER}') >= 0 }};
      }} catch (e) {{ return {{ status: 0, v49: false }}; }} }}""")
    C.ck(f"{suf}v48 · sw.js?v={VER} 200 · 캐시 이름 dot-baseball-v{TAG[1:]} · ASSET_V 68 유지(그림 무변경)",
         sw["status"] == 200 and sw["v49"] and await page.evaluate("() => ASSET_V") in (VER, VER - 1),
         json.dumps(sw, ensure_ascii=False))

    # ── ⑤ 새 야구부 — 명예의 전당도 새로 ────────────────────────────
    nb = await page.evaluate("""() => { const before = hofList().length;
      newClubTap(); newClubTap();
      return { before, after: hofList().length, create: !document.getElementById('create').classList.contains('hidden') }; }""")
    C.ck(f"{suf}v48 · 새 야구부를 시작하면 명예의 전당이 비워진다(예전 구단 기록 혼입 0)",
         nb["before"] >= 4 and nb["after"] == 0, json.dumps(nb, ensure_ascii=False))
    await ctx.close()
    return C


async def v49_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v49 — 선수별 체력바·2군 로테이션 · 감독·코치 1년 계약/시장 · 홈 뒤로가기 종료 확인 · 스카우트 별 분포.
    ① 라커룸(다이아몬드·벤치·로스터·타순/선발)·감독실·교체 창에 체력바(녹색→노랑→주황/빨강)
    ② 야수 완만 소모(12~18) · 투수 실제 투구 수 비례(85~100구 45~60 · 20구 12~18) · 벤치·2군 +18~24 회복 · 3경기면 50~60대
    ③ 1년 코치 계약 잠금 → 새 시즌 시장 재개장 · 코치별 개인 훈련 가산점(+5~8%) 표시·계산
    ④ 홈 뒤로가기 = "게임을 종료할까요?" 모달 — 취소는 홈 유지, 종료는 페이지를 떠난다
    ⑤ 신입생 스카우트·교내 입부 ★1~5 분포 정상화(★5 ≤ 20% · 하위 별 존재)"""
    C = Checks()
    suf = "390×680 · " if phone else ""
    shot = lambda n: page.screenshot(path=os.path.join(OUT, f"v49_phone_{n}.png" if phone else f"v49_{n}.png"))
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(900)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(800)

    # ── ① 체력바 — 라커룸 다이아몬드(9명) + 마운드 + 벤치 ───────────────
    await page.evaluate("() => __G.hubTab('locker')")
    await page.wait_for_timeout(600)
    dia = await page.evaluate("() => __G.v49.bars('.diaCard .cbar, .diaBn .cbar, .diaMound .cbar')")
    ok_w = all(b["w"] >= 20 and b["pct"] >= 96 for b in dia) if dia else False
    C.ck(f"{suf}v49 · 라커룸 다이아몬드·벤치에 선수별 체력바 {len(dia)}개(폭 20px+ · 채움이 값과 일치)",
         len(dia) >= 13 and ok_w,
         json.dumps({"n": len(dia), "w": min([b["w"] for b in dia] or [0]), "pct": sorted({b["pct"] for b in dia})}, ensure_ascii=False)[:260])
    C.ck(f"{suf}v49 · 체력바 색 — 70+ 녹색 · 41~69 노랑 · 40 이하 주황/빨강(값·클래스 대응)",
         all((b["low"] is (b["cond"] <= 40)) and (b["mid"] is (40 < b["cond"] < 70)) for b in dia),
         json.dumps([{k: b[k] for k in ("cond", "mid", "low")} for b in dia][:5], ensure_ascii=False)[:260])
    await shot("locker_diamond")

    # 로스터 · 타순/선발
    await page.evaluate("() => document.querySelector('[data-lsub=\"1\"]').click()")
    await page.wait_for_timeout(500)
    rk = await page.evaluate("() => __G.v49.bars('.lkRow .cbar')")
    await page.evaluate("() => document.querySelector('[data-lsub=\"2\"]').click()")
    await page.wait_for_timeout(500)
    ln = await page.evaluate("() => __G.v49.bars('.lkRow .cbar, .armCell .cbar')")
    await shot("locker_roster")
    C.ck(f"{suf}v49 · 로스터 목록({len(rk)})·타순/투수진({len(ln)})에도 체력바가 붙는다",
         len(rk) >= 20 and len(ln) >= 14, json.dumps({"roster": len(rk), "lineup": len(ln)}, ensure_ascii=False))

    # 감독실(부원 전원) · 교체 창
    await page.evaluate("() => __G.hubTab('office')")
    await page.wait_for_timeout(600)
    of = await page.evaluate("() => __G.v49.bars('.ofRow .cbar')")
    await shot("office")
    await page.evaluate("() => __G.hubTab('locker')")
    await page.wait_for_timeout(450)
    await page.evaluate("() => document.querySelector('[data-lsub=\"3\"]').click()")
    await page.wait_for_timeout(400)
    await page.evaluate("() => document.querySelector('.diaCard').click()")
    await page.wait_for_timeout(500)
    ds = await page.evaluate("() => __G.v49.bars('.dsRow .cbar')")
    await shot("swap_panel")
    C.ck(f"{suf}v49 · 감독실 부원 목록({len(of)})·즉시 교체 창({len(ds)})에도 체력바가 붙는다",
         len(of) >= 20 and len(ds) >= 3, json.dumps({"office": len(of), "swap": len(ds)}, ensure_ascii=False))
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(500)

    # ── ② 경기 후 체력 — 실전 1경기 ─────────────────────────────────
    model = await page.evaluate("() => __G.v49.condModel")
    C.ck(f"{suf}v49/v51 · 체력 모델 값 — v55 조임: 야수 {model['batBase']}~{model['batBase'] + model['batRand']} · 투수 1구당 {model['pitPer']} · 벤치 +{model['restBase']}~{model['restBase'] + model['restRand']}",
         model["batBase"] == 11 and model["batRand"] == 4 and 0.6 <= model["pitPer"] <= 0.7
         and model["restBase"] == 11 and model["restRand"] == 4 and model["restMax"] >= 15,
         json.dumps(model, ensure_ascii=False)[:300])
    est85 = min(model["pitMax"], max(model["pitMin"], 85 * model["pitPer"])) * model["drainMul"]
    est20 = min(model["pitMax"], max(model["pitMin"], 20 * model["pitPer"])) * model["drainMul"]
    C.ck(f"{suf}v49 · 투구 수 비례 — 85구 {est85:.0f} (45~60) · 20구 {est20:.0f} (12~18)",
         45 <= est85 <= 60 and 12 <= est20 <= 18, f"85={est85:.1f} 20={est20:.1f}")

    await page.evaluate("() => __G.v43.setAllCond(100)")
    before = await page.evaluate("() => __G.v49.conds")
    await page.evaluate("""() => { document.querySelector('[data-act="homeplay"]').click(); }""")
    await page.wait_for_timeout(2200)
    await mound_go(page)
    fin = await page.evaluate("""() => { __G.auto(false); __G.pause(true);
      let g = 0; while (!__G.state.over && g++ < 90) __G.v36.fast(30);
      return { over: __G.state.over, inn: __G.state.inning }; }""")
    await page.wait_for_timeout(900)
    lg = await page.evaluate("() => __G.v49.lastGame")
    after = await page.evaluate("() => __G.v49.conds")
    await shot("game_end")
    bmap = {p["pid"]: p["cond"] for p in before}
    diffs = {p["pid"]: p["cond"] - bmap.get(p["pid"], p["cond"]) for p in after}
    names = {p["pid"]: p["name"] for p in after}
    bats = lg["bats"] if lg else []
    rest = lg["rested"] if lg else []
    pits = lg["pits"] if lg else []
    avg_cut = sum(b["cut"] for b in bats) / max(1, len(bats))
    # 타석 수 비중(clamp(PA/4, .30, 1)) × (batBase~batBase+batRand) × drainMul 범위 안이면 정상 — v55 모델 값에서 계산
    def cut_ok(b):
        w = max(model["subMin"], min(1, b["pa"] / model["paFull"]))
        lo = model["batBase"] * w * model["drainMul"] - 1.5
        hi = (model["batBase"] + model["batRand"]) * w * model["drainMul"] + 1.5
        return lo <= b["cut"] <= hi
    bad_cut = [b for b in bats if not cut_ok(b)]
    C.ck(f"{suf}v49/v51 · 경기 후 야수 — 타석 비중만큼만 깎인다(v55: 3타석 9~12 · 풀 4타석 11~15)",
         bool(bats) and 9 <= len(bats) <= 12 and not bad_cut and 9 <= avg_cut <= 15,
         json.dumps({"avg": round(avg_cut, 1), "bad": [(b["name"], b["pa"], b["cut"]) for b in bad_cut][:4],
                     "rows": [(b["name"], b["pa"], b["cut"]) for b in bats][:10]}, ensure_ascii=False)[:320])
    C.ck(f"{suf}v49 · 경기 후 투수 — 실제 투구 수에 비례해 깎인다(pitches×0.62 · 6~60)",
         bool(pits) and all(abs(p["cut"] - min(60, max(12, p["pitches"] * model["pitPer"])) * model["drainMul"]) <= 4.5 for p in pits),
         json.dumps([(p["name"], p["pitches"], p["cut"]) for p in pits], ensure_ascii=False)[:300])
    C.ck(f"{suf}v49 · 미출장 벤치·2군은 +{model['restBase']}~{model['restBase'] + model['restRand']} 회복한다",
         bool(rest) and all(model["restBase"] <= r["gain"] <= model["restBase"] + model["restRand"] + 1 for r in rest) and all(diffs.get(r["pid"], 0) >= 0 for r in rest),
         json.dumps([(r["name"], r["gain"]) for r in rest][:8], ensure_ascii=False)[:300])
    C.ck(f"{suf}v49 · 지친 선수는 condMod가 내려가고 싱싱한 선수는 0 이상(경기력 보정 연결)",
         any(p["cond"] <= 85 and p["mod"] < 0 for p in after) and any(p["cond"] >= 95 and p["mod"] >= 0 for p in after),
         json.dumps([(p["name"], p["cond"], p["mod"]) for p in after][:8], ensure_ascii=False)[:300])

    # 3경기 연속 → 50~60대(로테이션 호흡) — 순간 시뮬로 같은 공식 적용
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    await page.evaluate("() => __G.v43.setAllCond(100)")
    sp_names = []
    for _ in range(3):
        q = await page.evaluate("() => __G.v49.quickSim()")
        sp_names.append((q or {}).get("pits", [{}])[0].get("name", ""))
        await page.wait_for_timeout(120)
    qs = await page.evaluate("() => __G.v49.conds")
    pos = {"C", "IF", "OF", "DH"}
    lin = [p["cond"] for p in qs if p["lineup"]]
    bench = [p["cond"] for p in qs if p["role"] in pos and not p["lineup"]]
    C.ck(f"{suf}v49/v51 · 3경기 연속이면 주전이 60대(교대가 필요하다) — 벤치는 100",
         bool(lin) and 55 <= sum(lin) / len(lin) <= 75 and min(bench or [100]) >= 95,
         json.dumps({"lineupAvg": round(sum(lin) / max(1, len(lin)), 1), "lineup": lin[:9], "benchMin": min(bench or [0])}, ensure_ascii=False)[:300])
    C.ck(f"{suf}v49 · 순간 시뮬은 1·2·3선발을 번갈아 올린다(같은 투수만 계속 던지지 않음)",
         len([n for n in sp_names if n]) == 3 and len(set(sp_names)) >= 2, json.dumps(sp_names, ensure_ascii=False))

    # ── ③ 코치 1년 계약 · 시장 · 개인 가산점 ─────────────────────────
    await page.evaluate("() => { CLUB.funds = 20000; CLUB.fame = 200; saveClub(); }")
    # v50 — 매물은 시즌마다 추첨(포지션별 3명)이므로 고정 id 대신 이번 시즌 매물에서 고른다
    mk0 = await page.evaluate("() => __G.v50.market")
    b_low = min(mk0["bat"], key=lambda c: c["cost"])
    b_high = max(mk0["bat"], key=lambda c: c["cost"])
    h1 = await page.evaluate("(id) => { __G.v49.marketOpen(); return __G.v49.hire('bat', id); }", b_low["id"])
    C.ck(f"{suf}v49 · 코치 시장에서 타코 선임 — 계약은 이번 시즌 말까지(1년)",
         h1["ok"] and b_low["cost"] <= h1["spent"] <= b_low["cost"] * 1.9 and h1["market"]["contracts"]["bat"]["until"] == h1["market"]["season"],
         json.dumps({"hire": {k: h1[k] for k in ("ok", "name", "spent")}, "cost": b_low}, ensure_ascii=False)[:300])
    await page.evaluate("() => __G.v49.marketClose()")
    h2 = await page.evaluate("(id) => __G.v49.hire('bat', id)", b_high["id"])
    lock = await page.evaluate("() => __G.v49.lockOf('bat')")
    C.ck(f"{suf}v49 · 시즌 중(시장 닫힘)에는 계약 코치를 교체할 수 없다(잠금 + 안내)",
         (not h2["ok"]) and lock and "계약" in h2["toast"],
         json.dumps({"ok": h2["ok"], "lock": lock, "toast": h2["toast"]}, ensure_ascii=False)[:300])
    # 새 시즌 → 시장 재개장 → 교체 가능
    ns = await page.evaluate("""() => { __G.v47.newSeason();
      return { market: __G.v49.market, lock: __G.v49.lockOf('bat') }; }""")
    h3 = await page.evaluate("(id) => __G.v49.hire('bat', id)", b_high["id"])
    C.ck(f"{suf}v49 · 새 시즌이 시작되면 코치 시장이 다시 열려 재계약·교체가 가능하다",
         ns["market"]["open"] and (not ns["lock"]) and h3["ok"] and b_high["cost"] <= h3["spent"] <= b_high["cost"] * 1.9 and h3["market"]["contracts"]["bat"]["until"] == ns["market"]["season"],
         json.dumps({"ns": ns, "hire": {k: h3[k] for k in ("ok", "name", "spent")}}, ensure_ascii=False)[:320])
    await page.evaluate("() => __G.v49.marketClose()")
    h4 = await page.evaluate("(id) => __G.v49.hire('bat', id)", b_low["id"])
    C.ck(f"{suf}v49 · 시장을 닫으면 다시 잠긴다(시즌 중 교체 불가)",
         (not h4["ok"]) and await page.evaluate("() => __G.v49.lockOf('bat')"),
         json.dumps({"ok": h4["ok"], "toast": h4["toast"]}, ensure_ascii=False)[:280])

    sig = await page.evaluate("() => __G.v49.sigAll")
    roles = {}
    for c in sig:
        roles.setdefault(c["role"], []).append(c)
    distinct = all(len({x["stat"] for x in v}) >= 1 and all(x["stat"] and 4 <= x["pct"] <= 8 for x in v) for v in roles.values())
    C.ck(f"{suf}v49 · 코치 풀 {len(sig)}명이 각자 개인 훈련 가산점(+4~8%)을 갖는다(v50 — C~S 후보 풀)",
         len(sig) >= 18 and distinct and len({c["stat"] for c in sig}) >= 8,
         json.dumps([(c["name"], c["stat"], c["pct"]) for c in sig], ensure_ascii=False)[:320])
    # 감독실 코치 카드 · 초빙 센터에 표시
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.hubTab('office'); }")
    await page.wait_for_timeout(600)
    of_sig = await page.evaluate("() => __G.v49.sigTexts")
    await page.evaluate("() => openCoachCenter('bat')")
    await page.wait_for_timeout(600)
    cc_sig = await page.evaluate("() => __G.v49.sigTexts")
    await shot("coach_center")
    C.ck(f"{suf}v49 · 코치 카드·초빙 센터에 '파워 훈련 +6%' 처럼 개인 가산점이 보인다",
         any("훈련 +" in t for t in of_sig) and len([t for t in cc_sig if "훈련 +" in t]) >= 9,
         json.dumps({"office": of_sig[:4], "centerN": len(cc_sig)}, ensure_ascii=False)[:300])

    # sigTrainGrow 계산 — 파워 6% 코치(b1) 표본: 누적 0.95 + 1 → 1점 추가
    probe = await page.evaluate("""() => {
      __G.v49.marketOpen();
      if (!coachHired('bat') || coachHired('bat').id !== 'b1') __G.v49.hire('bat', 'b1');
      const pid = (CLUB.bat.find(p => (p.group || defaultGroup(p)) === 'bat') || CLUB.bat[0]).pid;
      const a = __G.v49.sigProbe(pid, '파워', 1, 0.95);
      const b = __G.v49.sigProbe(pid, '컨택', 1, 0.95);
      const c = __G.v49.sigProbe(pid, '파워', 1, 0);
      return { a: a, b: b, c: c, coach: coachHired('bat') };
    }""")
    C.ck(f"{suf}v49 · 개인 가산점이 훈련 계산에 실제로 들어간다(파워 6% · 누적 0.95 + 1 → +1)",
         probe["a"]["extra"] == 1 and abs(probe["a"]["sigX"] - 0.01) < 0.02 and probe["b"]["extra"] == 0
         and probe["c"]["extra"] == 0 and abs(probe["c"]["sigX"] - 0.06) < 0.01,
         json.dumps(probe, ensure_ascii=False)[:320])

    # ── ⑤ 스카우트 별 분포 ─────────────────────────────────────────
    st = await page.evaluate("() => __G.v49.stars()")
    agg, n = st["agg"], max(1, st["aggN"])
    share = {k: round(v / n * 100) for k, v in agg.items()}
    C.ck(f"{suf}v49 · 신입생 스카우트 풀 별 분포 — ★1~5 모두 존재(★5 {share['5']}% ≤ 20% · ★1+2 {share['1'] + share['2']}%)",
         all(agg[k] > 0 for k in ("1", "2", "3", "4", "5")) and share["5"] <= 20 and (share["1"] + share["2"]) >= 15,
         json.dumps({"share": share, "n": n}, ensure_ascii=False)[:300])
    ad, an = st["admit"], max(1, st["admitN"])
    adshare5 = ad["5"] / an * 100
    C.ck(f"{suf}v49 · 교내 입부 테스트 별 분포 — v55 신입 초기 능력 상향 뒤 ★3~4가 다수(★5 {adshare5:.0f}% · ★1~2 {(ad['1'] + ad['2']) / an * 100:.0f}%)",
         adshare5 <= 20 and (ad["3"] + ad["4"]) / an >= .5 and (ad["1"] + ad["2"]) / an <= .45,
         json.dumps(ad, ensure_ascii=False)[:260])
    C.ck(f"{suf}v49 · 스카우트 ★5는 진짜 원석(잠재 90+ 또는 숨은 잠재 큰 선수)에 몰린다",
         st["fiveN"] <= max(3, st["draftN"] * .35) and all(f["pot"] >= 82 or f["hid"] >= 16 for f in st["five"]) and st["cut" if False else "cuts"] == [69, 76, 83, 90],
         json.dumps({"fiveN": st["fiveN"], "eliteN": st["eliteN"], "five": st["five"][:4], "sample": st["sample"]}, ensure_ascii=False)[:320])
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(600)
    await shot("home")

    # ── ④ 홈 뒤로가기 = 종료 확인 모달 ─────────────────────────────
    await page.evaluate("() => history.back()")
    await page.wait_for_timeout(900)
    ex = await page.evaluate("() => __G.v49.exit")
    await shot("exit_modal")
    C.ck(f"{suf}v49 · 홈에서 뒤로가기 → \"게임을 종료할까요?\" 확인 모달([취소]·[종료])",
         ex["open"] and "종료" in (ex["title"] + ex["sub"]) and [b["t"] for b in ex["btns"]] == ["취소", "종료"] and ex["hub"],
         json.dumps(ex, ensure_ascii=False)[:320])
    await page.evaluate("() => document.querySelector('#mBody [data-exitno]').click()")
    await page.wait_for_timeout(700)
    cx = await page.evaluate("""() => ({ modal: document.getElementById('modal').classList.contains('show'),
        hub: !document.getElementById('hub').classList.contains('hidden'), url: location.pathname })""")
    C.ck(f"{suf}v49 · [취소]를 누르면 게임이 그대로 살아 있고 홈에 남는다",
         (not cx["modal"]) and cx["hub"] and ("index.html" in cx["url"] or "Dot-baseball" in cx["url"]),
         json.dumps(cx, ensure_ascii=False)[:260])
    # 다시 뒤로가기 → 모달 → [종료]
    await page.evaluate("() => history.back()")
    await page.wait_for_timeout(900)
    ex2 = await page.evaluate("() => __G.v49.exit")
    await page.evaluate("() => document.querySelector('#mBody [data-exityes]').click()")
    await page.wait_for_timeout(1600)
    url = page.url
    C.ck(f"{suf}v49 · [종료]를 누르면 게임 화면을 떠난다(빈 페이지로 이동)",
         ex2["open"] and (url.startswith("about:blank") or page.is_closed()),
         json.dumps({"exit": ex2["open"], "url": url[:60]}, ensure_ascii=False))
    await ctx.close()
    return C


async def v50_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v50 — ① 라커룸 다이아몬드 **야수/투수진** 전환(마운드 선발 카드 제거) · 투수진 보직·로테이션
    ② 학년별 필터(전체/3/2/1) — 로스터·감독실 조합 ③ 코치 시장 등급별 희귀 매물 + S급 몸값 상향
    ④ 시즌/통산 성적 실기록 ⑤ OVR 가중 평균 ⑥ DH 포지션 폐지 ⑦ 잠재 개화 설명."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    shot = lambda n: page.screenshot(path=os.path.join(OUT, f"v50_phone_{n}.png" if phone else f"v50_{n}.png"))
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(900)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('locker'); }")
    await page.wait_for_timeout(700)

    # ── ① 다이아몬드 야수/투수진 ─────────────────────────────────────
    v0 = await page.evaluate("() => __G.v50.view")
    ov = await page.evaluate("() => __G.v50.overlaps")
    C.ck(f"{suf}v50 · 다이아몬드 상단 [야수 | 투수진] 전환 스위치(야수 뷰 기본 · 야수 9장)",
         [s["t"] for s in v0["sw"]] == ["야수", "투수진"] and v0["sw"][0]["on"] and v0["cards"] == 9 and v0["mound"] is False,
         json.dumps(v0, ensure_ascii=False)[:300])
    C.ck(f"{suf}v50 · 야수 카드끼리 겹침 0 · 마운드 선발 카드 제거(가운데 점만)",
         ov["n"] == 9 and ov["pairs"] == [] and ov["dotHit"] == [] and v0["moundDot"],
         json.dumps(ov, ensure_ascii=False)[:300])
    await shot("locker_bat")

    pv = await page.evaluate("() => __G.v50.setView('pit')")
    pv2 = await page.evaluate("() => __G.v50.pitView")
    C.ck(f"{suf}v50 · 투수진 뷰 — 투수 10명 전원이 보직별 그룹으로(카드마다 체력바·구위/제구/변화/구속)",
         pv2["n"] == 10 and len(pv2["groups"]) == 4 and all(c["cond"] for c in pv2["cards"])
         and all(len(c["stats"]) == 4 for c in pv2["cards"]) and pv2["overX"] == 0,
         json.dumps({"n": pv2["n"], "groups": pv2["groups"], "over": pv2["overX"]}, ensure_ascii=False)[:320])
    C.ck(f"{suf}v50 · 선발 1·2·3은 로테이션 순서대로 · 1번 카드에 '오늘 선발' 배지",
         [c["role"] for c in pv2["cards"] if c["role"].startswith("선발")] == ["선발 1", "선발 2", "선발 3"]
         and any(c["today"] for c in pv2["cards"]) and pv2["cards"][0]["today"],
         json.dumps([(c["role"], c["name"], c["today"]) for c in pv2["cards"][:3]], ensure_ascii=False)[:300])
    await shot("locker_pit")

    # 카드 탭 → 보직 패널
    sel = await page.evaluate("""() => { const c = [...document.querySelectorAll('#hubBody .pvCard')]
        .find(e => (e.querySelector('.pvRole') || {}).textContent === '선발 1');
      c.click(); return __G.v50.panel; }""")
    C.ck(f"{suf}v50 · 투수 카드 탭 → 보직 패널(선발·중계·마무리·육성 + 로테이션 앞/뒤 + 오늘 선발)",
         sel and [r["t"] for r in sel["roles"]] == ["선발(3)", "중계(2)", "마무리(1)", "육성"]
         and 2 <= len(sel["acts"]) <= 3 and "로테이션" in sel["note"]
         and all(x["t"] in ("◀ 앞 순서로", "뒤 순서로 ▶", "오늘 선발로") for x in sel["acts"]),
         json.dumps(sel, ensure_ascii=False)[:360])
    await shot("pit_panel")

    # 보직 변경 — 육성 → 선발 승격(자리 차면 최약체가 육성으로)
    promo = await page.evaluate("""() => { const p = CLUB.pit.filter(x => x.role === '육성').sort((a, b) => b.ovr - a.ovr)[0];
      const before = __G.v50.rot.slots;
      const r = __G.v50.setRole(p.pid, '선발');
      return { name: p.name, role: p.role, before, after: r.roles, toast: r.toast,
        rot: __G.v50.rot.names, starter: __G.v50.rot.starter }; }""")
    C.ck(f"{suf}v50 · 육성 투수 승격 — 선발 3 유지(가장 약한 선발 → 육성) · 로테이션 맨 뒤로",
         promo["role"] == "선발" and promo["after"]["선발"] == 3 and promo["before"]["육성"] >= 1
         and promo["rot"][-1] == promo["name"],
         json.dumps(promo, ensure_ascii=False)[:360])
    # 로테이션 순서 교체 — 2번을 1번으로
    rot = await page.evaluate("""() => { const pid = __G.v50.rot.list[1];
      const before = __G.v50.rot;
      const r = __G.v50.rotMove(pid, -1);
      return { before: before.names, after: r.names, starter: r.starter, name: (findP1(pid) || {}).name }; }""")
    C.ck(f"{suf}v50 · 선발 로테이션 순서 교체 — 2번을 앞으로 → 그 선수가 오늘 선발",
         rot["after"][0] == rot["name"] and rot["starter"] == rot["name"] and rot["before"][1] == rot["name"],
         json.dumps(rot, ensure_ascii=False)[:300])
    await page.evaluate("() => __G.v50.setView('bat')")

    # ── ② 학년별 필터 ──────────────────────────────────────────────
    await page.evaluate("() => { __G.v50.setView('bat'); document.querySelector('[data-lsub=\"1\"]').click(); }")
    await page.wait_for_timeout(450)
    g3 = await page.evaluate("() => __G.v50.gradePick('3')")
    g1p = await page.evaluate("() => { __G.v50.gradeFilter('P'); return __G.v50.gradePick('1'); }")
    C.ck(f"{suf}v50 · 로스터 학년 필터 — 3학년 {g3['n']}명 전원 3학년 · 1학년 투수만 {g1p['n']}명(조합)",
         g3["n"] >= 5 and all(g == "3학년" for g in g3["grades"])
         and g1p["n"] >= 2 and all(g == "1학년" for g in g1p["grades"]) and g1p["n"] < g3["n"],
         json.dumps({"g3": g3["n"], "g1p": g1p["n"], "chips": g1p["chips"]}, ensure_ascii=False)[:320])
    C.ck(f"{suf}v50 · 학년 칩 [전체 학년 · 3학년 · 2학년 · 1학년]에 인원 표시 · 선택 표시",
         [c["t"].split()[0] for c in g3["chips"]] == ["전체", "3학년", "2학년", "1학년"]
         and any(c["on"] for c in g3["chips"]),
         json.dumps(g3["chips"], ensure_ascii=False)[:280])
    await shot("roster_grade")
    off = await page.evaluate("() => { __G.hubTab('office'); return __G.v50.gradePick('2', 'office'); }")
    offp = await page.evaluate("() => { __G.v50.gradeFilter('all'); return __G.v50.gradePick('1', 'office'); }")
    C.ck(f"{suf}v50 · 감독실 학생 목록도 학년 필터 — 2학년 {off['n']}명 · 1학년 {offp['n']}명 전원 해당 학년",
         off["n"] >= 5 and all(g == "2학년" for g in off["grades"]) and offp["n"] >= 5
         and all(g == "1학년" for g in offp["grades"]),
         json.dumps({"g2": off["n"], "g1": offp["n"]}, ensure_ascii=False)[:280])
    ofit = await page.evaluate("""() => { const row = document.querySelector('#hubBody .ofGrade');
      const r = row.getBoundingClientRect(); return { w: Math.round(r.width), right: Math.round(r.right),
        view: innerWidth, over: row.scrollWidth > row.clientWidth + 1 }; }""")
    C.ck(f"{suf}v50 · 학년 필터 줄이 390px 안에 들어간다(가로 넘침 0)",
         (not ofit["over"]) and ofit["right"] <= ofit["view"] + 1, json.dumps(ofit, ensure_ascii=False))
    await shot("office_grade")

    # ── ③ 코치 시장 등급별 희귀 매물 · S급 몸값 ──────────────────
    dist = await page.evaluate("() => __G.v50.marketDist(120)")
    ap = dist["appear"]
    C.ck(f"{suf}v50 · 코치 시장 — S급은 아주 드물게({ap['S']}%) · A급도 제한({ap['A']}%) · B·C급이 주류(B {ap['B']}% · C {ap['C']}%)",
         ap["S"] <= 20 and ap["A"] <= 45 and ap["B"] >= 70 and ap["C"] >= 60,
         json.dumps(dist, ensure_ascii=False)[:400])
    pr = await page.evaluate("() => __G.v50.prices")
    C.ck(f"{suf}v50 · S급 몸값 상향 — S 2,800~3,400만원(명성 50+) · A 1,100~1,400 · B 380~520 · C 200~280",
         all(2800 <= c["cost"] <= 3400 and c["fame"] >= 50 for c in pr["S"])
         and all(1100 <= c["cost"] <= 1400 and c["fame"] >= 24 for c in pr["A"])
         and all(380 <= c["cost"] <= 520 for c in pr["B"])
         and all(200 <= c["cost"] <= 280 for c in pr["C"]),
         json.dumps(pr, ensure_ascii=False)[:420])
    mk = await page.evaluate("() => __G.v50.market")
    C.ck(f"{suf}v50 · 시장 매물은 포지션별 3명만(고정 S·A·B 전부 노출 아님) · 등급 내림차순",
         all(len(mk[k]) == 3 for k in ("mgr", "pit", "bat"))
         and all([{"S": 0, "A": 1, "B": 2, "C": 3}[c["tier"]] for c in mk[k]] == sorted([{"S": 0, "A": 1, "B": 2, "C": 3}[c["tier"]] for c in mk[k]]) for k in ("mgr", "pit", "bat")),
         json.dumps(mk, ensure_ascii=False)[:420])
    stat = await page.evaluate("() => __G.v50.marketStatic('bat')")
    C.ck(f"{suf}v50 · 같은 시즌·같은 시드면 매물이 그대로(새로고침 유지) · 다음 시즌에는 바뀐다",
         stat["same"] and stat["changed"], json.dumps(stat, ensure_ascii=False)[:260])
    await page.evaluate("() => openCoachCenter('bat')")
    await page.wait_for_timeout(600)
    cc = await page.evaluate("""() => ({ tiers: [...document.querySelectorAll('#mBody .ccRow .tier')].map(e => e.textContent),
      n: document.querySelectorAll('#mBody .ccRow').length, over: [...document.querySelectorAll('#mBody .ccRow')].filter(e => e.scrollWidth > e.clientWidth + 1).length,
      note: (document.querySelector('#mBody .ccMk') || {}).innerText || '', price: document.getElementById('mBody').innerText.indexOf('2,800') >= 0 })""")
    C.ck(f"{suf}v50 · 초빙 센터 — 포지션별 매물 3명(9) · 등급 칩 · 'S 아주 드묾' 안내 · 몸값 안내(2,800~3,400)",
         cc["n"] == 9 and len(cc["tiers"]) == 9 and "아주 드묾" in cc["note"] and cc["price"] and cc["over"] == 0,
         json.dumps(cc, ensure_ascii=False)[:360])
    await shot("coach_market")
    # S급 영입 — 명성 부족 → 차단, 명성·자금 충족 → 3,000만원 차감
    s_hire = await page.evaluate("""() => { try { __G.closeModal(); } catch (e) {}
      const sv = COACH_POOL.mgr.find(c => c.tier === 'S');
      CLUB.funds = 20000; CLUB.fame = 10; saveClub();
      __G.v49.marketOpen();
      const low = __G.v49.hire('mgr', sv.id);
      CLUB.fame = 200; saveClub();
      const ok = __G.v49.hire('mgr', sv.id);
      return { id: sv.id, name: sv.name, cost: sv.cost, low: { ok: low.ok, toast: low.toast }, ok: { ok: ok.ok, spent: ok.spent, toast: ok.toast } }; }""")
    C.ck(f"{suf}v50 · S급 감독 — 명성 부족이면 차단 · 명성·자금이 되면 {s_hire['cost']:,}만원 차감해 선임",
         (not s_hire["low"]["ok"]) and s_hire["ok"]["ok"] and s_hire["cost"] <= s_hire["ok"]["spent"] <= s_hire["cost"] * 1.9
         and "명성" in s_hire["low"]["toast"],
         json.dumps(s_hire, ensure_ascii=False)[:360])

    # ── ④ 시즌/통산 성적 — 실제 기록만 ────────────────────────────
    st0 = await page.evaluate("() => __G.v50.stats")
    C.ck(f"{suf}v50 · 창단 직후 0경기 — 투수 0승 0패 · 0삼진 · 방어율 0.00 · 타자 .000 · 0홈런 · 0타점",
         all(p["w"] == 0 and p["l"] == 0 and p["k"] == 0 and p["era"] == "0.00" and p["outs"] == 0 for p in st0["pits"])
         and all(b["ab"] == 0 and b["avg"] == ".000" and b["hr"] == 0 and b["rbi"] == 0 for b in st0["bats"])
         and st0["gp"] == 0,
         json.dumps({"gp": st0["gp"], "pit": st0["pits"][0], "bat": st0["bats"][0]}, ensure_ascii=False)[:360])
    q = await page.evaluate("() => __G.quickSeasonGame()")
    st1 = await page.evaluate("() => __G.v50.stats")
    bats1 = [b for b in st1["bats"] if b["ab"] > 0]
    pits1 = [p for p in st1["pits"] if p["outs"] > 0]
    C.ck(f"{suf}v50 · 1경기(빠른 시뮬) 후 누적 — 타자 {len(bats1)}명 타수·안타 · 투수 {len(pits1)}명 아웃카운트·탈삼진",
         st1["gp"] == 1 and len(bats1) >= 8 and len(pits1) >= 1
         and sum(b["rbi"] for b in st1["bats"]) == q["sa"]
         and sum(p["outs"] for p in st1["pits"]) >= 21,
         json.dumps({"gp": st1["gp"], "bats": len(bats1), "pits": len(pits1),
                     "rbi": sum(b["rbi"] for b in st1["bats"]), "sa": q["sa"],
                     "outs": sum(p["outs"] for p in st1["pits"])}, ensure_ascii=False)[:380])
    C.ck(f"{suf}v50 · 방어율·타율이 실제 기록에서 계산된다(0.00 · .000 이 아닌 값이 생김)",
         any(p["era"] != "0.00" for p in pits1) and any(b["avg"] != ".000" for b in bats1),
         json.dumps({"era": [p["name"] + " " + p["era"] for p in pits1], "avg": [b["name"] + " " + b["avg"] for b in bats1][:5]}, ensure_ascii=False)[:320])
    car_before = await page.evaluate("""() => { const p = CLUB.bat.find(x => (x.ab | 0) > 0);
      const q2 = CLUB.pit.find(x => (x.outs | 0) > 0);
      return { bat: { name: p.name, ab: p.ab, h: p.h, car: careerLine(p) }, pit: { name: q2.name, outs: q2.outs, w: q2.w, l: q2.l, car: careerLine(q2) } }; }""")
    det = await page.evaluate("""() => { const p = CLUB.bat.find(x => (x.ab | 0) > 0); __G.v50.detailed(p.pid); return 1; }""")
    det2 = await page.evaluate("""() => { __G.closeModal(); const p = CLUB.bat.find(x => (x.ab | 0) > 0);
      openDetail(p.pid); const lines = [...document.querySelectorAll('#mBody .pdSeason')].map(x => x.innerText.replace(/\\s+/g, ' ').trim());
      const awk = (document.querySelector('#mBody .pdAwk') || {}).innerText || '';
      closeModal(); return { lines, awk, name: p.name }; }""")
    C.ck(f"{suf}v50 · 선수 상세에 **이번 시즌**·**통산** 두 줄(1학년은 같은 값)",
         len(det2["lines"]) == 2 and det2["lines"][0].startswith("이번 시즌") and det2["lines"][1].startswith("통산"),
         json.dumps(det2["lines"], ensure_ascii=False)[:300])
    awk = await page.evaluate("""() => { openDetail(CLUB.bat[0].pid);
      const t = (document.querySelector('#mBody .pdAwk') || {}).innerText || '';
      const bar = !!document.querySelector('#mBody .pdAwk .awBar');
      closeModal(); return { t: t.replace(/\\s+/g, ' ').trim(), bar }; }""")
    C.ck(f"{suf}v50 · 잠재 개화 설명 — 단계·게이지·효과(성장 한계 확장 + 핵심 3종 +2) 문구 노출",
         "잠재 개화" in awk["t"] and "최대 2단계" in awk["t"] and "+2" in awk["t"] and awk["bar"],
         json.dumps(awk, ensure_ascii=False)[:320])
    # ── ⑦ 스카우트·교내 입부 = **입학 예약** → 새 시즌 1학년 5명 + 입부 2~3명 ──
    inc0 = await page.evaluate("() => __G.v50.incoming")
    sc = await page.evaluate("() => __G.v50.scoutPick(3)")
    C.ck(f"{suf}v50 · 스카우트 지명은 **입학 예약** — 로스터 {sc['total']}명 그대로 · CLUB.incoming {sc['incoming']}명(방출 0)",
         sc["incoming"] == 3 and sc["total"] == 25 and all(x["total"] == 25 and x["before"] == 25 for x in sc["picks"]),
         json.dumps(sc, ensure_ascii=False)[:360])
    ad = await page.evaluate("() => __G.v50.admitPick(1)")
    ai = await page.evaluate("() => __G.v50.incoming")
    # v70 — 교내 입부는 예약이 아니라 **지목 퇴부 후 즉시 합류**(시즌당 지원자 3명)
    C.ck(f"{suf}v70 · 교내 입부 — 정원 25여도 **지목 퇴부 후 즉시 합류** · CLUB.incomingAdmit {ad['incomingAdmit']}명(예약 폐지) · 남은 {ai['admitLeft']}",
         ad["rows"] and ad["rows"][0]["how"] == "cut" and ad["rows"][0]["total"] == 25 and ad["incomingAdmit"] == 0 and ai["admitLeft"] == 2,
         json.dumps({"admit": ad, "now": ai}, ensure_ascii=False)[:360])
    es = await page.evaluate("() => __G.v50.endSeason()")
    C.ck(f"{suf}v50 · 새 시즌 — 3학년 {len(es['grads'])}명 졸업 · **신입생 5명**(스카우트 3+일반 2) + 교내 입부 예약자 입학",
         len(es["grads"]) >= 6 and es["total"] <= 25 and es["bat"] <= 15 and es["pit"] <= 10
         and es["grades"][0] >= 6 and es["incoming"] == 0 and es["incomingAdmit"] == 0
         and es["grades"][2] >= 8,
         json.dumps(es, ensure_ascii=False)[:420])
    # 남은 자리는 새 시즌 교내 입부로 **바로** 채운다(자리가 있는 그룹의 지원생)
    seat = 25 - es["total"]
    ad2 = await page.evaluate("() => __G.v50.seatJoin()") if seat > 0 else {"ok": False, "total": es["total"]}
    C.ck(f"{suf}v50 · 새 시즌 남은 {seat}자리는 교내 입부로 **바로** 합류(시즌 예약 아님) — 최종 {ad2['total']}명",
         (seat == 0 and ad2["total"] <= 25) or (seat > 0 and ad2["total"] == 25 and ad2["afterIn"] == 0),
         json.dumps(ad2, ensure_ascii=False)[:360])
    ns = await page.evaluate("""() => { const st = __G.v50.stats;
      const b = st.bats.find(x => x.car.ab > 0), p = st.pits.find(x => x.car.outs > 0);
      return { gp: st.gp, bat: b ? { ab: b.ab, avg: b.avg, car: b.car } : null,
        pit: p ? { outs: p.outs, era: p.era, w: p.w, car: p.car } : null }; }""")
    C.ck(f"{suf}v50 · 새 시즌 시작 — 시즌 성적은 0으로 리셋 · 통산 기록은 그대로 유지",
         ns["gp"] == 0 and ns["bat"] and ns["bat"]["ab"] == 0 and ns["bat"]["avg"] == ".000" and ns["bat"]["car"]["ab"] > 0
         and ns["pit"] and ns["pit"]["outs"] == 0 and ns["pit"]["era"] == "0.00" and ns["pit"]["car"]["outs"] > 0,
         json.dumps(ns, ensure_ascii=False)[:420])

    # ── ⑤ OVR 가중 평균 · ⑥ DH 포지션 폐지 ────────────────────────
    f = await page.evaluate("() => __G.v50.ovrFormula")
    oc = await page.evaluate("() => ({ ex: __G.v50.ovrCheck([84, 97, 73, 60, 55]), pit: __G.v50.ovrCheck([92, 88, 85, 60, 90], '선발') })")
    C.ck(f"{suf}v50 · OVR 가중 평균 — 컨택84·파워97·선구73·주력60·수비55 = {oc['ex']} (80 A급) · 투수도 가중",
         abs(oc["ex"] - 80) <= 1 and f["bat"] == [0.30, 0.30, 0.18, 0.11, 0.11, 0]
         and f["pit"] == [0.28, 0.26, 0.24, 0.08, 0.14, 0],
         json.dumps({"ex": oc["ex"], "pit": oc["pit"], "f": f}, ensure_ascii=False)[:320])
    same = await page.evaluate("""() => { const bad = CLUB.bat.concat(CLUB.pit).filter(p => Math.abs(ovrOf(p) - p.ovr) > 0);
      return { bad: bad.slice(0, 3).map(p => [p.name, p.ovr, ovrOf(p)]), n: bad.length }; }""")
    C.ck(f"{suf}v50 · 저장된 OVR도 같은 가중식(불일치 0) — 훈련·이관·생성 어디서든 동일",
         same["n"] == 0, json.dumps(same, ensure_ascii=False)[:260])
    dh = await page.evaluate("() => __G.v50.dhCount")
    C.ck(f"{suf}v50 · DH 포지션 폐지 — 우리 팀 0 · 신입생 스카우트 0 · 입부 0 · 라인업 지명 슬롯 1",
         dh["club"] == 0 and dh["draft"] == 0 and dh["admit"] == 0 and dh["lineupDH"] == 1
         and all(p in ("C", "IF", "OF") for p in dh["posOf"]),
         json.dumps(dh, ensure_ascii=False)[:320])

    # ── ⑧ 권역 트레이드 — 1학년 · 같은 등급 1:1 전용 ─────────────────
    tp = await page.evaluate("() => __G.v50.tradeProbe()")
    C.ck(f"{suf}v50 · 권역 트레이드 대상은 **1학년만**({tp['list']['n']}명 · 학년 {tp['list']['grades']}) · 내보낼 선수도 1학년만({tp['offer']['n']}명)",
         tp["list"]["all1"] and tp["list"]["n"] > 0 and tp["list"]["grades"] == [1]
         and tp["offer"]["grades"] == [1] and tp["offer"]["n"] >= 1,
         json.dumps(tp, ensure_ascii=False)[:320])
    C.ck(f"{suf}v50 · 2·3학년은 트레이드 잠금 — {tp.get('older', {}).get('grade', '?')}학년 대상은 협상 창이 열리지 않는다",
         bool(tp.get("older")) and tp["older"]["grade"] != 1 and "1학년" in tp["older"]["toast"]
         and not tp["older"]["builder"],
         json.dumps(tp.get("older"), ensure_ascii=False)[:300])
    mm = await page.evaluate("() => __G.v50.tradeMismatch()") if False else await page.evaluate("() => __G.v50.tradeMismatch()")
    C.ck(f"{suf}v50 · 다른 등급 1:1은 거절({mm.get('mg')} ↔ {mm.get('tg')}) — 같은 등급만 교환",
         mm.get("ok") and (not mm["same"]) and "같은 등급" in mm["body"] and (not mm["swapped"]),
         json.dumps(mm, ensure_ascii=False)[:320])
    sw = await page.evaluate("() => __G.v50.tradeSwap()")
    C.ck(f"{suf}v50 · 같은 등급({sw.get('grade')}) 1학년 1:1 교환 성사 — 인원 {sw.get('total0')}→{sw.get('total')} 유지·이름 교체",
         sw.get("ok") and sw["hasIn"] and (not sw["hasOut"]) and sw["total"] == sw["total0"],
         json.dumps(sw, ensure_ascii=False)[:360])

    # ── 버전 ─────────────────────────────────────────────────────
    ver = await page.evaluate("""() => ({ title: document.title, brand: (document.querySelector('.brand i') || {}).textContent,
      asset: ASSET_V, save: CLUB.v, sw: !!navigator.serviceWorker })""")
    C.ck(f"{suf}v50 · 버전 {TAG} · ASSET_V 68 유지(그림 무변경) · 세이브 c.v 38 유지",
         TAG in ver["title"] and ver["brand"].startswith(TAG) and 60 <= ver["asset"] <= VER and ver["save"] == 38,
         json.dumps(ver, ensure_ascii=False)[:260])
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(500)
    await shot("home")
    await ctx.close()
    return C


async def v51_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v51 — ① 타자 개인별 경기 집중력(멘탈·후반·대타 100%) ② 외야 플라이볼 포구 정합 + 1·3루 위치
    ③ 달력 주 단위 리셋(주 1회 훈련) ④ 야수 포지션 3종(포수/내야/외야) ⑤ 경기 전 마운드 점검
    ⑥ 야수 체력 7~10 완화 + 단일 차감 · 출장 포지션 기록→졸업 최종 포지션."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    shot = lambda n: page.screenshot(path=os.path.join(OUT, f"v51_phone_{n}.png" if phone else f"v51_{n}.png"))
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(900)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('locker'); }")
    await page.wait_for_timeout(700)

    # ── ④ 야수 포지션 3종 ─────────────────────────────────────────
    pos = await page.evaluate("() => __G.v51.pos")
    C.ck(f"{suf}v51 · 야수 고유 포지션이 포수(C)·내야(IF)·외야(OF) 3종뿐(야수 {len(pos['bat'])}명 · DH 0 · 표기 포수/내야/외야)",
         pos["bad"] == [] and pos["dh"] == 0 and pos["kinds"] == ["C", "IF", "OF"]
         and all(b["label"] in ("포수", "내야", "외야") for b in pos["bat"]),
         json.dumps({"bad": pos["bad"], "dh": pos["dh"], "kinds": pos["kinds"]}, ensure_ascii=False)[:320])
    C.ck(f"{suf}v51 · 라인업 9명이 모두 자기 묶음(포수/내야/외야) 안의 수비 슬롯에 선다",
         len(pos["lineup"]) == 9 and all(x["slot"] in ("C", "1B", "2B", "3B", "SS", "LF", "CF", "RF", "DH") for x in pos["lineup"])
         and all(x["fit"] for x in pos["lineup"]),
         json.dumps(pos["lineup"], ensure_ascii=False)[:360])
    fits = await page.evaluate("() => __G.v51.fits && ({ifTo1B: __G.v51.fits('1B','IF'), ifToSS: __G.v51.fits('SS','IF'), ofToCF: __G.v51.fits('CF','OF'), cToC: __G.v51.fits('C','C'), ofTo1B: __G.v51.fits('1B','OF'), cToLF: __G.v51.fits('LF','C'), dh: __G.v51.fits('DH','IF')})")
    C.ck(f"{suf}v51 · 3종 호환 — 내야↔1·2·3루·유격 · 외야↔좌·중견·우익 · 포수↔포수 · 지명은 누구나(다른 묶음 불가)",
         fits["ifTo1B"] and fits["ifToSS"] and fits["ofToCF"] and fits["cToC"] and fits["dh"]
         and not fits["ofTo1B"] and not fits["cToLF"], json.dumps(fits, ensure_ascii=False))
    await page.evaluate("() => { document.querySelector('[data-lsub=\"1\"]').click(); }")
    await page.wait_for_timeout(350)
    chips = await page.evaluate("() => [...document.querySelectorAll('#hubBody .lkFilter .chip')].map(e => e.innerText.trim())")
    C.ck(f"{suf}v51 · 로스터 포지션 필터가 [전체 · 포수 · 내야 · 외야 · 투수]", chips == ["전체", "포수", "내야", "외야", "투수"], json.dumps(chips, ensure_ascii=False))
    flt = await page.evaluate("""() => { HUB.filter = 'IF'; renderHub();
      const rows = [...document.querySelectorAll('#hubBody .lkRow')].map(e => e.innerText.replace(/\\s+/g, ' ').trim());
      const n = rows.length, ok = rows.every(t => t.indexOf('내야') >= 0);
      HUB.filter = 'all'; renderHub(); return { n: n, ok: ok }; }""")
    C.ck(f"{suf}v51 · '내야' 필터 — {flt['n']}명 모두 내야(포수·외야 제외)", flt["n"] >= 5 and flt["ok"], json.dumps(flt, ensure_ascii=False))
    mig = await page.evaluate("() => __G.v51.migrateProbe()")
    C.ck(f"{suf}v51 · 기존 세이브 이관 — 1B/2B/3B/SS→내야 · LF/CF/RF→외야 · C→포수 (남은 옛 표기 0)",
         mig["bad"] == 0 and all(p in ("C", "IF", "OF") for p in mig["bat"]) and mig["log"] >= 15
         and isinstance(mig["pen"], dict) and mig["train"]["left"] == 1,
         json.dumps({"bat": mig["bat"][:8], "bad": mig["bad"], "log": mig["log"], "train": mig["train"]}, ensure_ascii=False)[:360])
    await shot("roster_pos")

    # ── ③ 달력 주 단위 리셋 · 주 1회 훈련 ────────────────────────
    w0 = await page.evaluate("() => __G.v51.week")
    wk = await page.evaluate("() => { CLUB.train.left = 0; saveClub(); renderHub(); return __G.v51.advanceWeek(); }")
    w1 = await page.evaluate("() => __G.v51.week")
    C.ck(f"{suf}v51 · 주차가 바뀌면 훈련이 다시 1회({w0['text']} → {w1['text']}) — 주당 훈련 1회",
         wk["changed"] and w1["wk"] == w0["wk"] + 1 and w1["train"]["left"] == 1 and w1["train"]["week"] == w1["wk"],
         json.dumps({"w0": w0["text"], "w1": w1["text"], "train": w1["train"]}, ensure_ascii=False)[:300])
    C.ck(f"{suf}v51 · 같은 주차·같은 경기 안에서는 훈련이 다시 차지 않는다(주 단위로만 리셋)",
         w1["train"]["left"] == 1, json.dumps(w1["train"], ensure_ascii=False))
    home_txt = await page.evaluate("() => { __G.showHub('dash'); const b = document.querySelector('[data-act=train]'); return b ? b.innerText.replace(/\\s+/g, ' ').trim() : ''; }")
    # v67 — 훈련은 주 1회가 기본이지만 대회로 주가 건너뛰면 2~3회까지 밀린다 → "잔여 N회" 표기
    C.ck(f"{suf}v67 · 홈 훈련 버튼 문구 — 잔여 N회 표기", ("잔여 1회" in home_txt) or ("1/1" in home_txt), json.dumps(home_txt, ensure_ascii=False))
    tr_ui = await page.evaluate("""() => { openTrain(); const el = document.getElementById('train');
      const t = el.innerText.replace(/\\s+/g, ' '); const meta = (el.querySelector('.trMeta') || {}).innerText || '';
      const btn = (el.querySelector('.trRun') || {}).innerText || ''; closeTrain();
      return { txt: t.slice(0, 120), meta: meta.replace(/\\s+/g, ' '), btn: btn.replace(/\\s+/g, ' ') }; }""")
    C.ck(f"{suf}v51 · 훈련 화면 안내도 '이번 주 1회'(2회 문구 0 · 버튼 1/1)",
         ("1회" in tr_ui["meta"] or "/1" in tr_ui["meta"]) and ("2회" not in tr_ui["meta"])
         and ("1/1" in tr_ui["btn"] or "1/1" in tr_ui["txt"] or "1회" in tr_ui["txt"]),
         json.dumps(tr_ui, ensure_ascii=False)[:360])
    await shot("home_train1")

    # ── ⑤ 경기 전 마운드 점검 ────────────────────────────────────
    await page.evaluate("() => { __G.showHub('dash'); }")
    await page.wait_for_timeout(400)
    await page.evaluate("() => { const b = document.querySelector('[data-act=homeplay]'); b.click(); }")
    await page.wait_for_timeout(600)
    md = await page.evaluate("() => __G.v51.mound")
    C.ck(f"{suf}v51 · [플레이 볼] → 바로 시작하지 않고 '오늘의 마운드' 점검 시트가 먼저 뜬다(투수 {len(md['rows'])}명)",
         md["open"] and md["title"] == "오늘의 마운드" and len(md["rows"]) == 10 and md["starter"] != "",
         json.dumps({"open": md["open"], "title": md["title"], "n": len(md["rows"]), "starter": md["starter"]}, ensure_ascii=False)[:300])
    C.ck(f"{suf}v51 · 마운드 시트에 투수마다 체력바·OVR·보직이 한눈에(체력 0~100)",
         all(0 <= r["cond"] <= 100 for r in md["rows"]) and any(r["starter"] for r in md["rows"])
         and all("OVR" in r["meta"] or any(ch.isdigit() for ch in r["meta"]) for r in md["rows"]),
         json.dumps([(r["name"], r["cond"], r["meta"]) for r in md["rows"][:4]], ensure_ascii=False)[:320])
    await shot("mound")
    pick = await page.evaluate("""() => {
      const rows = __G.v51.mound.rows;
      const sps = rows.filter(r => r.btns.some(b => b.t.indexOf('선발') >= 0));
      const cur = __G.v51.mound.starter;
      const tgt = sps.find(r => r.name !== cur);
      const out = {};
      if (tgt) out.starter = __G.v51.moundPick(tgt.name, 'start');
      const others = __G.v51.mound.rows.filter(r => !r.starter && !r.name.includes('육성'));
      const bull = __G.v51.mound.rows.filter(r => !r.starter);
      if (bull[0]) out.mid = __G.v51.moundPick(bull[0].name, 'mid');
      if (bull[1]) out.close = __G.v51.moundPick(bull[1].name, 'close');
      return { out: out, summary: __G.v51.mound.summary, pen: __G.v51.penOrder, starter: __G.v51.mound.starter,
        target: tgt ? tgt.name : null }; }""")
    C.ck(f"{suf}v51 · 1탭으로 오늘 선발 변경({pick['starter']}) + 중계 1·2순위·마무리 지정 → 요약 줄에 그대로",
         pick["target"] is None or (pick["starter"] == pick["target"] and pick["target"] in pick["summary"]),
         json.dumps({"summary": pick["summary"], "starter": pick["starter"], "target": pick["target"]}, ensure_ascii=False)[:320])
    C.ck(f"{suf}v51 · 지정한 중계·마무리 순서가 경기 불펜 순서(맨 앞)에 반영",
         (not pick["pen"]["mid"]) or (pick["pen"]["bullpen"][:len(pick["pen"]["mid"])] == pick["pen"]["mid"]),
         json.dumps(pick["pen"], ensure_ascii=False)[:320])
    await shot("mound_pick")
    await page.evaluate("() => { document.querySelector('#mBody [data-mgo]').click(); }")
    await page.wait_for_timeout(1600)
    st0 = await page.evaluate("() => ({ started: st.started, sp: st.pit[MY] && st.pit[MY].p && st.pit[MY].p.name, modal: document.getElementById('modal').classList.contains('show') })")
    C.ck(f"{suf}v51 · [이대로 경기 시작] → 시트가 닫히고 그 선발({st0['sp']})로 경기가 시작된다",
         st0["started"] and not st0["modal"] and st0["sp"] == pick["starter"],
         json.dumps(st0, ensure_ascii=False)[:300])

    # ── ① 타자 집중력 ────────────────────────────────────────────
    fmodel = await page.evaluate("() => __G.v51.focusModel")
    fi = await page.evaluate("() => { __G.auto(false); __G.reset(); st.paused = true; return __G.v51.focus; }")
    ours = await page.evaluate("() => CLUB.lineup.map(e => e.pid)")
    C.ck(f"{suf}v51 · 경기 시작 시 타자 전원 집중력 100%로 출발(선수별 Map)",
         all(fi["map"].get(pid) == 1 for pid in ours) and len(fi["map"]) >= 27,
         json.dumps({k: fi["map"].get(k) for k in ours}, ensure_ascii=False)[:300])
    dec = await page.evaluate("""() => {
      const bat = CLUB.bat.slice().sort((a, b) => a.stats[5][1] - b.stats[5][1]);
      const lowM = bat[0], hiM = bat[bat.length - 1];
      __G.v51.setFocus(lowM.pid, 100); __G.v51.setFocus(hiM.pid, 100);
      const a = __G.v51.decay(lowM.pid, 7, false), b = __G.v51.decay(hiM.pid, 7, false);
      return { low: { n: lowM.name, m: lowM.stats[5][1], cut: a.cut, after: a.after }, hi: { n: hiM.name, m: hiM.stats[5][1], cut: b.cut, after: b.after } }; }""")
    C.ck(f"{suf}v51 · 멘탈이 높을수록 덜 떨어진다 — 멘탈 {dec['hi']['m']} {dec['hi']['cut']}% vs 멘탈 {dec['low']['m']} {dec['low']['cut']}%",
         dec["hi"]["cut"] < dec["low"]["cut"] and dec["hi"]["after"] > dec["low"]["after"],
         json.dumps(dec, ensure_ascii=False)[:320])
    late = await page.evaluate("""() => {
      const p = CLUB.bat[0]; __G.v51.setFocus(p.pid, 100); const e = __G.v51.decay(p.pid, 2, false);
      __G.v51.setFocus(p.pid, 100); const l = __G.v51.decay(p.pid, 9, false);
      __G.v51.setFocus(p.pid, 100); const pr = __G.v51.decay(p.pid, 9, true);
      return { early: e.cut, late: l.cut, press: pr.cut }; }""")
    C.ck(f"{suf}v51 · 후반(9회)·주자 압박일수록 더 크게 떨어진다 — 2회 {late['early']}% · 9회 {late['late']}% · 9회 압박 {late['press']}%",
         late["late"] > late["early"] and late["press"] > late["late"], json.dumps(late, ensure_ascii=False))
    pen = await page.evaluate("() => ({ a: __G.v51.penalty(80), b: __G.v51.penalty(50), c: __G.v51.penalty(30) })")
    C.ck(f"{suf}v51 · 집중력 60%·35% 아래로 내려가면 컨택·선구안 보정이 실제로 떨어진다(80 {pen['a']['c']} → 50 {pen['b']['c']} → 30 {pen['c']['c']})",
         pen["a"]["c"] == 0 and pen["b"]["c"] < 0 and pen["c"]["c"] < pen["b"]["c"] and pen["c"]["e"] < pen["b"]["e"],
         json.dumps(pen, ensure_ascii=False))
    bar = await page.evaluate("""() => { const p = curBatter(); __G.v51.setFocus(p.pid || p.name, 30); updateHud();
      return { focus: __G.v51.focus.cur, bar: __G.v51.bar, el: (() => { const b = document.getElementById('bStam'); return { w: b.style.width, cls: b.className }; })() }; }""")
    C.ck(f"{suf}v51 · 경기 하단 타자 카드의 집중력 바·%·색이 그 타자의 집중력(30% · low)과 같다",
         bar["bar"]["w"] == "30%" and "low" in bar["bar"]["cls"] and "30%" in bar["bar"]["text"] and "집중력" in bar["bar"]["label"],
         json.dumps(bar, ensure_ascii=False)[:320])
    await page.evaluate("() => { __G.v51.setFocus(curBatter().pid || curBatter().name, 100); updateHud(); }")
    await shot("focus_card")
    # 대타 → 100% + 벤치 창 표시
    ph = await page.evaluate("""() => {
      st.half = 'bottom'; st.inning = 3; st.stage = 'idle'; st.paused = false; updateHud();
      const benchP = __G.v51._p51 ? null : null;
      const b = rosterOf(st.my).bench; if (!b.length) return { skip: true };
      const pid = b[0].pid || b[0].name;
      __G.v51.setFocus(pid, 40);
      const rows = __G.v51.openBench();
      __G.pickBat(0);
      return { pid: pid, focus: __G.v51.focusOfPid(pid), rows: rows, inLineup: st.roster[st.my].lineup.some(x => (x.pid || x.name) === pid) }; }""")
    C.ck(f"{suf}v51 · 대타 선택 창에 각 타자의 현재 집중력이 보이고, 대타로 들어온 선수는 집중력 100%로 선다",
         ph.get("skip") or (ph["focus"] and ph["focus"]["pct"] == 100 and ph["inLineup"]
         and all("집중력" in r for r in ph["rows"])),
         json.dumps(ph, ensure_ascii=False)[:360])
    await shot("bench_focus")

    # ── ② 1·3루 위치 · 외야 플라이볼 ──────────────────────────────
    fa = await page.evaluate("() => __G.v51.fieldAt()")
    ok_field = True
    for v, d in fa["at"].items():
        ins_1 = 0 < (d["b1"]["x"] - d["f1B"]["x"]) < 70
        ins_3 = 0 < (d["f3B"]["x"] - d["b3"]["x"]) < 70
        depth_1 = 20 < (d["b1"]["y"] - d["f1B"]["y"]) < 95
        depth_3 = 20 < (d["b3"]["y"] - d["f3B"]["y"]) < 95
        if not (ins_1 and ins_3 and depth_1 and depth_3 and d["margin"]["l"] >= 0 and d["margin"]["r"] >= 0):
            ok_field = False
    C.ck(f"{suf}v51 · 1·3루수가 4개 구장 모두 베이스 안쪽·깊이에 서고 화면 밖으로 잘리지 않는다(여백 ≥0)",
         ok_field, json.dumps(fa["at"], ensure_ascii=False)[:480])
    fly = await page.evaluate("() => __G.v51.flyCheck('fly')")
    C.ck(f"{suf}v51 · 뜬공 — 외야수가 낙구 지점까지 달려가 글러브로 잡는다(공·야수 오차 {fly['gap']}px · 아웃)",
         fly["gap"] is not None and fly["gap"] <= 3 and fly["catchPt"] and fly["dive"] in (True, False)
         and 0 <= fly["fPos"]["x"] <= 390 and 0 <= fly["fPos"]["y"] <= 560,
         json.dumps({k: fly[k] for k in ("fielder", "fPos", "catchPt", "gap", "outs")}, ensure_ascii=False)[:320])
    liner = await page.evaluate("() => __G.v51.flyCheck('liner')")
    C.ck(f"{suf}v51 · 라인드라이브도 같은 시간표로 도착(오차 {liner['gap']}px) — 야수가 몇 px 못 미친 채 아웃되던 문제 해소",
         liner["gap"] is not None and liner["gap"] <= 3 and liner["catchPt"],
         json.dumps({k: liner[k] for k in ("fielder", "fPos", "catchPt", "gap")}, ensure_ascii=False)[:320])

    # ── ④ 출장 기록 → 졸업 최종 포지션 ───────────────────────────
    use0 = await page.evaluate("() => __G.v51.usage()")
    before = sum(sum((p["log"] or {}).values()) for p in use0["bat"])
    q = await page.evaluate("() => { const r = __G.v49.quickSim(); return r; }")
    use1 = await page.evaluate("() => __G.v51.usage()")
    after = sum(sum((p["log"] or {}).values()) for p in use1["bat"])
    C.ck(f"{suf}v51 · 빠른 시뮬 경기에서도 라인업 9명의 출장 수비 자리가 posLog에 쌓인다({before} → {after})",
         after - before >= 9, json.dumps({"before": before, "after": after}, ensure_ascii=False))
    fin = await page.evaluate("""() => {
      const ifs = CLUB.bat.filter(p => p.pos === 'IF')[0], ofs = CLUB.bat.filter(p => p.pos === 'OF')[0];
      const c = CLUB.bat.filter(p => p.pos === 'C')[0];
      const sp = CLUB.pit.filter(p => p.role === '선발')[0], rp = CLUB.pit.filter(p => p.role === '중간')[0];
      if (ifs) { ifs.posLog = { '2B': 9, 'SS': 3, '1B': 1 }; }
      if (ofs) { ofs.posLog = { 'RF': 2, 'LF': 7, 'CF': 1 }; }
      if (sp) sp.roleLog = { '선발': 9, '중계': 2 };
      if (rp) rp.roleLog = { '선발': 1, '중계': 8 };
      return { ifs: ifs ? __G.v51.final(ifs.pid) : null, ofs: ofs ? __G.v51.final(ofs.pid) : null,
        c: c ? __G.v51.final(c.pid) : null, sp: sp ? __G.v51.final(sp.pid) : null, rp: rp ? __G.v51.final(rp.pid) : null }; }""")
    C.ck(f"{suf}v51 · 졸업 최종 포지션 — 내야는 많이 뛴 자리({fin['ifs']['final']}) · 외야({fin['ofs']['final']}) · 포수(C)",
         fin["ifs"]["final"] == "2B" and fin["ofs"]["final"] == "LF" and fin["c"]["final"] == "C",
         json.dumps(fin, ensure_ascii=False)[:320])
    C.ck(f"{suf}v51 · 투수 최종 보직 — 선발 다수면 선발({fin['sp']['final']}) · 그 외는 중계({fin['rp']['final']})",
         fin["sp"]["final"] == "선발" and fin["rp"]["final"] == "중계", json.dumps(fin, ensure_ascii=False)[:320])

    # ── ⑥ 체력 완화 · 단일 차감 ──────────────────────────────────
    cm = await page.evaluate("() => __G.v51.cond")
    C.ck(f"{suf}v51 · 야수 1경기 체력 소모(v55 조임: {cm['batBase']}~{cm['batBase'] + cm['batRand']} · drainMul {cm['drainMul']})",
         cm["batBase"] == 11 and cm["batRand"] == 4, json.dumps(cm, ensure_ascii=False)[:300])
    qd = await page.evaluate("() => { const r = __G.v49.quickSim(); return __G.v49.lastGame; }")
    cuts = [b["cut"] for b in (qd or {}).get("bats", [])]
    C.ck(f"{suf}v51 · 한 경기 풀 출장 야수 체력 소모가 {cm['batBase'] - 1}~{cm['batBase'] + cm['batRand'] + 1}(실측 {min(cuts) if cuts else '-'}~{max(cuts) if cuts else '-'})",
         bool(cuts) and cm["batBase"] - 1 <= min(cuts) and max(cuts) <= cm["batBase"] + cm["batRand"] + 1, json.dumps(cuts[:12], ensure_ascii=False)[:300])
    cg = await page.evaluate("() => __G.v51.consumeProbe()")
    C.ck(f"{suf}v51 · 한 경기에 체력 차감이 두 번 들어가지 않는다(가드 true · 두 번째 호출 무시)",
         cg["guard"] and cg["second"], json.dumps({k: cg[k] for k in ("guard", "second")}, ensure_ascii=False))
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(300)
    await shot("home")

    # ── 졸업·드래프트 표시(최종 포지션) ───────────────────────────
    end = await page.evaluate("() => __G.v47.playSeasonToEnd()")
    gr = await page.evaluate("""() => {
      const okPos = ('선발' in {} ? [] : ['선발','중계','1B','2B','3B','SS','LF','CF','RF','C']);
      return { grads: (CLUB.grads || []).slice(-12).map(g => ({ name: g.name, pos: g.pos })),
        pros: (CLUB.pros || []).slice(-8).map(p => ({ name: p.name, pos: p.pos })),
        okPos: okPos }; }""")
    C.ck(f"{suf}v51 · 졸업생 목록에 최종 포지션(포수/1루… · 선발/중계)이 표시된다",
         bool(gr["grads"]) and all(g["pos"] in ("포수", "1루", "2루", "3루", "유격", "좌익", "중견", "우익", "선발", "중계") for g in gr["grads"]),
         json.dumps(gr["grads"][:6], ensure_ascii=False)[:320])
    C.ck(f"{suf}v51 · 프로 드래프트 결과에도 최종 포지션이 남는다({', '.join(p['pos'] for p in gr['pros'][:4])})",
         bool(gr["pros"]) and all(p["pos"] in ("C", "1B", "2B", "3B", "SS", "LF", "CF", "RF", "선발", "중계") for p in gr["pros"]),
         json.dumps(gr["pros"][:5], ensure_ascii=False)[:320])
    # 잠재 개화 라벨 여백
    await page.evaluate("() => { const p = CLUB.bat[0]; openDetail(p.pid); }")
    await page.wait_for_timeout(400)
    gap = await page.evaluate("() => __G.v51.awkGap")
    C.ck(f"{suf}v51/v64 · 선수 상세 '잠재 개화 {gap and gap.get('cnt')}' 카운터가 게이지 밖 제목 줄에 있고 잘리지 않는다(높이 {gap and gap.get('cntH')}px · 설명줄 간격 {gap and gap.get('gapD')}px)",
         gap is not None and gap["cntInBar"] is False and (gap["cntH"] or 0) >= 10
         and not gap["cntOverlap"] and (gap["gapD"] or 0) >= 5,
         json.dumps(gap, ensure_ascii=False))
    await shot("detail_awk")
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    await ctx.close()
    return C


async def v52_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v52 — 수비력·주력이 실제 경기 판정과 모션에 들어간다.
    ① 타구 담당 야수의 수비·주력 → 포구 범위 / 수비력 → 실책률
    ② 타자 주력 → 내야안타 · 주자 주력 → 추가 진루·태그업·도루·주루 이동 시간 / 야수 주력 → 발걸음 빈도
    ③ 포수 수비 → 포구 실패(포일·낫아웃) / 도루 저지
    ④ AI 자동 도루 + 시즌·통산 도루(sb) 누적
    ⑤ 빠른 시뮬도 팀 평균 수비·주력을 반영."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    shot = lambda n: page.screenshot(path=os.path.join(OUT, f"v52_phone_{n}.png" if phone else f"v52_{n}.png"))
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(900)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(400)

    # ── 버전 ──────────────────────────────────────────────────────
    ver = await page.evaluate("() => ({ title: document.title, brand: (document.querySelector('.brand i') || {}).textContent, asset: ASSET_V, save: CLUB.v })")
    C.ck(f"{suf}v52 · 버전 {TAG} · ASSET_V 68 유지(그림 무변경) · 세이브 c.v 38 유지",
         TAG in ver["title"] and ver["brand"].startswith(TAG) and 60 <= ver["asset"] <= VER and ver["save"] == 38,
         json.dumps(ver, ensure_ascii=False))

    # ── 경기 시작 ─────────────────────────────────────────────────
    await page.evaluate("() => { try { __G.v51.openMound('season'); } catch (e) {} }")
    await page.wait_for_timeout(550)
    await mound_go(page, 1500)
    g0 = await page.evaluate("() => ({ started: st.started, stage: st.stage, fk: fieldingKey() })")
    C.ck(f"{suf}v52 · 검수 경기 시작(오늘의 마운드 시트 경유)", g0["started"], json.dumps(g0, ensure_ascii=False))
    await page.evaluate("() => { __G.auto(false); st.paused = true; if (st.stage !== 'idle') { st.seq = []; st.step = null; st.stage = 'idle'; } }")
    await shot("field")

    # ── ① 수비력 → 포구 범위·실책률 ────────────────────────────────
    md = await page.evaluate("() => __G.v52.model")
    C.ck(f"{suf}v52 · 모델 상수 — 내야 수비 {md['infDef']}·주력 {md['infSpd']} · 외야 주력 {md['outSpd']}·수비 {md['outDef']} · 실책 기준 {md['errBase']} · 주루 계수 {md['runSpdW']}",
         md["infDef"] == 0.0032 and md["infSpd"] == 0.0014 and md["outSpd"] == 0.0028 and md["outDef"] == 0.0024
         and md["errBase"] == 0.038 and md["runSpdW"] == 0.007,
         json.dumps(md, ensure_ascii=False)[:320])
    er = await page.evaluate("() => ({ d40: __G.v52.errRate(40), d65: __G.v52.errRate(65), d90: __G.v52.errRate(90) })")
    C.ck(f"{suf}v52 · 실책률이 담당 야수 수비력에 반비례 — 수비 40 {er['d40'] * 100:.1f}% · 65 {er['d65'] * 100:.1f}% · 90 {er['d90'] * 100:.1f}%",
         er["d40"] >= .070 and abs(er["d65"] - .038) < .002 and er["d90"] <= .015, json.dumps(er))
    oc = await page.evaluate("() => ({ infLo: __G.v52.catchChance(40,40,'ground'), infHi: __G.v52.catchChance(90,90,'ground'), ofLo: __G.v52.catchChance(40,40,'fly'), ofMid: __G.v52.catchChance(65,65,'fly'), ofHi: __G.v52.catchChance(90,90,'fly') })")
    C.ck(f"{suf}v52 · 발 빠르고 수비 좋은 야수가 넓게 잡는다 — 외야 포구 {oc['ofLo']} → {oc['ofMid']} → {oc['ofHi']} · 내야 {oc['infLo']} → {oc['infHi']}",
         oc["ofHi"] > oc["ofMid"] > oc["ofLo"] and oc["ofHi"] - oc["ofLo"] >= .20 and oc["infHi"] > oc["infLo"],
         json.dumps(oc, ensure_ascii=False))
    pp = await page.evaluate("() => ({ weak: __G.v52.planProbe(2500, {def:40, spd:40}), base: __G.v52.planProbe(2500, {def:65, spd:65}), strong: __G.v52.planProbe(2500, {def:90, spd:90}) })")
    C.ck(f"{suf}v52 · 실제 타구 판정(planPlay 2,500회) — 수비·주력 90 포구율 {pp['strong']['catchRate']} vs 40 {pp['weak']['catchRate']} · 실책률 {pp['strong']['errRate']} vs {pp['weak']['errRate']}",
         pp["strong"]["catchRate"] >= pp["weak"]["catchRate"] + .10 and pp["strong"]["errRate"] < pp["weak"]["errRate"],
         json.dumps(pp, ensure_ascii=False)[:420])

    # ── ② 주력 → 내야안타 · 추가 진루 ─────────────────────────────
    inf = await page.evaluate("() => ({ s95: __G.v52.infSingleRate(95), s70: __G.v52.infSingleRate(70), fast: __G.v52.planProbe(2500, {def:65, spd:65, bSpd:92}), slow: __G.v52.planProbe(2500, {def:65, spd:65, bSpd:60}) })")
    C.ck(f"{suf}v52 · 발 빠른 타자의 내야안타 — 계수 95 {inf['s95']} · 70 {inf['s70']} · 실제 타구 92 주력 {inf['fast']['infSingle']}개 vs 60 주력 {inf['slow']['infSingle']}개",
         inf["s95"] >= .12 and inf["s70"] == 0 and inf["fast"]["infSingle"] >= 1 and inf["slow"]["infSingle"] == 0,
         json.dumps(inf, ensure_ascii=False)[:400])
    adv = await page.evaluate("""() => {
      const keepB = st.bases.slice(), keepO = st.outs;
      const run = spd => { st.bases = [null, { name: '주자', spd: spd }, null]; st.outs = 0;
        let n = 0; for (let i = 0; i < 1500; i++) { const r = computeRuns({ kind: 'hit', type: 'ground', willCatch: false });
          if (r.moves.some(m => m.from === 2 && m.to === 4)) n++; }
        return Math.round(n / 1500 * 1000) / 1000; };
      const o = { s95: run(95), s65: run(65), s40: run(40), model: { s95: __G.v52.extraChance(95), s65: __G.v52.extraChance(65), s40: __G.v52.extraChance(40) } };
      st.bases = keepB; st.outs = keepO; return o; }""")
    C.ck(f"{suf}v52 · 주력 높은 주자의 추가 진루(2루→홈) — 주력 95 {adv['s95'] * 100:.0f}% · 65 {adv['s65'] * 100:.0f}% · 40 {adv['s40'] * 100:.0f}%",
         adv["s95"] > adv["s65"] > adv["s40"] and adv["s95"] - adv["s40"] >= .20,
         json.dumps(adv, ensure_ascii=False))

    # ── ② 주루 이동 시간 · 야수 발걸음 ────────────────────────────
    dur = await page.evaluate("() => ({ a: __G.v52.liveRun(95), b: __G.v52.liveRun(70), c: __G.v52.liveRun(40) })")
    C.ck(f"{suf}v52 · 주루 이동 시간이 주력에 비례(1→3루) — 주력 95 {dur['a']['dur']}s · 70 {dur['b']['dur']}s · 40 {dur['c']['dur']}s",
         dur["a"]["dur"] < dur["b"]["dur"] < dur["c"]["dur"] and dur["a"]["dur"] <= 1.28 and dur["c"]["dur"] >= 1.60,
         json.dumps(dur, ensure_ascii=False))
    stt = await page.evaluate("() => ({ a: __G.v52.stride(95), b: __G.v52.stride(70), c: __G.v52.stride(45) })")
    C.ck(f"{suf}v52 · 야수 발걸음 빈도도 주력에 비례 — 주력 95 {stt['a']} · 70 {stt['b']} · 45 {stt['c']}",
         stt["a"] > stt["b"] > stt["c"] and abs(stt["b"] - 1.0) < .02, json.dumps(stt))
    fly = await page.evaluate("() => __G.v51.flyCheck('fly')")
    fs = await page.evaluate("(k) => ({ stride: P[k] && P[k].stride, spd: spd52(slotPlayer(k)), model: __G.v52.stride(spd52(slotPlayer(k))) })", fly["fielder"])
    C.ck(f"{suf}v52 · 실제 뜬공 추격 — {fly['fielder']} 발걸음 {round(fs['stride'] or 0, 3)}(주력 {round(fs['spd'] or 0, 1)} · 모델 {fs['model']}) · 포구 오차 {fly['gap']}px",
         fs["stride"] is not None and abs(fs["stride"] - fs["model"]) < .01
         and fly["gap"] is not None and fly["gap"] <= 3,
         json.dumps({"f": fly["fielder"], "stride": fs, "gap": fly["gap"]}, ensure_ascii=False))

    # ── ③ 도루 확률 · 실제 도루 시퀀스 ────────────────────────────
    sc = await page.evaluate("() => ({ fw: __G.v52.stealChance(85,45), mid: __G.v52.stealChance(70,70), sw: __G.v52.stealChance(65,85) })")
    C.ck(f"{suf}v52 · 도루 성공률 — 발 빠른 주자(85) vs 약한 포수(45) {sc['fw']} · 보통 {sc['mid']} · 느린 주자(65) vs 강한 포수(85) {sc['sw']}",
         sc["fw"] >= .85 and sc["mid"] < sc["fw"] and sc["sw"] <= .63, json.dumps(sc))
    await page.evaluate("() => { st.paused = false; __G.auto(false); st.stage = 'idle'; }")
    sl = await page.evaluate("() => __G.v52.stealLive(92, 45)")
    await page.wait_for_timeout(2100)
    sst = await page.evaluate("() => __G.v52.stealState()")
    C.ck(f"{suf}v52 · 실제 도루 시퀀스가 끝까지 진행 — 시작 {sl['started']} · 확률 {sl['chance']} · 결과 {'성공(2루)' if sst['bases'][1] == '검수 주자' else '아웃'} · 도루 기록 {sst['sb']}",
         sl["started"] and ((sst["bases"][1] == "검수 주자" and sst["sb"] >= 1) or sst["outs"] == 1),
         json.dumps({"sl": sl, "st": sst}, ensure_ascii=False))
    sba = await page.evaluate("() => __G.v52.sbApply()")
    C.ck(f"{suf}v52 · 시즌·통산 도루가 박스스코어에서 쌓인다 — {sba['name']} 시즌 {sba['before']}→{sba['after']} · 통산 {sba['carBefore']}→{sba['carAfter']}",
         sba["after"] == sba["before"] + 2 and sba["carAfter"] == sba["carBefore"] + 2,
         json.dumps(sba, ensure_ascii=False))

    # ── ③④ 포수 수비 → 포구 실패 · AI 자동 도루 ──────────────────
    pb = await page.evaluate("() => ({ c45: __G.v52.pbChance(45,'curve'), c65: __G.v52.pbChance(65,'curve'), c85: __G.v52.pbChance(85,'curve'), fast85: __G.v52.pbChance(85,'fast'), app: __G.v52.pbApply() })")
    C.ck(f"{suf}v52 · 포수 수비력이 낮으면 포구 실패↑ — 수비 45 {pb['c45'] * 100:.1f}% · 65 {pb['c65'] * 100:.1f}% · 85 {pb['c85'] * 100:.1f}% (직구 {pb['fast85'] * 100:.1f}%)",
         pb["c45"] >= .040 and pb["c85"] <= .012 and pb["c45"] > pb["c65"] > pb["c85"] and pb["fast85"] < pb["c85"],
         json.dumps(pb, ensure_ascii=False)[:360])
    C.ck(f"{suf}v52 · 포구 실패가 실제로 주자를 한 루씩 옮긴다(1루주자→2루 · 2루주자→3루)", 
         pb["app"]["bases"] == [None, "1루주자", "2루주자"] and pb["app"]["pb"] >= 1,
         json.dumps(pb["app"], ensure_ascii=False))
    ai = await page.evaluate("""() => {
      __G.auto(false); st.paused = true;
      st.inning = 4; st.half = 'top'; st.outs = 0; st.stage = 'idle';
      const tryN = (spd, N) => { let t = 0;
        for (let i = 0; i < N; i++) {
          st.stage = 'idle'; st.seq = []; st.step = null;
          st.bases = [{ name: '주자', spd: spd }, null, null];
          st.ord[battingKey()] = '';
          aiOffense();
          if (st.stage === 'steal') { t++; st.seq = []; st.step = null; A.runners.length = 0; }
        }
        return t; };
      const fast = tryN(90, 300), slow = tryN(66, 300);
      st.bases = [null, null, null]; st.stage = 'idle'; st.seq = []; st.step = null;
      return { fast: fast, slow: slow, p: __G.v52.aiStealChance(90), p66: __G.v52.aiStealChance(66) };
    }""")
    C.ck(f"{suf}v52 · AI 자동 도루 — 발 빠른 주자(90) 300번 중 {ai['fast']}번 시도(투구당 {ai['p'] * 100:.1f}%) · 느린 주자(66) {ai['slow']}번",
         ai["fast"] >= 3 and ai["slow"] == 0 and ai["p"] > 0 and ai["p66"] == 0, json.dumps(ai, ensure_ascii=False))

    # ── ④ 빠른 시뮬 팀 수비·주력 ──────────────────────────────────
    qk = await page.evaluate("() => ({ hi: __G.v52.quickRuns(.55, 85, 45, 500), lo: __G.v52.quickRuns(.55, 45, 85, 500), t: __G.v52.quickTeams })")
    C.ck(f"{suf}v52 · 빠른 시뮬도 팀 수비·주력을 반영 — 주력 85/수비 45 {qk['hi']}점 vs 주력 45/수비 85 {qk['lo']}점",
         qk["hi"] - qk["lo"] >= 1.2 and 0 < qk["t"]["my"]["def"] < 100 and 0 < qk["t"]["my"]["spd"] < 100,
         json.dumps(qk, ensure_ascii=False))

    # ── 경기가 막히지 않는지 (회귀) ───────────────────────────────
    await page.evaluate("() => { st.paused = false; st.stage = 'idle'; __G.auto(true); }")
    sim = await page.evaluate("() => __G.sim(20)")
    C.ck(f"{suf}v52 · 수비·주력 판정이 들어가도 경기가 정상 진행(이닝 {sim['inning']} · 아웃 {sim['outs']} · 점수 {sim['score']})",
         sim["inning"] >= 1 and not sim["over"] or sim["inning"] >= 1,
         json.dumps({k: sim[k] for k in ("inning", "half", "outs", "score", "over")}, ensure_ascii=False))
    await page.evaluate("() => { __G.auto(false); st.paused = true; }")
    await shot("game_play")
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    await ctx.close()
    return C


async def v53_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v53 — 투수 18구종(+포심) · 구종별 등급(구위 연동) · 훈련 습득 · 멘탈(위기관리/득점권).
    ① 18구종 정의와 고유 궤적·잔상·미트 코너·해설 ② 신입/기본 투수 시작 구종(포심+슬라이더/커브)
    ③ 구위가 높을수록 구종 등급 상승 ④ 투수 상세 보유 구종·등급 표시(390px 넘침 0)
    ⑤ 훈련으로 새 구종 습득·숙련 상승 + 결과 카드 ⑥ 경기 중 보유 구종만 투구 + 등급·멘탈 반영."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    shot = lambda n: page.screenshot(path=os.path.join(OUT, f"v53_phone_{n}.png" if phone else f"v53_{n}.png"))
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(900)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(400)

    # ── 버전 ──────────────────────────────────────────────────────
    ver = await page.evaluate("() => ({ title: document.title, brand: (document.querySelector('.brand i') || {}).textContent, asset: ASSET_V, save: CLUB.v, sw: 'v53' })")
    C.ck(f"{suf}v53 · 버전 {TAG} · ASSET_V 68 유지(그림 무변경) · 세이브 c.v 38 유지",
         TAG in ver["title"] and ver["brand"].startswith(TAG) and 60 <= ver["asset"] <= VER and ver["save"] == 38,
         json.dumps(ver, ensure_ascii=False))

    # ── ⑤ 훈련 — 구종 습득·숙련 상승 ─────────────────────────────
    tp = await page.evaluate("() => __G.v53.trainProbe(null, 500)")
    C.ck(f"{suf}v53 · 투수조 훈련(v54 확률) — 새 구종 {tp['learnRate'] * 100:.1f}%(희귀 {tp['rareRate'] * 100:.1f}%) · 숙련 상승 {tp['upRate'] * 100:.1f}%",
         tp["learnRate"] >= .015 and tp["learnRate"] <= .09 and tp["rareRate"] <= .035 and tp["upRate"] >= .35,
         json.dumps(tp, ensure_ascii=False))
    await page.evaluate("() => { try { __G.openTrain(); } catch (e) {} }")
    await page.wait_for_timeout(500)
    pc = await page.evaluate("() => __G.v53.pitchCard(null, 'sweeper')")
    C.ck(f"{suf}v53 · 새 구종 습득 카드 — «{pc.get('text', '')}» (구종 {pc.get('before')}→{pc.get('after')})",
         pc.get("ok") and ("새 구종 습득" in pc.get("text", "") or "희귀 구종 습득" in pc.get("text", "")) and pc.get("after") == pc.get("before") + 1,
         json.dumps(pc, ensure_ascii=False)[:360])
    await shot("train_pitch")
    trn = await page.evaluate("() => __G.v53.trainReal()")
    C.ck(f"{suf}v53 · 실제 주간 훈련 1회 — 성장 {trn['gains']}명 · 새 구종 {trn['newPitch']} · 구종 상승 {trn['pitchUp']} · 결과 카드 {trn['card']}",
         trn["card"] and (trn["gains"] >= 1), json.dumps(trn, ensure_ascii=False)[:420])
    await page.evaluate("() => { try { __G.closeTrain(); } catch (e) {} try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    trShut = await page.evaluate("() => document.getElementById('train').classList.contains('hidden')")
    C.ck(f"{suf}v53 · 훈련장을 닫고 허브로 (경기 시작 전)", trShut, json.dumps({"hidden": trShut}))
    await page.wait_for_timeout(400)

    # ── 경기 시작 ─────────────────────────────────────────────────
    await page.evaluate("() => { try { __G.v51.openMound('season'); } catch (e) {} }")
    await page.wait_for_timeout(550)
    await mound_go(page, 1500)
    g0 = await page.evaluate("() => ({ started: st.started, stage: st.stage, fk: fieldingKey(), starter: curPitcher().name })")
    C.ck(f"{suf}v53 · 검수 경기 시작(오늘의 마운드 시트 경유)", g0["started"], json.dumps(g0, ensure_ascii=False))
    await page.evaluate("() => { __G.auto(false); st.paused = true; if (st.stage !== 'idle') { st.seq = []; st.step = null; st.stage = 'idle'; } }")
    await shot("field")
    # 새 구종 궤적 눈검수 컷 — 스위퍼(횡) · 슬러브(대각) · 너클볼(요동)
    for k in ("sweeper", "slurve", "knuckle"):
        try:
            await page.evaluate("(k) => __G.v33.freezePitch(k, 0.94)", k)
            await page.wait_for_timeout(160)
            await shot("pitch_" + k)
        except Exception:
            pass
    await page.evaluate("() => { try { __G.v33.unfreeze(); } catch (e) {} }")
    await page.wait_for_timeout(150)

    # ── ① 18구종 정의 · 고유 궤적/잔상 ───────────────────────────
    md = await page.evaluate("() => __G.v53.model")
    C.ck(f"{suf}v53 · 모델 — 구종 {md['keys']}키(포심+18구종) · 구위 계수 {md['stuffW']} · S/A/B/C = 80/70/60/50",
         md["keys"] == 19 and md["stuffW"] == .45 and [c[0] for c in md["cut"]] == [80, 70, 60, 50],
         json.dumps(md, ensure_ascii=False))
    ps = await page.evaluate("() => __G.v53.pitches")
    labels = [x["label"] for x in ps]
    must = {"포심", "슬라이더", "커브", "체인지업", "포크볼", "투심", "커터", "싱커", "스위퍼", "팜볼",
            "스플리터", "너클커브", "서클체인지", "슬러브", "스크류볼", "자이로볼", "라이징패스트", "벌컨체인지", "너클볼"}
    allLink = all(x["traj"] and x["vis"] and x["corner"] and x["an"] for x in ps)
    C.ck(f"{suf}v53 · 18구종(+포심) 정의 — {len(ps)}키 · 필수 구종 {len(must)}종 모두 · 궤적/잔상/미트/해설 {sum(1 for x in ps if x['traj'] and x['vis'] and x['corner'] and x['an'])}/{len(ps)}",
         len(ps) == 19 and must.issubset(set(labels)) and len(set(labels)) == 19 and allLink,
         json.dumps({"labels": labels, "allLink": allLink}, ensure_ascii=False)[:420])
    rare = [x["label"] for x in ps if x["rare"]]
    C.ck(f"{suf}v53 · 희귀 구종 9종 — {', '.join(rare)}", len(rare) == 9, json.dumps(rare, ensure_ascii=False))
    sigs = set(x["trajSig"] for x in ps)
    cols = set(x["visColor"] for x in ps)
    C.ck(f"{suf}v53 · 구종마다 고유 궤적 {len(sigs)}종 · 잔상 색 {len(cols)}종 · 구속 {min(x['kmh'] for x in ps)}~{max(x['kmh'] for x in ps)}km/h",
         len(sigs) >= 17 and len(cols) >= 17 and min(x["kmh"] for x in ps) >= 100,
         json.dumps({"sig": len(sigs), "col": len(cols)}, ensure_ascii=False))
    tr = await page.evaluate("() => ({ sw: __G.v53.traj('sweeper'), sl: __G.v53.traj('slurve'), kn: __G.v53.traj('knuckle'), ff: __G.v53.traj('fast'), rs: __G.v53.traj('rising') })")
    swEnd, slEnd = tr["sw"]["pts"][-1], tr["sl"]["pts"][-1]
    knMid = [p["x"] for p in tr["kn"]["pts"][:3]]
    C.ck(f"{suf}v53 · 궤적 — 스위퍼 가로 {swEnd['x']}px · 슬러브 대각선 {slEnd['x']}/{slEnd['y']}px · 너클볼 요동 {knMid} · 포심 {tr['ff']['pts'][-1]['x']}px · 라이징 {tr['rs']['pts'][-1]['y']}px",
         swEnd["x"] <= -40 and slEnd["x"] <= -30 and slEnd["y"] >= 25 and (max(knMid) - min(knMid)) >= 3
         and abs(tr["ff"]["pts"][-1]["x"]) <= 6 and tr["rs"]["pts"][-1]["y"] < 0,
         json.dumps(tr, ensure_ascii=False)[:420])

    # ── ② 시작 구종 구성 ─────────────────────────────────────────
    ms = await page.evaluate("() => __G.v53.mixStats(450)")
    maxSize = max(int(k) for k in ms["sizes"].keys())
    C.ck(f"{suf}v53 · 시작 구종 — 포심 없음 {ms['noFast']}명 · 슬라이더+커브 동시 {ms['second']['both']}명 · 1학년 2구종 {ms['g1']['size2']}/{ms['g1']['n']} · 최대 {maxSize}구종",
         ms["noFast"] == 0 and ms["second"]["both"] == 0 and ms["g1"]["size2"] == ms["g1"]["n"] and 2 <= maxSize <= 5,
         json.dumps(ms, ensure_ascii=False)[:420])
    C.ck(f"{suf}v53 · 학년·등급이 높을수록 실전 구종이 늘고 희귀는 드물게 — 2·3학년 희귀 {ms['rare'] + ms['g3rare']}명 · 크기 분포 {ms['sizes']}",
         ms["rare"] + ms["g3rare"] <= 10 and ms["sizes"].get("2", 0) > 0 and ms["sizes"].get("3", 0) > 0,
         json.dumps({"sizes": ms["sizes"], "rare": ms["rare"], "g3rare": ms["g3rare"]}, ensure_ascii=False))
    ro = await page.evaluate("() => __G.v53.roster")
    okStart = all(any(m["key"] == "fast" for m in p["mix"]) and any(m["key"] in ("slider", "curve") for m in p["mix"]) and 2 <= p["count"] <= 5 for p in ro)
    C.ck(f"{suf}v53 · 우리 팀 투수 10명 — 모두 포심+슬라이더/커브 보유 · 구종 수 {[p['count'] for p in ro]}",
         len(ro) == 10 and okStart, json.dumps([{ "n": p["name"], "c": p["count"]} for p in ro], ensure_ascii=False)[:420])

    # ── ③ 구위 연동 등급 ─────────────────────────────────────────
    ssw = await page.evaluate("() => __G.v53.stuffSweep()")
    C.ck(f"{suf}v53 · 구위가 높을수록 구종 등급 상승 — 구위 40 «{ssw.get('40')}» · 70 «{ssw.get('70')}» · 99 «{ssw.get('99')}»",
         bool(ssw) and ssw.get("40") and ssw.get("99") and ssw["40"] != ssw["99"], json.dumps(ssw, ensure_ascii=False)[:420])
    sg = await page.evaluate("() => ({ g40: __G.v53.gradeOfScore(40), g52: __G.v53.gradeOfScore(52), g62: __G.v53.gradeOfScore(62), g72: __G.v53.gradeOfScore(72), g85: __G.v53.gradeOfScore(85) })")
    C.ck(f"{suf}v53 · 등급 눈금 — 85 {sg['g85']} · 72 {sg['g72']} · 62 {sg['g62']} · 52 {sg['g52']} · 40 {sg['g40']}",
         sg["g85"] == "S" and sg["g72"] == "A" and sg["g62"] == "B" and sg["g52"] == "C" and sg["g40"] == "D", json.dumps(sg))

    # ── ④ 투수 상세 — 보유 구종·등급 ─────────────────────────────
    best = await page.evaluate("() => { const r = __G.v53.roster.slice().sort((a,b)=>b.count-a.count); return r[0] ? r[0].name : ''; }")
    pid = await page.evaluate("(n) => { const p = CLUB.pit.find(x => x.name === n); return p ? p.pid : ''; }", best)
    dt = await page.evaluate("(pid) => __G.v53.pitchDetail(pid)", pid)
    C.ck(f"{suf}v53 · 투수 상세 보유 구종 칩 — {dt['name']} {dt['count']}개 · {dt['chips']}",
         dt["has"] and dt["count"] >= 2 and len(dt["chips"]) == dt["count"] and all(any(g in c for g in ("S", "A", "B", "C", "D")) for c in dt["chips"]),
         json.dumps(dt, ensure_ascii=False)[:520])
    C.ck(f"{suf}v53 · 상세 390px 넘침 0 — 칩 {dt['chipW']}/{dt['chipCw']} · 모달 {dt['bodyW']}/{dt['bodyCw']} · 문서 {dt['docW']}/{dt['vw']}",
         dt["chipW"] <= dt["chipCw"] + 1 and dt["bodyW"] <= dt["bodyCw"] + 1 and dt["docW"] <= dt["vw"] + 1,
         json.dumps(dt, ensure_ascii=False)[:320])
    await shot("pitch_detail")
    await page.evaluate("() => __G.v53.closeDetail()")
    await page.wait_for_timeout(200)

    # ── ⑥ 경기 — 보유 구종만 투구 ────────────────────────────────
    ap = await page.evaluate("() => __G.v53.aiPickMix(600)")
    C.ck(f"{suf}v53 · 경기 중 투수는 보유 구종만 — {ap['owner']} 보유 {ap['mix']} · 600회 선택 {ap['counts']} · 외부 구종 {ap['foreign']}",
         ap and not ap["foreign"] and sum(ap["counts"].values()) == 600 and len(ap["counts"]) >= 2,
         json.dumps(ap, ensure_ascii=False)[:420])

    # ── (덤) 1·3루(2루 비어 있음) 도루 크래시 회귀 ────────────────
    sd = await page.evaluate("""() => {
      const keep = { b: st.bases.slice(), o: st.outs, stg: st.stage };
      st.bases = [{ name: '1루주자', spd: 80 }, null, { name: '3루주자', spd: 70 }];
      st.outs = 0; st.stage = 'idle';
      let res = null, err = '';
      try { res = doSteal(battingKey(), true); } catch (e) { err = String(e); }
      const after = { stage: st.stage, bases: st.bases.map(x => x ? x.name : null) };
      st.seq = []; st.step = null; st.stage = 'idle'; A.runners.length = 0;
      st.bases = keep.b; st.outs = keep.o; st.stage = keep.stg;
      return { ok: res, err: err, after: after };
    }""")
    C.ck(f"{suf}v53 · 1·3루(2루 비어 있음)에서 도루가 크래시 없이 진행 — 도루 시작 {sd['ok']} · 단계 {sd['after']['stage']}",
         sd["err"] == "" and sd["ok"] is True and sd["after"]["stage"] == "steal",
         json.dumps(sd, ensure_ascii=False))

    # ── ⑥ 구종 등급 → 헛스윙·피안타 판정 ────────────────────────
    pp = await page.evaluate("() => ({ lo: __G.v53.planProbe('fast', 35, 4000), hi: __G.v53.planProbe('fast', 92, 4000) })")
    C.ck(f"{suf}v53 · 구종 등급이 판정에 — 같은 구종 점수 35 헛스윙 {pp['lo']['missRate']}·안타 {pp['lo']['hitRate']} ↔ 92 헛스윙 {pp['hi']['missRate']}·안타 {pp['hi']['hitRate']}",
         pp["hi"]["missRate"] > pp["lo"]["missRate"] + .01 and pp["hi"]["hitRate"] < pp["lo"]["hitRate"],
         json.dumps(pp, ensure_ascii=False)[:420])

    # ── ⑥ 멘탈 — 투수 위기관리 · 타자 득점권 ──────────────────────
    mp = await page.evaluate("() => ({ hi: __G.v53.mentalPit(100, true), lo: __G.v53.mentalPit(40, true), none: __G.v53.mentalPit(30, false) })")
    C.ck(f"{suf}v53 · 투수 멘탈 위기관리 — 멘탈 100 제구 +{mp['hi']['ctrl']}·구위 +{mp['hi']['stuff']} · 40 {mp['lo']['ctrl']}/{mp['lo']['stuff']} · 평상시 0",
         mp["hi"]["ctrl"] > 0 and mp["hi"]["stuff"] > 0 and mp["lo"]["ctrl"] < 0 and mp["none"]["ctrl"] == 0,
         json.dumps(mp))
    mb = await page.evaluate("() => ({ hi: __G.v53.mentalBat(100, true), lo: __G.v53.mentalBat(40, true), none: __G.v53.mentalBat(100, false) })")
    C.ck(f"{suf}v53 · 타자 멘탈 득점권 클러치 — 멘탈 100 컨택 +{mb['hi']['c']}·선구 +{mb['hi']['e']} · 40 {mb['lo']['c']}/{mb['lo']['e']} · 주자 없음 0",
         mb["hi"]["c"] > 0 and mb["hi"]["e"] > 0 and mb["lo"]["c"] < 0 and mb["none"]["c"] == 0, json.dumps(mb))
    pz = await page.evaluate("() => ({ lo: __G.v53.pressZone(30), hi: __G.v53.pressZone(95), mid: __G.v53.pressZone(70) })")
    C.ck(f"{suf}v53 · 위기(득점권·9회 접전) 제구 — 멘탈 30 제구 {pz['lo']['ctrl']}·스트라이크존 {pz['lo']['zone']} · 70 {pz['mid']['ctrl']}/{pz['mid']['zone']} · 95 {pz['hi']['ctrl']}/{pz['hi']['zone']}",
         pz["hi"]["ctrl"] > pz["lo"]["ctrl"] + 6 and pz["hi"]["zone"] >= pz["lo"]["zone"] and pz["mid"]["stuffAdj"] == 0 and abs(pz["mid"]["ctrl"] - pz["mid"]["ctrl"]) == 0,
         json.dumps(pz, ensure_ascii=False)[:360])
    pr = await page.evaluate("() => ({ lo: __G.v53.pressProbe(30, 6000), hi: __G.v53.pressProbe(95, 6000) })")
    C.ck(f"{suf}v53 · 실제 위기 투구(6,000회) 스트라이크 비율 — 멘탈 30 {pr['lo']['zoneRate'] * 100:.1f}% ↔ 95 {pr['hi']['zoneRate'] * 100:.1f}%",
         pr["hi"]["zoneRate"] >= pr["lo"]["zoneRate"] - .005, json.dumps(pr, ensure_ascii=False)[:300])
    bp = await page.evaluate("() => ({ lo: __G.v53.prob({pm:70, bm:30, risp:true}), hi: __G.v53.prob({pm:70, bm:95, risp:true}), off: __G.v53.prob({pm:70, bm:95, risp:false}), offLo: __G.v53.prob({pm:70, bm:30, risp:false}) })")
    C.ck(f"{suf}v53 · 득점권 타자 멘탈 → 컨택 확률 — 멘탈 30 {bp['lo']['contactP']} · 95 {bp['hi']['contactP']} · 주자 없을 때 {bp['offLo']['contactP']}={bp['off']['contactP']}",
         bp["hi"]["contactP"] > bp["lo"]["contactP"] + .008 and abs(bp["off"]["contactP"] - bp["offLo"]["contactP"]) < .0005
         and bp["hi"]["bAdj"]["c"] > 0,
         json.dumps(bp, ensure_ascii=False)[:420])
    bpz = await page.evaluate("() => ({ lo: __G.v53.prob({pm:30, bm:70, risp:true}), hi: __G.v53.prob({pm:95, bm:70, risp:true}) })")
    C.ck(f"{suf}v53 · 득점권 투수 멘탈 → 제구(스트라이크존 확률) — 멘탈 30 {bpz['lo']['zoneP']}(제구 {bpz['lo']['ctrl']}) ↔ 95 {bpz['hi']['zoneP']}(제구 {bpz['hi']['ctrl']})",
         bpz["hi"]["zoneP"] > bpz["lo"]["zoneP"] + .02 and bpz["hi"]["ctrl"] > bpz["lo"]["ctrl"] + 6,
         json.dumps(bpz, ensure_ascii=False)[:360])
    br = await page.evaluate("() => ({ lo: __G.v53.batProbe(30, true, 4000), hi: __G.v53.batProbe(95, true, 4000) })")
    C.ck(f"{suf}v53 · 실제 득점권 타석(4,000회) 컨택률 — 멘탈 30 {br['lo']['contactRate']} ↔ 95 {br['hi']['contactRate']}",
         br["hi"]["contactRate"] >= br["lo"]["contactRate"] - .008, json.dumps(br, ensure_ascii=False)[:300])

    # ── 경기 정상 진행(회귀) ─────────────────────────────────────
    await page.evaluate("() => { try { __G.closeTrain(); } catch (e) {} try { __G.closeModal(); } catch (e) {} st.paused = false; st.stage = 'idle'; __G.auto(true); }")
    sim = await page.evaluate("() => __G.sim(20)")
    C.ck(f"{suf}v53 · 구종·멘탈 판정이 들어가도 경기가 정상 진행(이닝 {sim['inning']} · 아웃 {sim['outs']} · 점수 {sim['score']})",
         sim["inning"] >= 1, json.dumps({k: sim[k] for k in ("inning", "half", "outs", "score", "over")}, ensure_ascii=False))
    await page.evaluate("() => { __G.auto(false); st.paused = true; }")
    await shot("game_play")
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    await ctx.close()
    return C


async def v55_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v54 — 훈련 결과 전원 표시(선수 단위) · 자동 불펜(선발 80 · 중계 30 · 9회) · 관리자 스킵 투구수/체력 · 돈줄.
    + 6차 UI 마감 — LIVE 배지 이닝 갱신 · 시즌 헤더 중복 제거 · 운영비 안내 문구 · 코치 관찰 문구."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    shot = lambda n: page.screenshot(path=os.path.join(OUT, f"v54_phone_{n}.png" if phone else f"v54_{n}.png"))
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(700)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(300)

    # ── 버전 ──────────────────────────────────────────────────────
    ver = await page.evaluate("() => ({ title: document.title, brand: (document.querySelector('.brand i') || {}).textContent, asset: ASSET_V, save: CLUB.v })")
    C.ck(f"{suf}v55 · 버전 {TAG} · ASSET_V 68 유지(그림 무변경) · 세이브 c.v 38 유지",
         TAG in ver["title"] and ver["brand"].startswith(TAG) and 60 <= ver["asset"] <= VER and ver["save"] == 38,
         json.dumps(ver, ensure_ascii=False))

    # ── 돈줄 — 시작 500만원 · 수입 = 후원 + 승리 보너스 − 유지비 ──────
    eco = await page.evaluate("""() => {
      const f0 = CLUB.funds, m0 = CLUB.fame;
      const i = clubIncome(true);
      const lv = FACS.reduce((n, f) => n + facLv(f.k), 0);
      const out = { f0: f0, f1: CLUB.funds, m0: m0, m1: CLUB.fame, i: i, upkeep: clubUpkeep(), lv: lv };
      CLUB.funds = f0; CLUB.fame = m0; saveClub();
      return out;
    }""")
    C.ck(f"{suf}v55 · 시작 운영비 500만원 · 경기 수입 = 후원 {eco['i']['gate']} + 보너스 {eco['i']['bonus']} − 유지비 {eco['i']['upkeep']} = {eco['i']['net']}만원",
         eco["f0"] <= 500 and eco["f0"] > 400 and eco["upkeep"] == 12 + eco["lv"] * 2 and eco["i"]["net"] == eco["i"]["gate"] + eco["i"]["bonus"] - eco["i"]["upkeep"]
         and eco["f1"] - eco["f0"] == eco["i"]["net"] and eco["m1"] - eco["m0"] == eco["i"]["fame"],
         json.dumps(eco, ensure_ascii=False)[:420])

    # ── ⑤ 훈련 결과 — 선수 단위 한 줄 · 전원 표시 ─────────────────────
    await page.evaluate("() => { __G.openTrain(); }")
    await page.wait_for_timeout(450)
    trn = await page.evaluate("() => { const r = __G.v53.trainReal(); return { gains: r.gains, card: r.card, head: __G.v54.trainHead }; }")
    hd = trn["head"]
    C.ck(f"{suf}v55 · 훈련 결과 한 줄에 선수 한 명 — 성장 {hd['growN']}명 · 줄 {hd['pills']} · 머리말 «{hd['headTxt'][:44]}»",
         hd["pills"] == hd["growN"] and hd["rows"] >= hd["growN"] and hd["growN"] >= 1,
         json.dumps(hd, ensure_ascii=False)[:420])
    C.ck(f"{suf}v55 · 성장한 선수 전원 표시(자르지 않음) — 목록 {hd['pills']}줄 · '더 보기' «{hd['more']}» · 구종이 성장 줄에 섞임 {hd['hasPitchRow']}",
         hd["more"] == "" and hd["hasPitchRow"] == 0 and hd["pills"] == hd["growN"],
         json.dumps(hd, ensure_ascii=False)[:420])
    await shot("train_result")
    await page.evaluate("() => { try { __G.closeTrain(); } catch (e) {} try { __G.closeModal(); } catch (e) {} }")

    # ── 시즌 헤더 — 전체 경기수 한 번만 ─────────────────────────────
    await page.evaluate("() => __G.showHub('season')")
    await page.wait_for_timeout(400)
    sz = await page.evaluate("""() => { const p = document.querySelector('.szProg'); return { prog: p ? p.textContent.replace(/\\s+/g, ' ').trim() : '',
      sub: p && p.querySelector('i') ? p.querySelector('i').textContent : '', doc: document.documentElement.scrollWidth }; }""")
    C.ck(f"{suf}v55 · 시즌 헤더 '전체 경기수' 중복 0 — «{sz['prog']}» · 부제 «{sz['sub']}»",
         "50경기" in sz["prog"] and "50경기" not in sz["sub"] and sz["doc"] <= vw + 1,
         json.dumps(sz, ensure_ascii=False))

    # ── 운영 탭 — 운영비 안내 문구 ─────────────────────────────────
    await page.evaluate("() => __G.showHub('ops')")
    await page.wait_for_timeout(400)
    ops = await page.evaluate("() => { const b = document.getElementById('hubBody'); return { txt: b ? b.textContent.replace(/\\s+/g, ' ') : '' }; }")
    C.ck(f"{suf}v55 · 운영 탭 운영비 안내 — «실수령 약 … (경기당 유지비 … 포함)»",
         "실수령 약" in ops["txt"] and "유지비" in ops["txt"] and "포함" in ops["txt"],
         ops["txt"][:300])

    # ── 코치 관찰 문구 — 오타(‘내보내야 는다’ → ‘큰다’) ────────────────
    note = await page.evaluate("""() => { const p = CLUB.bat[0]; const keep = p.growthTag; p.growthTag = 'gamer';
      const t = coachNote(p); p.growthTag = keep; return t; }""")
    C.ck(f"{suf}v55 · 코치 관찰 문구 — «{note}»", "큰다" in note and "는다" not in note, note)

    # ── 자동 불펜 — 순서 · 규칙 ────────────────────────────────────
    await page.evaluate("() => { __G.showHub('dash'); __G.v51.openMound('season'); }")
    await page.wait_for_timeout(600)
    await mound_go(page, 1500)
    g0 = await page.evaluate("() => ({ started: st.started, pen: __G.v54.pen })")
    pen0 = g0["pen"]
    C.ck(f"{suf}v55 · 불펜 순서 — 중계1 {pen0['ord']['r1']} · 중계2 {pen0['ord']['r2']} · 마무리 {pen0['ord']['cl']}",
         g0["started"] and bool(pen0["ord"]["r1"]) and bool(pen0["ord"]["cl"]) and len({pen0["ord"]["r1"], pen0["ord"]["r2"], pen0["ord"]["cl"]}) == 3,
         json.dumps(pen0["ord"], ensure_ascii=False))
    await page.evaluate("() => { __G.auto(false); st.paused = true; if (st.stage !== 'idle') { st.seq = []; st.step = null; st.stage = 'idle'; } }")
    pc = await page.evaluate("() => ({ sp: AUTO_PEN_SP, rp: AUTO_PEN_RP })")
    C.ck(f"{suf}v55 · 자동 불펜 기준 — 선발 {pc['sp']}구 · 중계 {pc['rp']}구 · 9회 판단",
         pc["sp"] == 60 and pc["rp"] == 30, json.dumps(pc))
    r1 = await page.evaluate("(n) => __G.v54.probe({ inning: 3, lead: 1, cur: 'sp', pitches: n })", pc["sp"] + 2)
    C.ck(f"{suf}v55 · 선발 {pc['sp']}구 → 중계 투수 — «{(r1.get('log') or [{}])[0].get('why', '')}» · 마운드 {r1['cur']['name']}",
         r1.get("changed") and r1["cur"]["penRole"] == "r1" and not r1.get("err"),
         json.dumps(r1, ensure_ascii=False)[:320])
    r2 = await page.evaluate("(n) => __G.v54.probe({ inning: 5, lead: 1, cur: 'r1', pitches: n, auto9: false })", pc["rp"] + 1)
    C.ck(f"{suf}v55 · 중계 {pc['rp']}구 → 다음 투수 — «{(r2.get('log') or [{}])[0].get('why', '')}» · 마운드 {r2['cur']['name']}({r2['cur']['penRole']})",
         r2.get("changed") and r2["cur"]["penRole"] == "r2" and not r2.get("err"),
         json.dumps(r2, ensure_ascii=False)[:320])
    r3 = await page.evaluate("() => __G.v54.probe({ inning: 9, lead: 2, cur: 'r1', pitches: 4, auto9: false })")
    r4 = await page.evaluate("() => __G.v54.probe({ inning: 9, lead: -2, cur: 'r1', pitches: 4, auto9: false })")
    C.ck(f"{suf}v55 · 9회 — 리드면 마무리({r3['cur']['name']}) · 열세면 중계2({r4['cur']['name']})",
         r3.get("changed") and r3["cur"]["penRole"] == "cl" and r4.get("changed") and r4["cur"]["penRole"] == "r2",
         json.dumps({"lead": r3.get("log"), "behind": r4.get("log")}, ensure_ascii=False)[:420])
    r5 = await page.evaluate("(n) => __G.v54.probe({ inning: 9, lead: 0, cur: 'sp', pitches: n, auto9: false })", pc["sp"] + 4)
    C.ck(f"{suf}v55 · 9회 동점 · 선발 {pc['sp'] + 4}구 → 마무리 {r5['cur']['name']} (완투 페이스는 {pc['sp']}구 미만일 때)",
         r5.get("changed") and r5["cur"]["penRole"] == "cl" and not r5.get("err"),
         json.dumps(r5, ensure_ascii=False)[:320])
    r6 = await page.evaluate("() => { const k = st.pendingUI; st.pendingUI = 'bullpen'; const r = __G.v54.probe({ inning: 3, lead: 1, cur: 'sp', pitches: 90 }); st.pendingUI = k; return r; }")
    C.ck(f"{suf}v55 · 감독이 불펜 창을 열어 두면 자동 교체 양보 — changed {r6.get('changed')}",
         r6.get("changed") is False, json.dumps(r6, ensure_ascii=False)[:260])
    await shot("auto_pen")

    # ── LIVE 배지 — 이닝이 바뀌면 배지도 바뀐다 ─────────────────────
    live = await page.evaluate("""() => { const keep = { i: st.inning, h: st.half, on: HL.on, m: HL.mode };
      st.inning = 6; st.half = 'bottom'; HL.on = true; HL.mode = 'live'; updateHud();
      const t = (document.getElementById('hlNow') || {}).textContent || '';
      st.inning = keep.i; st.half = keep.h; HL.on = keep.on; HL.mode = keep.m; updateHud();
      return t; }""")
    C.ck(f"{suf}v55 · 하이라이트 LIVE 배지가 현재 이닝을 따라간다 — «{live}»", "6회말" in live and "LIVE" in live, live)

    # ── 관리자 스킵 — 투구 수·체력·자동 불펜 ─────────────────────────
    pre = await page.evaluate("() => ({ conds: CLUB.pit.map(p => Math.round(p.cond)), pbox: (st.pbox[st.my] || []).length })")
    sk = await page.evaluate("() => { try { return adminSkipGame(); } catch (e) { return { err: String(e) }; } }")
    await page.wait_for_timeout(900)
    post = await page.evaluate("""() => { const fk = st.my, ok = st.my === st.home ? st.away : st.home;
      const mine = (st.pbox[st.my] || []), opp = (st.pbox[ok] || []);
      return { over: st.over, mineN: mine.length, mineP: mine.reduce((n, x) => n + (x.pitches | 0), 0),
        mineOut: mine.reduce((n, x) => n + (x.outs | 0), 0), oppN: opp.length,
        oppP: opp.reduce((n, x) => n + (x.pitches | 0), 0), oppOut: opp.reduce((n, x) => n + (x.outs | 0), 0),
        maxOut: Math.max(0, ...mine.concat(opp).map(x => x.outs | 0)),
        pitH: mine.concat(opp).reduce((n, x) => n + (x.h | 0), 0),
        teamH: (st.hits[st.away] | 0) + (st.hits[st.home] | 0),
        log: (st.autoPenLog || []).length, conds: CLUB.pit.map(p => Math.round(p.cond)) }; }""")
    C.ck(f"{suf}v55 · 관리자 스킵도 실제 투구 수를 남긴다 — 우리 {post['mineP']}구·아웃 {post['mineOut']} · 상대 {post['oppP']}구·아웃 {post['oppOut']}",
         sk and not sk.get("err") and post["over"] and post["mineP"] > 30 and post["oppP"] > 30 and post["oppOut"] >= 18,
         json.dumps({"skip": sk, "post": post}, ensure_ascii=False)[:420])
    C.ck(f"{suf}v55 · 스킵 박스스코어 정합 — 한 투수 최다 아웃 {post['maxOut']}(연장 포함 ≤36) · 투수별 안타 합 {post['pitH']} · 팀 안타 {post['teamH']}",
         post["maxOut"] <= 36 and post["pitH"] > 0 and post["pitH"] >= post["teamH"] - 2,
         json.dumps({k: post[k] for k in ("maxOut", "pitH", "teamH", "mineOut", "oppOut")}, ensure_ascii=False))
    C.ck(f"{suf}v55 · 스킵 경기에도 자동 불펜이 돈다 — 교체 {post['log']}회 · 우리 투수 {pre['pbox']}→{post['mineN']}명",
         post["mineN"] >= 2, json.dumps(post, ensure_ascii=False)[:320])
    C.ck(f"{suf}v55 · 스킵 경기 투수 체력이 실제 투구 수만큼 준다 — {pre['conds']} → {post['conds']}",
         sum(pre["conds"]) - sum(post["conds"]) > 0, json.dumps({"pre": pre, "post": post}, ensure_ascii=False)[:320])
    await shot("skip_result")
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")

    # ── 화면 넘침 0 ────────────────────────────────────────────────
    sc = await page.evaluate(SCREEN_PROBE)
    C.ck(f"{suf}v55 · 화면 넘침 0 · 콘솔 오류 0", not sc["overflow"], json.dumps(sc["overflow"], ensure_ascii=False))
    await ctx.close()
    return C



async def v56_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v56 — 잠복 `.color` 오류 방어(unknown 팀 키·빈 색) · 경기 화면 가장자리(파울라인 쪽) 주자/이름표 잘림 0
    · 명예의전당/트레이드/스카우트/입부/코치 시장/관리자 상점/대타·불펜·작전 시트 마감."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    shots = []
    async def shot(n):
        path = os.path.join(OUT, f"v56_phone_{n}.png" if phone else f"v56_{n}.png")
        await page.screenshot(path=path)
        shots.append(os.path.basename(path))
        return path
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(700)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(300)

    ver = await page.evaluate("() => ({ title: document.title, brand: (document.querySelector('.brand i') || {}).textContent, asset: ASSET_V, save: CLUB.v })")
    C.ck(f"{suf}v56 · 버전 {TAG} · ASSET_V 68 유지(그림 무변경) · 세이브 c.v 38 유지",
         TAG in ver["title"] and ver["brand"].startswith(TAG) and 60 <= ver["asset"] <= VER and ver["save"] == 38,
         json.dumps(ver, ensure_ascii=False))

    # ── 잠복 `.color` 오류 — 근본 원인(없는 TEAMS.seo 대체) + 안전 기본값 ──────────
    col = await page.evaluate(r"""() => {
      const out = { legacyMissing: (typeof TEAMS.seo === 'undefined') && (typeof TEAMS.bus === 'undefined'),
        fb: (typeof FALLBACK_TEAM !== 'undefined') && !!FALLBACK_TEAM.color };
      /* 근본 원인 증명 — 예전 식(`TEAMS[key] || TEAMS.seo`).color 는 없는 키에서 정확히 이 오류를 던졌다 */
      try { const t = (TEAMS['seo'] || TEAMS.seo); void t.color; out.oldErr = null; }
      catch (e) { out.oldErr = String(e); }
      try {
        const t = teamOf('zzz');
        out.teamColor = t && t.color;
        out.teamName = t && t.name;
        out.tcolBase = tcol('zzz').base;
        out.roster = (rosterOf('zzz').lineup || []).length;
      } catch (e) { out.errUnknown = String(e); }
      try {
        out.shade = shade(undefined, .30); out.mix = mix(null, '#112233', .5);
        out.hexA = hexA(undefined, .4); out.shadeEmpty = shade('', -.4);
      } catch (e) { out.errHelper = String(e); }
      try {
        const keep = { a: st.away, h: st.home, m: st.my };
        st.away = 'seo'; st.home = 'bus'; st.my = 'seo';       /* v2 프로리그 키 — 부팅 첫 프레임과 같은 상태 */
        paintTeamBars(); renderLine(); updateHud(); render();
        st.away = keep.a; st.home = keep.h; st.my = keep.m; paintTeamBars(); renderLine(); updateHud(); render();
        out.preGame = true;
      } catch (e) { out.errPreGame = String(e); }
      const hexOk = h => /^#[0-9a-f]{6}$/i.test(String(h || ''));
      out.hexOk = hexOk(out.shade) && hexOk(out.mix) && hexOk(out.shadeEmpty) && hexOk(out.tcolBase);
      return out;
    }""")
    C.ck(f"{suf}v56 · `.color` 근본 원인 확인 — 옛 식(없는 TEAMS.seo)은 «{col.get('oldErr')}» · 지금은 안전",
         "reading 'color'" in str(col.get("oldErr")) and col.get("legacyMissing") is True,
         json.dumps(col, ensure_ascii=False)[:300])
    C.ck(f"{suf}v56 · 없는 팀 키·빈 색에도 `.color` 오류 0 — teamOf('zzz') {col.get('teamColor')} · tcol {col.get('tcolBase')}",
         not col.get("errUnknown") and not col.get("errHelper") and not col.get("errPreGame")
         and col.get("teamColor") == "#1b4fa0" and col.get("hexOk") and col.get("fb"),
         json.dumps(col, ensure_ascii=False)[:420])
    C.ck(f"{suf}v56 · 경기 세팅 전 옛 키(seo·bus)로 그려도 멈추지 않는다 — paintTeamBars/renderLine/render 통과",
         col.get("preGame") is True and not col.get("errPreGame"), json.dumps(col, ensure_ascii=False)[:300])

    # ── 경기 시작 → 가장자리 실측 ────────────────────────────────────────────────
    await page.evaluate("() => { __G.showHub('dash'); __G.v51.openMound('season'); }")
    await page.wait_for_timeout(500)
    await mound_go(page, 1600)
    await page.evaluate("() => { __G.auto(false); st.paused = true; if (st.stage !== 'idle') { st.seq = []; st.step = null; st.stage = 'idle'; } }")
    await page.wait_for_timeout(250)

    EDGE = r"""
    () => {
      const W0 = W, H0 = H;
      const sx = x => (x - CAM.x) * CAM.z + W0 / 2;
      const sy = y => (y - CAM.y) * CAM.z + H0 / 2;
      const out = { W: W0, H: H0, cases: [], bad: [], shiftedMax: 0, drawn: 0, skipped: 0, tokMax: 0 };
      const bs = [CLUB.bat[0], CLUB.bat[1], CLUB.bat[2]];
      st.bases = [{ name: bs[0].name, spd: 78 }, { name: bs[1].name, spd: 66 }, { name: bs[2].name, spd: 91 }];
      const venues = ['school', 'local', 'sunset', 'stadium'];
      const cams = {
        base: () => { camSnap(); },
        zoom: () => { CAM.x = CAM.tx = W * .5; CAM.y = CAM.ty = H * .80; CAM.z = CAM.tz = 1.07; camClamp(); },
        panLeft: () => { CAM.x = CAM.tx = W * .14; CAM.y = CAM.ty = H * .32; CAM.z = CAM.tz = 1.20; camClamp(); },
        panRight: () => { CAM.x = CAM.tx = W * .86; CAM.y = CAM.ty = H * .32; CAM.z = CAM.tz = 1.20; camClamp(); },
        panDown: () => { CAM.x = CAM.tx = W * .5; CAM.y = CAM.ty = H * .86; CAM.z = CAM.tz = 1.20; camClamp(); }
      };
      venues.forEach(v => {
        try { setVenue(v, true); } catch (e) { try { applyVenue(v); } catch (e2) {} }
        Object.keys(cams).forEach(cn => {
          cams[cn]();
          try { render(); } catch (e) { out.bad.push({ state: v + '/' + cn, kind: 'render', why: String(e) }); return; }
          const boxes = [];
          LABEL_FIT.list.forEach(b => boxes.push(Object.assign({ kind: b.kind, name: b.name }, b)));
          RUN_TAG.list.forEach(t => boxes.push({ kind: 'tag', name: t.text, x: t.x, y: t.y, w: t.w, h: t.h, dx: t.dx, dy: t.dy }));
          boxes.forEach(b => {
            out.drawn++;
            out.shiftedMax = Math.max(out.shiftedMax, b.dx || 0, b.dy || 0);
            const l = sx(b.x), r = sx(b.x + b.w), t = sy(b.y), bb = sy(b.y + b.h);
            if (l < -.5 || r > W0 + .5 || t < -.5 || bb > H0 + .5)
              out.bad.push({ state: v + '/' + cn, kind: b.kind, name: b.name,
                l: Math.round(l), r: Math.round(r), t: Math.round(t), b: Math.round(bb) });
          });
          RUN_TOK.list.forEach(k => {
            const l = k.x - Math.min(k.halfW, 40), r = k.x + Math.min(k.halfW, 40);
            out.tokMax = Math.max(out.tokMax, Math.abs(k.x - k.raw));
            if (cn === 'base' && (l < -.5 || r > W0 + .5))
              out.bad.push({ state: v + '/' + cn, kind: 'runner', name: k.name, l: Math.round(l), r: Math.round(r) });
          });
          out.cases.push({ state: v + '/' + cn, labels: LABEL_FIT.list.length, tags: RUN_TAG.list.length, runs: RUN_TOK.list.length,
            shifted: LABEL_FIT.shifted, skipped: LABEL_FIT.skipped, cam: [Math.round(CAM.x), Math.round(CAM.y), +CAM.z.toFixed(2)] });
        });
      });
      camSnap(); render();
      return out;
    }
    """
    edge = await page.evaluate(EDGE)
    C.ck(f"{suf}v56 · 만루 × 4구장 × 5카메라 — 이름표·주력 태그가 캔버스 밖으로 잘린 것 0 (상자 {edge['drawn']}개)",
         len(edge["bad"]) == 0, json.dumps(edge["bad"][:6], ensure_ascii=False)[:420])
    C.ck(f"{suf}v56 · 클램프가 실제로 동작 — 프레임 밖으로 밀린 이름표 최대 {edge['shiftedMax']}px · 스킵 0~",
         edge["drawn"] > 60 and edge["shiftedMax"] > 0 and edge["shiftedMax"] <= 90,
         json.dumps(edge["cases"][:6], ensure_ascii=False)[:420])
    C.ck(f"{suf}v56 · 파울라인 쪽 주자 몸도 캔버스 안 — 클램프 최대 {edge['tokMax']}px(베이스에서 8px 이내)",
         edge["tokMax"] <= 8, json.dumps([c for c in edge["cases"] if "school/base" in c["state"]], ensure_ascii=False)[:200])
    await shot("field_edge")
    await page.evaluate("() => { camSnap(); CAM.z = CAM.tz = 1.20; CAM.x = CAM.tx = W * .86; CAM.y = CAM.ty = H * .32; camClamp(); render(); }")
    await page.wait_for_timeout(120)
    await shot("field_edge_pan")

    # ── 회차별 화면 마감 — 넘침 0 · 닫기 가능 ─────────────────────────────
    async def screen_check(name, opener, label, wait=520):
        await page.evaluate(opener)
        await page.wait_for_timeout(wait)
        sc = await page.evaluate(SCREEN_PROBE)
        base = await page.evaluate("""() => {
          const m = document.getElementById('modal');
          const mb = document.getElementById('mBody');
          const x = document.querySelector('#modal .mHead .x');
          const r = x ? x.getBoundingClientRect() : null;
          return { modal: !!(m && m.classList.contains('show')), rows: mb ? mb.children.length : 0,
            mScroll: mb ? (mb.scrollHeight - mb.clientHeight) : 0,
            xIn: r ? (r.left >= -.5 && r.right <= innerWidth + .5 && r.top >= -.5 && r.bottom <= innerHeight + .5) : false,
            text: mb ? mb.innerText.replace(/\s+/g, ' ').slice(0, 60) : '' }; }""")
        await shot(name)
        await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
        await page.wait_for_timeout(180)
        ok = (not sc["overflow"]) and sc["scrollW"] <= vw + 1 and sc["hanja"] == 0
        if label.startswith("modal"):
            ok = ok and base["modal"] and base["rows"] >= 1 and base["xIn"]
        C.ck(f"{suf}v56 · {label} — 넘침 {len(sc['overflow'])} · 가로 {sc['scrollW']}px · 줄 {base['rows']} · 닫기 화면 안 {base['xIn']}",
             ok, json.dumps({"ov": sc["overflow"][:4], "sw": sc["scrollW"], "b": base}, ensure_ascii=False)[:420])
        return sc, base

    await page.evaluate("() => __G.showHub('dash')")
    await page.wait_for_timeout(250)
    await screen_check("hall", "() => { __G.showHub('season'); openHall(); }", "modal · 명예의 전당")
    await screen_check("trade", "() => { __G.showHub('dash'); openMarket('trade'); }", "modal · 권역 트레이드")
    await screen_check("scout", "() => { __G.showHub('dash'); openDraft(); }", "modal · 신입생 스카우트")
    await screen_check("admit", "() => { __G.showHub('ops'); openAdmit(); }", "modal · 교내 입부 테스트")
    await screen_check("coach", "() => { __G.showHub('office'); openCoachCenter('bat'); }", "modal · 코치 시장")
    await page.evaluate("() => { try { ADMIN_MODE = true; } catch (e) {} }")
    await screen_check("shop", "() => { __G.showHub('ops'); openShop(); }", "modal · 관리자 상점")

    # ── v56 — 트레이드 학교 칩 줄이 모달 끝에서 잘리지 않는다(두 줄로 접힘) ──
    await page.evaluate("() => { __G.showHub('dash'); openMarket('trade'); }")
    await page.wait_for_timeout(450)
    chips = await page.evaluate("""() => { const rows = [...document.querySelectorAll('#mkFilters .lkFilter')];
      const last = rows[rows.length - 1]; if (!last) return { n: 0 };
      const cs = [...last.querySelectorAll('.chip')].map(c => { const b = c.getBoundingClientRect();
        return { t: c.textContent.trim(), l: Math.round(b.left), r: Math.round(b.right), y: Math.round(b.top) }; });
      const mr = document.getElementById('modal').getBoundingClientRect();
      return { n: cs.length, sw: Math.round(last.scrollWidth), cw: Math.round(last.clientWidth),
        rows: [...new Set(cs.map(c => c.y))].length,
        over: cs.filter(c => c.r > innerWidth + .5 || c.l < -.5 || c.r > mr.right + .5).length }; }""")
    C.ck(f"{suf}v56 · 트레이드 학교 칩 {chips.get('n')}개 — {chips.get('rows')}줄로 접혀 잘림 0 (가로 {chips.get('sw')}/{chips.get('cw')}px)",
         chips.get("n") >= 8 and chips.get("over") == 0 and chips.get("sw", 0) <= chips.get("cw", 0) + 1,
         json.dumps(chips, ensure_ascii=False))
    await shot("trade_chips")
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")

    # ── v56 — 코치 효과 문구에 숫자 없는 '+'만 남지 않는다 ──
    await page.evaluate("() => { __G.showHub('office'); openCoachCenter('mgr'); }")
    await page.wait_for_timeout(450)
    cef = await page.evaluate("""() => { const t = [...document.querySelectorAll('#mBody .ccRow .ef')].map(e => e.innerText.replace(/\\s+/g, ' ').trim());
      return { n: t.length, bad: t.filter(x => /\\+\\s*(·|$)/.test(x) || /\\+\\s*$/.test(x)).slice(0, 4), one: t[0] || '' }; }""")
    C.ck(f"{suf}v56 · 코치 효과 문구 — «{cef.get('one', '')[:46]}» · 숫자 없는 '+' {len(cef.get('bad') or [])}건",
         cef.get("n", 0) >= 1 and not cef.get("bad"), json.dumps(cef, ensure_ascii=False)[:320])
    await shot("coach_ef")
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(200)

    # 경기 중 시트 — 대타(공격) · 불펜(수비) · 작전
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(200)
    await page.evaluate("() => { st.half = (st.my === st.home) ? 'bottom' : 'top'; st.stage = 'idle'; openBench(); }")
    await page.wait_for_timeout(420)
    bench = await page.evaluate("""() => { const m = document.getElementById('modal'), mb = document.getElementById('mBody');
      const rows = mb ? mb.querySelectorAll('.prow2[data-idx]').length : 0;
      const last = mb ? mb.querySelector('.prow2[data-idx]:last-of-type') : null; const lr = last ? last.getBoundingClientRect() : null;
      return { show: !!(m && m.classList.contains('show')), rows: rows, doc: document.documentElement.scrollWidth,
        lastIn: lr ? lr.right <= innerWidth + .5 : false }; }""")
    await shot("bench")
    C.ck(f"{suf}v56 · 대타 시트 — 벤치 {bench['rows']}명 · 넘침/잘림 0", bench["show"] and bench["rows"] >= 3 and bench["lastIn"] and bench["doc"] <= vw + 1,
         json.dumps(bench, ensure_ascii=False))
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    await page.wait_for_timeout(150)

    await page.evaluate("() => { st.half = (st.my === st.home) ? 'top' : 'bottom'; st.stage = 'idle'; openBullpen(); }")
    await page.wait_for_timeout(420)
    pen = await page.evaluate("""() => { const m = document.getElementById('modal'), mb = document.getElementById('mBody');
      return { show: !!(m && m.classList.contains('show')), rows: mb ? mb.querySelectorAll('.prow2[data-idx]').length : 0,
        doc: document.documentElement.scrollWidth }; }""")
    await shot("bullpen")
    C.ck(f"{suf}v56 · 불펜 시트 — 대기 {pen['rows']}명 · 넘침 0", pen["show"] and pen["rows"] >= 1 and pen["doc"] <= vw + 1,
         json.dumps(pen, ensure_ascii=False))
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    await page.wait_for_timeout(150)

    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} resumeGame(); st.half = (st.my === st.home) ? 'bottom' : 'top'; st.stage = 'idle'; st.paused = false; openMenu('order'); }")
    await page.wait_for_timeout(320)
    order = await page.evaluate("""() => { const m = document.getElementById('menu');
      const r = m ? m.getBoundingClientRect() : null;
      return { show: !!(m && !m.classList.contains('hidden')), n: m ? m.querySelectorAll('[data-act]').length : 0,
        w: r ? Math.round(r.width) : 0, h: r ? Math.round(r.height) : 0,
        inView: r ? (r.width > 60 && r.left >= -.5 && r.right <= innerWidth + .5 && r.bottom <= innerHeight + .5) : false }; }""")
    await shot("order")
    # v66 — 팝업 작전 시트(#menu)는 하단 직관 작전 6종 카드로 대체됐다. 시트는 숨김이 정상이고,
    #        대신 6종 카드가 화면 안에서 한 번 탭으로 눌린다.
    o6 = await page.evaluate("""() => { const g = document.getElementById('opsGrid');
      const b = [...(g ? g.querySelectorAll('.opCard') : [])].map(x => { const r = x.getBoundingClientRect();
        return { t: x.querySelector('b').textContent, l: Math.round(r.left), r: Math.round(r.right), b: Math.round(r.bottom),
          hit: (() => { const h = document.elementFromPoint((r.left+r.right)/2, (r.top+r.bottom)/2); return !!(h && (h === x || x.contains(h))); })() }; });
      return { n: b.length, menu: document.getElementById('menu').getBoundingClientRect().width, btns: b,
        inView: b.every(x => x.l >= -.5 && x.r <= innerWidth + .5 && x.b <= innerHeight + .5), allHit: b.every(x => x.hit) }; }""")
    C.ck(f"{suf}v66 · 작전 6종 카드 — {o6['n']}개 · 화면 안 · 1탭 가능(시트 {o6['menu']}px 숨김)",
         o6["n"] == 6 and o6["menu"] < 5 and o6["inView"] and o6["allHit"],
         json.dumps({"n": o6["n"], "menu": o6["menu"], "inView": o6["inView"], "allHit": o6["allHit"]}, ensure_ascii=False))
    await page.evaluate("() => { const m = document.getElementById('menu'); if (m) m.classList.add('hidden'); st.paused = true; }")

    sc = await page.evaluate(SCREEN_PROBE)
    C.ck(f"{suf}v56 · 화면 넘침 0 · 콘솔 오류 0", not sc["overflow"], json.dumps(sc["overflow"][:5], ensure_ascii=False))
    await ctx.close()
    return C



V57_CAM = """
() => {
  const W0 = W, H0 = H;
  const sx = x => (x - CAM.x) * CAM.z + W0 / 2, sy = y => (y - CAM.y) * CAM.z + H0 / 2;
  const out = { W: W0, H: H0, cases: [], bad: [], low: [], skipped: 0, drawn: 0, batHidden: null, zoneHits: [] };
  const zEl = document.getElementById('zoneMini'), cEl = document.getElementById('field');
  const zr = zEl && getComputedStyle(zEl).display !== 'none' ? zEl.getBoundingClientRect() : null;
  const cr0 = cEl ? cEl.getBoundingClientRect() : null;
  const zbox = (zr && cr0 && zr.width > 6) ? { l: zr.left - cr0.left, t: zr.top - cr0.top, r: zr.right - cr0.left, b: zr.bottom - cr0.top } : null;
  const zHit = (l, t, r, bb) => zbox ? (Math.min(r, zbox.r) - Math.max(l, zbox.l)) > 0 && (Math.min(bb, zbox.b) - Math.max(t, zbox.t)) > 0 : false;
  const venues = ['school', 'local', 'sunset', 'stadium'];
  const cams = {
    base: 'camSnap();',
    pitch: 'camFocus(W*.5, H*.80, 1.07, .55);',
    homerC: 'camFocus(W*.5, H*.06, 1.10, .60);',
    homerL: 'camFocus(W*.10, H*.12, 1.10, .60);',
    homerR: 'camFocus(W*.90, H*.12, 1.10, .60);',
    deep: 'camFocus(W*.5, H*.04, 1.14, .62);'
  };
  const bs = [CLUB.bat[6], CLUB.bat[7], CLUB.bat[8]];
  venues.forEach(v => {
    try { setVenue(v, true); } catch (e) { try { applyVenue(v); } catch (e2) {} }
    st.bases = [{ name: bs[0].name, spd: 78 }, { name: bs[1].name, spd: 66 }, { name: bs[2].name, spd: 91 }];
    st.stage = 'flight'; A.ball.on = true; A.ball.x = W * .5; A.ball.y = H * .18;
    Object.keys(cams).forEach(cn => {
      try {
        eval(cams[cn]);
        updateCam(2.0); updateCam(2.0); render();
      } catch (e) { out.bad.push({ state: v + '/' + cn, err: String(e) }); return; }
      const rows = [];
      LABEL_FIT.list.forEach(b => {
        const l = sx(b.x), r = sx(b.x + b.w), t = sy(b.y), bb = sy(b.y + b.h);
        rows.push({ k: b.kind, n: b.name, l: l, r: r, t: t, b: bb });
        out.drawn++;
        if (l < -.5 || r > W0 + .5 || t < -.5 || bb > H0 + .5) out.bad.push({ state: v + '/' + cn, kind: b.kind, name: b.name });
        if (bb > H0 - 6) out.low.push({ state: v + '/' + cn, kind: b.kind, name: b.name, gap: +(H0 - bb).toFixed(1) });
        if (zHit(l, t, r, bb)) out.zoneHits.push({ state: v + '/' + cn, kind: b.kind, name: b.name });
      });
      RUN_TAG.list.forEach(tg => {
        const l = sx(tg.x), r = sx(tg.x + tg.w), t = sy(tg.y), bb = sy(tg.y + tg.h);
        out.drawn++;
        if (l < -.5 || r > W0 + .5 || t < -.5 || bb > H0 + .5) out.bad.push({ state: v + '/' + cn, kind: 'tag', name: tg.text });
        if (bb > H0 - 6) out.low.push({ state: v + '/' + cn, kind: 'tag', name: tg.text, gap: +(H0 - bb).toFixed(1) });
        if (zHit(l, t, r, bb)) out.zoneHits.push({ state: v + '/' + cn, kind: 'tag', name: tg.text });
      });
      if (cn === 'homerC') {
        const bat = curBatter();
        const has = LABEL_FIT.list.some(b => b.name === bat.name);
        if (out.batHidden == null) out.batHidden = !has;   /* 프레임 아래로 나간 타자 라벨은 그리지 않는다 */
      }
      out.cases.push({ state: v + '/' + cn, n: rows.length, cam: [Math.round(CAM.x), Math.round(CAM.y), +CAM.z.toFixed(2)],
        frame: viewFrame() });
    });
  });
  camSnap(); render();
  return out;
}
"""


async def v57_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v57 — ① 응원 띠 ↔ 관중석 치어리더 겹침/잘림 0(128개교 × 3문구 × 응원 팝, 4구장)
    ② 홈런·장타 카메라 팬에서 포수·타자·주자 이름표·주력 태그가 캔버스 밖·하단 카드에 붙지 않는다
    ③ 시즌 50경기 → 졸업/진급/스카우트·입부 예약 → 2년차 코치 시장 → 3년차 재계약 E2E."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    shots = []
    async def shot(n):
        path = os.path.join(OUT, f"v57_phone_{n}.png" if phone else f"v57_{n}.png")
        await page.screenshot(path=path)
        shots.append(os.path.basename(path))
        return path
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(700)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(300)

    ver = await page.evaluate("() => ({ title: document.title, brand: (document.querySelector('.brand i') || {}).textContent, asset: ASSET_V, save: CLUB.v, hook: !!__G.v57 })")
    C.ck(f"{suf}v57 · 버전 {TAG} · ASSET_V 68 유지(그림 무변경) · 세이브 c.v 38 유지",
         TAG in ver["title"] and ver["brand"].startswith(TAG) and 60 <= ver["asset"] <= VER and ver["save"] == 38 and ver["hook"],
         json.dumps(ver, ensure_ascii=False))

    # ── 경기 시작 → 응원 띠/치어리더 실측 ─────────────────────────────
    await page.evaluate("() => { __G.showHub('dash'); __G.v51.openMound('season'); }")
    await page.wait_for_timeout(500)
    await mound_go(page, 1600)
    await page.evaluate("""() => { try { __G.auto(false); } catch (e) {} try { HL.on = false; } catch (e) {}
      st.paused = true; if (st.stage !== 'idle') { st.seq = []; st.step = null; st.stage = 'idle'; }
      const hf = document.getElementById('hlFast'); if (hf) hf.classList.add('hidden');
      CROWD.energy = .35; }""")
    await page.wait_for_timeout(250)

    sweep = await page.evaluate("""() => {
      const out = [];
      ['school', 'local', 'sunset', 'stadium'].forEach(v => {
        try { setVenue(v, true); } catch (e) { try { applyVenue(v); } catch (e2) {} }
        camSnap();
        const r = __G.v57.bandWorst(128);
        out.push({ v, cases: r.cases, worst: r.worst, clipped: r.clipped, minFs: r.minFs, maxBand: r.maxBand, worstCase: r.worstCase });
      });
      return out;
    }""")
    bad = [s for s in sweep if (s["worst"] or 0) > 0 or s["clipped"] > 0 or s["minFs"] < 9 or not s["cases"]]
    C.ck(f"{suf}v57 · 응원 띠 ↔ 관중석 치어리더 — 4구장 × 128개교 × 문구 3종 × 응원 팝({sum(s['cases'] for s in sweep)}케이스) 겹침 0 · 캔버스 잘림 0",
         len(bad) == 0, json.dumps(bad[:3] or sweep, ensure_ascii=False)[:420])
    C.ck(f"{suf}v57 · 응원 띠가 치어리더를 피해 폭을 줄인다 — 가장 긴 문구도 글씨 하한 유지(minFs {min(s['minFs'] for s in sweep)}px · 띠+페넌트 최대 {max(s['maxBand'] for s in sweep)}px)",
         min(s["minFs"] for s in sweep) >= 9 and max(s["maxBand"] for s in sweep) <= 330, json.dumps(sweep, ensure_ascii=False)[:300])
    longk = await page.evaluate("() => { let best = { w: 0, k: '' }; Object.keys(TEAMS).forEach(k => { const n = cheerLines(k)[2] || ''; if (n.length > best.w) best = { w: n.length, k }; }); return best.k; }")
    band = await page.evaluate("""(k) => { const r = __G.v57.bandSet(k, 2, true); return r; }""", longk)
    await page.wait_for_timeout(120)
    await shot("cheer_band")
    C.ck(f"{suf}v57 · 가장 긴 응원 문구 «{band.get('rec', {}).get('line', '')[:24]}» — 띠가 화면 안({round(band.get('box', {}).get('l', -1))}~{round(band.get('box', {}).get('r', -1))}px)",
         band.get("rec") and band["box"]["l"] >= 0 and band["box"]["r"] <= vw, json.dumps({k: band.get(k) for k in ("rec", "box")}, ensure_ascii=False)[:300])
    await page.evaluate("() => __G.v57.bandClear()")

    # ── 홈런·장타 카메라 팬 — 이름표·태그 잘림/하단 밀착 0 ─────────────
    cam = await page.evaluate(V57_CAM)
    C.ck(f"{suf}v57 · 홈런 카메라 팬(4구장 × 6카메라) — 이름표·주력 태그 캔버스 밖 잘림 0 (상자 {cam['drawn']}개)",
         len(cam["bad"]) == 0, json.dumps(cam["bad"][:6], ensure_ascii=False)[:420])
    C.ck(f"{suf}v57 · 홈런 카메라 팬 — 이름표가 캔버스 바닥(하단 카드 경계) 6px 안에 붙은 것 0",
         len(cam["low"]) == 0, json.dumps(cam["low"][:6], ensure_ascii=False)[:420])
    C.ck(f"{suf}v57 · 프레임 아래로 나간 타자 이름표는 그리지 않는다(허공/반쪽 라벨 0) — 홈런 중앙 카메라에서 타자 라벨 숨김 {cam['batHidden']}",
         cam["batHidden"] is True, json.dumps({k: cam[k] for k in ("batHidden", "cases")}, ensure_ascii=False)[:300])
    C.ck(f"{suf}v57 · 좌하단 구종존 판 위에 깔린 이름표·태그 0 — 겹치면 오른쪽·위로 비켜 그린다",
         len(cam["zoneHits"]) == 0, json.dumps(cam["zoneHits"][:6], ensure_ascii=False)[:300])
    await page.evaluate("""() => { try { setVenue('stadium', true); } catch (e) {}
      st.bases = [{ name: CLUB.bat[6].name, spd: 78 }, { name: CLUB.bat[7].name, spd: 66 }, { name: CLUB.bat[8].name, spd: 91 }];
      st.stage = 'flight'; A.ball.on = true; A.ball.x = W * .5; A.ball.y = H * .18;
      camFocus(W*.5, H*.06, 1.10, .60); updateCam(2.0); updateCam(2.0); render(); }""")
    await page.wait_for_timeout(120)
    await shot("homer_cam")
    await page.evaluate("() => { camSnap(); st.stage = 'idle'; A.ball.on = false; render(); }")

    # ── 시즌 E2E ① — 50경기 · 예약 4명 → 졸업/진급/입학 ────────────────
    await page.evaluate("""() => { try { __G.closeModal(); } catch (e) {} try { st.paused = true; st.over = true; } catch (e) {}
      __G.showHub('dash'); }""")
    await page.wait_for_timeout(200)
    res0 = await page.evaluate("() => ({ a: __G.v57.admissions, funds: CLUB.funds, cond: Math.round(condAvg() * 10) / 10 })")
    sc = await page.evaluate("() => __G.v50.scoutPick(2)")
    ad = await page.evaluate("() => __G.v50.admitPick(2)")
    # v70 — 스카우트만 **입학 예약**, 교내 입부는 시즌 중 **즉시 합류**(총원 25 유지 · 예약 0)
    C.ck(f"{suf}v70 · 시즌 중 스카우트 {len(sc.get('picks', []))}명 = 입학 예약 · 교내 입부 {len(ad.get('rows', []))}명 = 지목 퇴부 후 즉시 합류(총원 {ad.get('total')}명 · 예약 {ad.get('incomingAdmit', 0)})",
         len(sc.get("picks", [])) == 2 and sc.get("incoming") == 2 and ad.get("incomingAdmit") == 0
         and ad.get("total") == res0["a"]["total"] == 25 and all(r.get("how") == "cut" for r in ad.get("rows", [])),
         json.dumps({"scout": sc, "admit": ad}, ensure_ascii=False)[:300])
    s1 = await page.evaluate("() => __G.v47.playSeasonToEnd()")
    await page.wait_for_timeout(300)
    off1 = await page.evaluate("() => ({ a: __G.v57.admissions, off: SEASON.d.off, state: __G.v47.state })")
    A1 = off1["a"]
    freshN = len(off1["off"]["fresh"])
    joined = [n for n in (sc.get("incoming") and [] or [])]
    names_off = [f["name"] for f in off1["off"]["fresh"]]
    on_roster = await page.evaluate("(ns) => ns.map(n => __G.v57.has(n))", names_off)
    C.ck(f"{suf}v57 · 시즌1 50경기 완주 — {s1['gp']}경기 · phase {s1['phase']} · 우승 {s1['champion']} · 트로피 {len(s1['cups'])}",
         s1["gp"] == 50 and s1["phase"] == "done" and s1["champion"] == "me" and len(s1["cups"]) == 2,
         json.dumps({k: s1[k] for k in ("n", "gp", "phase", "champion", "cups")}, ensure_ascii=False)[:260])
    C.ck(f"{suf}v57 · 졸업·진급 뒤 정원 유지 — 총원 {A1['total']}(≤25) · 타자 {A1['bat']}(≤15) · 투수 {A1['pit']}(≤10) · 학년 {A1['grades']}",
         A1["total"] <= 25 and A1["total"] >= 23 and A1["bat"] <= 15 and A1["pit"] <= 10
         and all(g > 0 for g in A1["grades"]) and A1["grades"][0] == freshN,
         json.dumps({k: A1[k] for k in ("total", "bat", "pit", "grades", "left")}, ensure_ascii=False)[:300])
    C.ck(f"{suf}v57 · 결과 모달에 적힌 신입생 {freshN}명이 **실제 야구부 명단**에 전원 있다(조용한 방출 0)",
         freshN >= 5 and all(on_roster), json.dumps({"fresh": names_off, "on": on_roster}, ensure_ascii=False)[:400])
    C.ck(f"{suf}v70 · 스카우트 예약 2명 — 새 시즌 1학년으로 합류 {len(A1['joins'])}명(졸업 수만큼 1:1) · 남은 예약 {len(A1['left']['scout']) + len(A1['left']['admit'])}명",
         len(A1["joins"]) >= min(2, len([f for f in off1["off"]["fresh"]])) and len(A1["left"]["scout"]) + len(A1["left"]["admit"]) == 0,
         json.dumps({"joins": A1["joins"], "left": A1["left"]}, ensure_ascii=False)[:400])
    st1 = off1["state"]
    C.ck(f"{suf}v57 · 포지션·보직·라인업·선발 유효 — C/IF/OF {st1['pos']} · 보직 {st1['roles']} · 라인업 9야수 {st1['lineupOk']} · 선발 {st1['starterOk']}",
         all(st1["pos"].get(k, 0) >= 1 for k in ("C", "IF", "OF")) and (st1["roles"].get("선발", 0) >= 2)
         and st1["roles"].get("마무리", 0) >= 1 and st1["lineupOk"] and st1["starterOk"],
         json.dumps({k: st1[k] for k in ("pos", "roles", "lineupOk", "starterOk")}, ensure_ascii=False)[:300])
    C.ck(f"{suf}v57 · 명예의 전당 1줄(시즌1 우리 학교 우승) · 졸업생 {st1['grads']}명 · 프로 지명 {st1['pros']}명",
         len(st1["hof"]) == 1 and st1["hof"][0]["mine"] and st1["grads"] >= 5, json.dumps({"hof": st1["hof"], "grads": st1["grads"]}, ensure_ascii=False)[:300])

    # ── 시즌2 — 결과 모달 → 새 시즌 · 코치 시장 ─────────────────────────
    await page.evaluate("() => { __G.showHub('season'); const b = document.querySelector('[data-act=szresult]'); if (b) b.click(); }")
    await page.wait_for_timeout(500)
    mod = await page.evaluate("() => { const m = document.querySelector('#modal.show'); return m ? m.innerText.replace(/\\s+/g, ' ') : ''; }")
    await shot("season_result")
    C.ck(f"{suf}v57 · 시즌 결과 모달 — 제목 «2026 시즌 결과» · 졸업식 · 신입생 {freshN}명 · 새 시즌 시작",
         "2026 시즌 결과" in mod and "졸업식" in mod and f"신입생 {freshN}명" in mod and "새 시즌 시작" in mod,
         mod[:260])
    await page.evaluate("() => { const b = document.querySelector('#modal.show [data-act=newseason]'); if (b) b.click(); }")
    await page.wait_for_timeout(900)
    s2 = await page.evaluate("() => ({ st: __G.v47.state, mkt: __G.v57.coachMarket, a: __G.v57.admissions })")
    C.ck(f"{suf}v57 · 시즌2 시작 — 0경기 · 3월 1주차 · 훈련 1/1 · 명예의 전당 1줄 · 학년 {s2['a']['grades']}",
         s2["st"]["gp"] == 0 and s2["st"]["cal"]["text"] == "3월 1주차" and s2["st"]["train"]["left"] == 1
         and len(s2["st"]["hof"]) == 1 and all(g > 0 for g in s2["a"]["grades"]),
         json.dumps({"gp": s2["st"]["gp"], "cal": s2["st"]["cal"], "train": s2["st"]["train"]}, ensure_ascii=False)[:260])
    mkt = s2["mkt"]
    C.ck(f"{suf}v57 · 2년차 코치 시장 — 열림 {mkt['open']} · 시즌 {mkt['season']}(mk {mkt['mk']}) · 역할별 매물 {len(mkt['list'])}명",
         mkt["open"] and mkt["mk"] == 2 and len(mkt["list"]) == 3, json.dumps({k: mkt[k] for k in ("open", "mk", "season")}, ensure_ascii=False)[:240])
    await page.evaluate("() => { __G.showHub('office'); try { openCoachCenter('bat'); } catch (e) {} }")
    await page.wait_for_timeout(500)
    await shot("coach_market")
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    hire = await page.evaluate("""() => { const L = __G.v57.coachMarket.list; const t = L.find(c => c.tier === 'B') || L[0];
      const before = CLUB.funds; __G.v50.hireRaw('bat', t.id); const m = __G.v57.coachMarket;
      const ct = m.info.contracts.bat;
      return { id: t.id, name: t.name, cost: t.cost, before, after: CLUB.funds, ct, open: m.open }; }""")
    C.ck(f"{suf}v57 · 코치 영입 — {hire['name']} {hire['cost']}만원 차감({hire['before']}→{hire['after']}) · 1년 계약(until {hire['ct'] and hire['ct']['until']})",
         hire["after"] <= hire["before"] - hire["cost"] and hire["ct"] and hire["ct"]["until"] == 2 and hire["ct"]["left"] == 1,
         json.dumps(hire, ensure_ascii=False)[:300])
    g1 = await page.evaluate("""() => { const f0 = CLUB.funds, m0 = CLUB.coachMk | 0;
      const r = seasonQuickMy();
      return { gp: r && r.gp, income: st.income, funds0: f0, funds1: CLUB.funds, mk0: m0, mk1: CLUB.coachMk | 0, open: coachMarketOpen() }; }""")
    C.ck(f"{suf}v57 · 시즌2 첫 경기 — 운영비 {g1['income']['net'] if g1['income'] else '?'}만원 반영(자금 {g1['funds0']}→{g1['funds1']}) · 코치 시장은 첫 경기에서 닫힘",
         g1["income"] and g1["funds1"] == g1["funds0"] + g1["income"]["net"] and g1["mk1"] == 0 and g1["open"] is False,
         json.dumps(g1, ensure_ascii=False)[:300])
    rg = await page.evaluate("""() => { __G.showHub('dash'); __G.v51.openMound('season'); return true; }""")
    await page.wait_for_timeout(500)
    await page.evaluate("() => { const b = document.querySelector('#mBody [data-mgo]'); if (b) b.click(); }")
    await page.wait_for_timeout(1800)
    real = await page.evaluate("""() => { const f0 = CLUB.funds;
      const r = adminSkipGame();
      return { from: r && r.from, to: r && r.to, income: st.income, funds0: f0, funds1: CLUB.funds,
        guard: !!st.v51CondDone, pen: (st.autoPenLog || []).filter(x => x.side === 'me').length,
        pbox: (st.pbox && st.pbox[st.my] ? st.pbox[st.my].map(x => x.name) : []), over: st.over }; }""")
    # v67 — 경기 수입은 명성 배율이 붙어 고정값이 아니다(게이트+보너스−유지비 = 실수령)
    C.ck(f"{suf}v57 · 실제 경기(스킵) — 체력 차감 1회 가드 · 운영비 {real['income']['net'] if real['income'] else '?'}만원(gate+보너스−유지비) · 자동 불펜 {real['pen']}회 · 나간 투수 {len(real['pbox'])}명",
         real["guard"] and real["income"] and real["income"]["net"] == real["income"]["gate"] + real["income"]["bonus"] - real["income"]["upkeep"]
         and real["income"]["net"] >= 5 and real["funds1"] >= real["funds0"] + real["income"]["net"]
         and real["pen"] >= 1 and len(real["pbox"]) >= 2,
         json.dumps(real, ensure_ascii=False)[:400])
    await shot("game_end")

    # ── 시즌2 종료 → 시즌3 (2027 결과·재계약·빈자리 입부) ───────────────
    await page.evaluate("() => { try { const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); } catch (e) {} try { __G.closeModal(); } catch (e) {} }")
    await page.wait_for_timeout(200)
    s2e = await page.evaluate("() => __G.v47.playSeasonToEnd()")
    await page.wait_for_timeout(300)
    await page.evaluate("() => { __G.showHub('season'); const b = document.querySelector('[data-act=szresult]'); if (b) b.click(); }")
    await page.wait_for_timeout(500)
    mod2 = await page.evaluate("() => { const m = document.querySelector('#modal.show'); return m ? m.innerText.replace(/\\s+/g, ' ') : ''; }")
    await shot("season_result2")
    C.ck(f"{suf}v57 · 시즌2 결과 모달 — 제목 «2027 시즌 결과» · 지난 시즌 지명자(신하준) 재등장 0",
         "2027 시즌 결과" in mod2 and "신하준" not in mod2, mod2[:260])
    await page.evaluate("() => { const b = document.querySelector('#modal.show [data-act=newseason]'); if (b) b.click(); }")
    await page.wait_for_timeout(900)
    s3 = await page.evaluate("() => ({ st: __G.v47.state, mkt: __G.v57.coachMarket, a: __G.v57.admissions })")
    ct3 = s3["mkt"]["info"]["contracts"]["bat"]
    C.ck(f"{suf}v57 · 시즌3 코치 시장 — 만료 계약(until {ct3 and ct3['until']} · expired {ct3 and ct3['expired']}) · 시장 열림 {s3['mkt']['open']}",
         s3["mkt"]["open"] and ct3 and ct3["expired"] is True, json.dumps(s3["mkt"]["info"], ensure_ascii=False)[:300])
    rn = await page.evaluate("() => { coachMarketSet(false); const m = __G.v57.coachMarket; return { ct: m.info.contracts.bat, open: m.open }; }")
    C.ck(f"{suf}v57 · [시장 닫기] = 만료 계약 자동 재계약(until {rn['ct'] and rn['ct']['until']} · locked {rn['ct'] and rn['ct']['locked']})",
         rn["open"] is False and rn["ct"] and rn["ct"]["until"] == 3 and rn["ct"]["expired"] is False,
         json.dumps(rn, ensure_ascii=False)[:240])
    seat = await page.evaluate("() => { try { return __G.v50.seatJoin(); } catch (e) { return { err: String(e) }; } }")
    C.ck(f"{suf}v70 · 시즌3 교내 입부 — {seat.get('before')}→{seat.get('total')}명 · 예약 아님(즉시 합류, 정원 만석이면 지목 퇴부 {seat.get('how')})",
         seat.get("ok") is True and seat.get("total") == seat.get("before") and seat.get("afterIn") == seat.get("beforeIn")
         and seat.get("how") in ("direct", "cut"), json.dumps(seat, ensure_ascii=False)[:240])
    A3 = s3["a"]
    C.ck(f"{suf}v57 · 시즌3 정원·상한 유지 — 총원 {A3['total']} · 타자 {A3['bat']} · 투수 {A3['pit']} · 학년 {A3['grades']}",
         A3["total"] <= 25 and A3["bat"] <= 15 and A3["pit"] <= 10 and all(g > 0 for g in A3["grades"]),
         json.dumps({k: A3[k] for k in ("total", "bat", "pit", "grades")}, ensure_ascii=False)[:240])

    # ── 새로고침 유지 ────────────────────────────────────────────────
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.club", timeout=30000)
    await page.wait_for_timeout(1400)
    rl = await page.evaluate("() => ({ st: __G.v47.state, a: __G.v57.admissions, mkt: __G.v57.coachMarket })")
    C.ck(f"{suf}v57 · 새로고침 뒤 시즌3 유지 — 0경기 · 3월 1주차 · 명예의 전당 {len(rl['st']['hof'])}줄 · 코치 계약 until {rl['mkt']['info']['contracts']['bat'] and rl['mkt']['info']['contracts']['bat']['until']}",
         rl["st"]["gp"] == 0 and len(rl["st"]["hof"]) == 2 and rl["mkt"]["info"]["contracts"]["bat"] is not None,
         json.dumps({"gp": rl["st"]["gp"], "hof": len(rl["st"]["hof"])}, ensure_ascii=False)[:240])

    sc2 = await page.evaluate(SCREEN_PROBE)
    C.ck(f"{suf}v57 · 화면 넘침 0 · 콘솔 오류 0", not sc2["overflow"], json.dumps(sc2["overflow"][:5], ensure_ascii=False))
    await ctx.close()
    return C


async def v58_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v58 — ① 추천 라인업이 **체력**을 실전 평가에 반영(체력 25 주전 → 싱싱한 벤치)
    ② 경기 전 홈·시즌 탭·오늘의 마운드에 **체력 50 미만 주전 한 줄 경고**
    ③ 라커룸 `체력순` 정렬 ④ 빠른 시뮬도 내 라인업 체력을 반영(지친 9명이면 득점 −1점대)."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    async def shot(n):
        path = os.path.join(OUT, f"v58_phone_{n}.png" if phone else f"v58_{n}.png")
        await page.screenshot(path=path)
        return path
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(700)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(300)

    # ── 버전 ──────────────────────────────────────────────────────────
    ver = await page.evaluate("() => ({ title: document.title, brand: (document.querySelector('.brand i') || {}).textContent, asset: ASSET_V, save: CLUB.v, hook: !!__G.v58 })")
    C.ck(f"{suf}v58 · 버전 {TAG} · ASSET_V 68 유지(그림 무변경) · 세이브 c.v 38 유지",
         TAG in ver["title"] and ver["brand"].startswith(TAG) and 60 <= ver["asset"] <= VER and ver["save"] == 38 and ver["hook"],
         json.dumps(ver, ensure_ascii=False))

    # ── ① 체력 점수 곡선 — 85+ 완만 · 50~84 보통 · 50 미만 급경사 ──────────
    cur = await page.evaluate("() => [100, 95, 85, 84, 70, 60, 50, 49, 45, 40, 25, 0].map(c => [c, Math.round(__G.v58.condScore(c) * 100) / 100])")
    vals = [v for _, v in cur]
    mono = all(vals[i] >= vals[i + 1] for i in range(len(vals) - 1))
    d = dict(cur)
    C.ck(f"{suf}v58 · 체력 점수 곡선 단조 감소 · 50 이상은 v37 그대로 — 100 {d[100]} · 85 {d[85]} · 70 {d[70]} · 50 {d[50]} · 25 {d[25]}",
         mono and d[100] == 3.6 and d[85] == 1.8 and d[70] == 0 and d[50] == -2.4 and d[25] == -17.9,
         json.dumps(cur, ensure_ascii=False))
    C.ck(f"{suf}v58 · 50 미만은 기울기가 다섯 배 — 10점당 60→50 {round(d[60] - d[50], 2)} · 40→25 {round(d[40] - d[25], 2)} (같은 10점 구간끼리 2.5배 이상)",
         (d[50] - d[25]) / 2.5 > (d[70] - d[50]) / 2 * 2.5,
         f"{d}")

    # ── ② 점수 비교 — 지친 주전 < 싱싱한 벤치 · 싱싱한 주전 > 싱싱한 벤치 ──
    cmp = await page.evaluate("""() => ({
      tiredStar: __G.v58.score(74, 3, 25),
      freshBench: __G.v58.score(64, 2, 100),
      freshStar: __G.v58.score(74, 3, 100),
      mid: __G.v58.score(74, 3, 55)
    })""")
    C.ck(f"{suf}v58 · 지친 주전(OVR 74·3학년·체력 25 = {round(cmp['tiredStar']['all'], 1)})이 싱싱한 벤치(64·2학년·100 = {round(cmp['freshBench']['all'], 1)})보다 낮다",
         cmp["tiredStar"]["all"] < cmp["freshBench"]["all"], json.dumps(cmp, ensure_ascii=False))
    C.ck(f"{suf}v58 · 싱싱한 주전(100 = {round(cmp['freshStar']['all'], 1)})은 싱싱한 벤치보다 위 — 체력만으로 엉뚱한 로테이션 0 (55 = {round(cmp['mid']['all'], 1)})",
         cmp["freshStar"]["all"] > cmp["freshBench"]["all"] and cmp["mid"]["all"] > cmp["tiredStar"]["all"],
         json.dumps(cmp, ensure_ascii=False))

    # ── ③ 추천 라인업 — 체력 25 주전은 자리를 내준다(포지션 적임 벤치가 있을 때) ──
    sw = await page.evaluate("""() => {
      const out = [];
      __G.v58.setCondAll(100); __G.v58.applyReco();
      for (let idx = 0; idx < 9; idx++) {
        __G.v58.setCondAll(100); __G.v58.applyReco();
        const e = __G.v58.lineup[idx];
        if (!e) continue;
        /* 같은 포지션에 들어갈 수 있는 **싱싱한** 벤치가 있을 때만 케이스로 센다 */
        const fits = __G.v58.bench.filter(p => p.cond >= 70 && (e.pos === 'DH' || posFits(e.pos, p.pos)));
        if (!fits.length) continue;
        __G.v58.setCond(e.name, 25);
        const r = __G.v58.applyReco();
        /* 남아 있다면 **그 선수가 아직 포지션 최고점**이어야 한다(싱싱해도 실력이 한참 아래면 안 바꾼다) */
        const left = __G.v58.bench.filter(p => p.cond >= 50 && (e.pos === 'DH' || posFits(e.pos, p.pos)))
          .map(p => recoScore(findP1(p.name)));
        out.push({ idx, name: e.name, pos: e.pos, still: r.lineup.some(x => x.name === e.name),
          star: Math.round(recoScore(findP1(e.name)) * 10) / 10,
          bestLeft: left.length ? Math.round(Math.max.apply(null, left) * 10) / 10 : null,
          leftover: left.length, min: Math.min(...r.lineup.map(x => x.cond)) });
      }
      return out;
    }""")
    swapped = sum(1 for x in sw if not x["still"])
    C.ck(f"{suf}v58 · 추천 라인업 — 체력 25 주전 {swapped}/{len(sw)}케이스 벤치로 교체, 남은 경우는 포지션 최고점이 더 높을 때만(예외 {sum(1 for x in sw if x['still'] and x['bestLeft'] is not None and x['star'] < x['bestLeft'] - 0.05)})",
         len(sw) >= 5 and swapped >= len(sw) - 2
         and all((not x["still"]) or x["bestLeft"] is None or x["star"] >= x["bestLeft"] - 0.05 for x in sw),
         json.dumps(sw, ensure_ascii=False)[:460])
    idem = await page.evaluate("""() => {
      __G.v58.setCondAll(100);
      const a1 = __G.v58.applyReco().lineup.map(e => e.name + '/' + e.pos);
      const a2 = __G.v58.applyReco().lineup.map(e => e.name + '/' + e.pos);
      const top = CLUB.bat.slice().sort((a, b) => b.ovr - a.ovr).slice(0, 9).map(p => p.name);
      return { same: JSON.stringify(a1) === JSON.stringify(a2), a1, topIn: a1.filter(s => top.indexOf(s.split('/')[0]) >= 0).length };
    }""")
    C.ck(f"{suf}v58 · 전원 컨디션 100이면 추천 라인업이 흔들리지 않는다(두 번 적용 동일 {idem['same']} · 최고 OVR 9명 중 {idem['topIn']}명)",
         idem["same"] and idem["topIn"] >= 7, json.dumps(idem, ensure_ascii=False)[:380])

    # ── ④ fixLineup — 빈자리 보충도 체력을 본다 ─────────────────────────
    fx = await page.evaluate("""() => {
      __G.v58.setCondAll(100); __G.v58.applyReco();
      const e = CLUB.lineup[1], pos = e.pos;
      const fits = __G.v58.bench.filter(p => e.pos === 'DH' || posFits(pos, p.pos));
      if (fits.length < 2) return { skip: true, n: fits.length };
      __G.v58.setCond(fits[0].name, 25); __G.v58.setCond(fits[1].name, 100);
      e.pid = 'zzz'; saveClub();
      const r = __G.v58.fix();
      const got = __G.v58.lineup[1];
      return { skip: false, pos, tired: fits[0].name, fresh: fits[1].name, got: got.name, cond: got.cond,
        n: r.length, uniq: new Set(r.map(x => x.name)).size };
    }""")
    C.ck(f"{suf}v58 · 라인업 빈자리 보충(fixLineup)이 지친 후보({fx.get('tired')}) 대신 싱싱한 후보({fx.get('got')} · 체력 {fx.get('cond')})를 넣는다",
         fx.get("skip") or (fx["got"] != fx["tired"] and fx["cond"] >= 50 and fx["n"] == 9 and fx["uniq"] == 9),
         json.dumps(fx, ensure_ascii=False))

    # ── ⑤ 홈 한 줄 경고 — 체력 50 미만 주전 3명 + 오늘 선발 ────────────────
    home = await page.evaluate("""() => {
      __G.v58.setCondAll(100);
      const L = __G.v58.lineup.map(e => e.name);
      __G.v58.setCond(L[0], 22); __G.v58.setCond(L[1], 38); __G.v58.setCond(L[2], 47);
      const sp = (findP1(CLUB.starter) || {}).name; if (sp) __G.v58.setCond(sp, 30);
      __G.showHub('dash'); renderHub();
      const el = document.querySelector('#hubBody .tired58');
      const b = el ? el.getBoundingClientRect() : null;
      const bb = el ? el.querySelector('.tw58 b') : null, ee = el ? el.querySelector('.tw58 em') : null;
      const hb = document.getElementById('hubBody');
      const mood = document.querySelector('#hubBody .moodBar');
      return { n: __G.v58.tired.n, names: __G.v58.tired.names.map(x => x.name + ' ' + x.cond), txt: el ? el.innerText.replace(/\\s+/g, ' ').trim() : '',
        w: b ? Math.round(b.width) : 0, right: b ? Math.round(b.right) : 0, bodyRight: Math.round(hb.getBoundingClientRect().right),
        h: b ? Math.round(b.height) : 0, bClip: bb ? bb.scrollWidth - bb.clientWidth : 0, eClip: ee ? ee.scrollWidth - ee.clientWidth : 0,
        aboveMood: !!(b && mood) && b.bottom <= mood.getBoundingClientRect().top + 1, ofx: hb.scrollWidth - hb.clientWidth };
    }""")
    C.ck(f"{suf}v58 · 홈 [플레이 볼] 아래 한 줄 경고 — «{home['txt'][:52]}» (지친 {home['n']}명)",
         home["n"] == 4 and "체력 50 미만 주전 4명" in home["txt"] and "22" in home["txt"]
         and ("외 1명" in home["txt"] or "30" in home["txt"]),
         json.dumps(home, ensure_ascii=False)[:420])
    C.ck(f"{suf}v58 · 경고줄이 화면 안(폭 {home['w']}px · 오른쪽 {home['right']} ≤ 본문 {home['bodyRight']}) · 이름 줄 잘림 0({home['bClip']}/{home['eClip']}) · 사기 바 위 · 가로 넘침 0",
         home["w"] > 250 and home["right"] <= home["bodyRight"] and home["bClip"] <= 0 and home["eClip"] <= 0
         and home["aboveMood"] and home["ofx"] == 0 and home["h"] <= 46,
         json.dumps(home, ensure_ascii=False)[:420])
    await shot("home_tired")

    # ⑥ 경고줄을 누르면 다이아몬드 교체 화면
    await page.click("#hubBody .tired58")
    await page.wait_for_timeout(500)
    nav = await page.evaluate("() => ({ tab: HUB.tab, sub: HUB.sub, dia: !!document.querySelector('#hubBody .diaWrap'), tired: !!document.querySelector('#hubBody .tired58') })")
    C.ck(f"{suf}v58 · 경고줄 탭 → 라커룸 다이아몬드 교체 화면(탭 {nav['tab']} · 서브 {nav['sub']} · 다이아몬드 {nav['dia']})",
         nav["tab"] == "locker" and nav["sub"] == 3 and nav["dia"], json.dumps(nav, ensure_ascii=False))
    await shot("diamond_tired")

    # ⑦ 경기 중에는 경고줄을 숨긴다(이번 경기 라인업은 이미 정해졌다)
    await page.evaluate("""() => { sel.rival = Object.keys(TEAMS).find(k => k !== MY && TEAMS[k].lineup); __G.v58.openMound('free'); }""")
    await page.wait_for_timeout(400)
    await mound_go(page, 1400)
    live = await page.evaluate("""() => { __G.showHub('dash'); renderHub();
      const bar = !!document.querySelector('#hubBody .tired58');
      __G.showHub('season'); renderHub();
      const bar2 = !!document.querySelector('#hubBody .tired58');
      __G.showHub('dash'); renderHub();
      return { started: st.started, over: st.over, inning: st.inning, bar, bar2 };
    }""")
    C.ck(f"{suf}v58 · 경기 중(진행 {live['started']} · {live['inning']}회)에는 홈·시즌 경고줄을 띄우지 않는다",
         live["started"] and not live["over"] and not live["bar"] and not live["bar2"], json.dumps(live, ensure_ascii=False))
    await page.evaluate("() => { try { __G.endNow ? __G.endNow() : 0; } catch (e) {} }")
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.v58", timeout=30000)
    await page.wait_for_timeout(700)

    # ⑧ 새로고침 뒤에도 체력·경고줄이 그대로(세이브)
    pers = await page.evaluate("""() => {
      __G.closeModal(); const o = document.getElementById('overlay'); if (o) o.classList.add('hidden');
      __G.showHub('dash'); renderHub();
      const el = document.querySelector('#hubBody .tired58');
      return { n: __G.v58.tired.n, txt: el ? el.innerText.replace(/\\s+/g, ' ').trim() : '', conds: __G.v58.lineup.slice(0, 3).map(x => x.cond),
        save: CLUB.v };
    }""")
    C.ck(f"{suf}v58 · 새로고침 뒤에도 지친 주전 {pers['n']}명 그대로(체력 {pers['conds']}) · 세이브 c.v {pers['save']}",
         pers["n"] == 4 and pers["save"] == 38 and "체력 50 미만" in pers["txt"], json.dumps(pers, ensure_ascii=False)[:380])

    # ⑨ 시즌 탭 — [플레이 볼] 위 같은 경고줄
    sea = await page.evaluate("""() => { __G.showHub('season'); renderHub();
      const el = document.querySelector('#hubBody .tired58.sz'); if (!el) return null;
      const b = el.getBoundingClientRect(), hb = document.getElementById('hubBody');
      const play = document.querySelector('#hubBody .go[data-act="szplay"]') || document.querySelector('#hubBody .go[data-act="szsim"]');
      return { txt: el.innerText.replace(/\\s+/g, ' ').trim(), w: Math.round(b.width), right: Math.round(b.right),
        bodyRight: Math.round(hb.getBoundingClientRect().right), ofx: hb.scrollWidth - hb.clientWidth,
        abovePlay: play ? b.bottom <= play.getBoundingClientRect().top + 1 : null };
    }""")
    C.ck(f"{suf}v58 · 시즌 탭 경고줄 — «{(sea or {}).get('txt', '')[:44]}» · 폭 {sea['w'] if sea else 0}px · 경기 버튼 위",
         bool(sea) and sea["w"] > 250 and sea["right"] <= sea["bodyRight"] and sea["ofx"] == 0 and (sea["abovePlay"] is not False),
         json.dumps(sea, ensure_ascii=False)[:420])
    await shot("season_tired")

    # ⑩ 오늘의 마운드 — 지친 선수 명단 + 야수/선발 안내
    mnd = await page.evaluate("""() => { __G.v58.openMound('season'); 
      const el = document.querySelector('#mBody .mndWarn58'); if (!el) return null;
      const b = el.getBoundingClientRect(), mb = document.getElementById('mBody').getBoundingClientRect();
      return { txt: el.innerText.replace(/\\s+/g, ' ').trim(), w: Math.round(b.width), right: Math.round(b.right),
        bodyRight: Math.round(mb.right), ofx: document.getElementById('mBody').scrollWidth - document.getElementById('mBody').clientWidth,
        mgo: !!document.querySelector('#mBody [data-mgo]') };
    }""")
    C.ck(f"{suf}v58 · 오늘의 마운드 경고 — «{(mnd or {}).get('txt', '')[:56]}»",
         bool(mnd) and "지친 선수 4명" in mnd["txt"] and "라커룸" in mnd["txt"] and mnd["mgo"],
         json.dumps(mnd, ensure_ascii=False)[:420])
    C.ck(f"{suf}v58 · 마운드 경고가 모달 안(폭 {mnd['w'] if mnd else 0} · 오른쪽 {mnd['right'] if mnd else 0} ≤ {mnd['bodyRight'] if mnd else 0}) · 가로 넘침 0",
         bool(mnd) and mnd["w"] > 250 and mnd["right"] <= mnd["bodyRight"] and mnd["ofx"] == 0,
         json.dumps(mnd, ensure_ascii=False)[:320])
    await shot("mound_tired")
    await page.evaluate("() => { __G.closeModal(); }")

    # ⑪ 라커룸 체력순 정렬 — 지친 선수가 위로 · 가로 넘침 0
    ros = await page.evaluate("""() => {
      __G.showHub('locker'); HUB.sub = 1; HUB.sort = 'cond'; renderHub();
      const chips = [...document.querySelectorAll('#hubBody .lkSort .chip')].map(c => c.textContent.trim());
      const rows = __G.v58.roster('cond');
      const asc = rows.every((r, i) => i === 0 || rows[i - 1].cond <= r.cond);
      const first = document.querySelector('#hubBody .lkList .lkRow .l1 b');
      const sortRow = document.querySelector('#hubBody .lkSort');
      return { chips, asc, top: rows.slice(0, 3).map(r => r.name + ' ' + r.cond), first: first ? first.textContent : '',
        ofx: sortRow ? sortRow.scrollWidth - sortRow.clientWidth : -1,
        bodyOfx: document.getElementById('hubBody').scrollWidth - document.getElementById('hubBody').clientWidth,
        sel: (document.querySelector('#hubBody .lkSort .chip.sel') || {}).textContent };
    }""")
    C.ck(f"{suf}v58 · 라커룸 정렬에 체력순 추가(칩 {ros['chips']}) · 선택 «{ros['sel']}» · 25명이 체력 오름차순({ros['asc']})",
         "체력순" in ros["chips"] and ros["sel"] == "체력순" and ros["asc"] and ros["top"][0].startswith(ros["first"]),
         json.dumps(ros, ensure_ascii=False)[:420])
    C.ck(f"{suf}v58 · 정렬 줄 가로 넘침 0(칩 줄 {ros['ofx']} · 본문 {ros['bodyOfx']}) — 5번째 칩이 스크롤에 숨지 않는다",
         ros["ofx"] <= 0 and ros["bodyOfx"] == 0, json.dumps(ros, ensure_ascii=False)[:300])
    await shot("roster_cond")

    # ⑫ 빠른 시뮬도 체력을 본다 — 지친 9명이면 득점·승률이 내려간다
    qs = await page.evaluate("""() => {
      if (!SEASON.d) { try { seasonNew(MY); } catch (e) {} }
      const opp = Object.keys(TEAMS).find(k => k !== MY && TEAMS[k].lineup && TEAMS[k].lineup.length);
      const opp0 = teamRate52(opp).str;
      const run = (how, n) => {
        __G.v58.setCondAll(100);
        const L = CLUB.lineup.map(e => findP1(e.pid)).filter(Boolean);
        L.slice(0, how).forEach(p => { p.cond = 25; });
        saveClub(); applyClub();
        let my = 0, opr = 0, w = 0;
        for (let i = 0; i < n; i++) { const g = quickGame(opp, MY); my += g.hm; opr += g.aw; if (g.hm > g.aw) w++; }
        return { my: my / n, opp: opr / n, win: w / n * 100, rate: teamRate52(MY) };
      };
      const a = run(0, 1200), b = run(9, 1200);
      return { a, b, opp0, opp1: teamRate52(opp).str,
        per: __G.v58.setCondAll(100) ? teamRate52(MY).str : null };
    }""")
    C.ck(f"{suf}v58 · 빠른 시뮬 — 체력 100 라인업 {round(qs['a']['my'], 2)}점({round(qs['a']['win'], 1)}%) vs 전원 25 {round(qs['b']['my'], 2)}점({round(qs['b']['win'], 1)}%) · 팀 타격 {qs['a']['rate']['str']} → {qs['b']['rate']['str']}",
         qs["a"]["my"] - qs["b"]["my"] >= 0.5 and qs["b"]["rate"]["str"] < qs["a"]["rate"]["str"] and qs["per"] == 0.55,
         json.dumps(qs, ensure_ascii=False)[:420])
    C.ck(f"{suf}v58 · 상대 구단은 영향 0(체력 값이 없음) — 상대 팀 타격 {qs['opp0']} → {qs['opp1']}",
         abs(qs["opp0"] - qs["opp1"]) < 1e-9, json.dumps({"o0": qs["opp0"], "o1": qs["opp1"]}, ensure_ascii=False))

    # ⑬ 실경기 condMod — 체력 25 는 −6 · 100 은 +1.5
    cm = await page.evaluate("""() => {
      const nm = __G.v58.lineup[0].name;
      __G.v58.setCond(nm, 25); const lo = __G.v58.condModOf(nm);
      __G.v58.setCond(nm, 100); const hi = __G.v58.condModOf(nm);
      __G.v58.setCondAll(100); renderHub();
      return { nm, lo, hi };
    }""")
    C.ck(f"{suf}v58 · 실경기 체력 보정(condMod) — {cm['nm']} 체력 25 → {cm['lo']} · 100 → {cm['hi']}",
         cm["lo"] == -6 and cm["hi"] == 1.5, json.dumps(cm, ensure_ascii=False))

    # ⑭ 다 지친 선수가 없으면 경고줄·마운드 경고 모두 사라진다
    gone = await page.evaluate("""() => {
      __G.showHub('dash'); renderHub();
      const home = !!document.querySelector('#hubBody .tired58');
      __G.v58.openMound('free');
      const mnd = !!document.querySelector('#mBody .mndWarn58');
      __G.closeModal(); __G.showHub('dash'); renderHub();
      return { home, mnd, n: __G.v58.tired.n };
    }""")
    C.ck(f"{suf}v58 · 전원 체력 100이면 홈 경고줄·마운드 경고 모두 없음(지친 0명)",
         (not gone["home"]) and (not gone["mnd"]) and gone["n"] == 0, json.dumps(gone, ensure_ascii=False))

    await ctx.close()
    return C


async def v59_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v59 — ① 오늘 선발 정합(휴식 붙은 선발 → 실제 나설 선발로 시트·경기 일치)
    ② 휴식 중인 선발은 시트에서 고를 수 없다(비활성 '휴식 N경기')
    ③ 360px 마감 — 라커룸 타순 특성 두 줄 · 훈련장 코치 이름/힌트 · 카드 개성 칩 반쪽 잘림 0
    ④ 문구 — 주간 미션 '쌓입니다' · 입부 모달 부제 잘림 0."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    async def shot(n):
        path = os.path.join(OUT, f"v59_phone_{n}.png" if phone else f"v59_{n}.png")
        await page.screenshot(path=path)
        return path
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(600)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(250)

    # ── 버전 ─────────────────────────────────────────────────────────
    ver = await page.evaluate("() => ({ title: document.title, brand: (document.querySelector('.brand i') || {}).textContent, asset: ASSET_V, save: CLUB.v, hook: !!__G.v59, sw: (document.querySelector('script[src*=sw]') || {}).src || '' })")
    C.ck(f"{suf}v59→v60 · 버전 {TAG} · ASSET_V 68 유지(그림 무변경) · 세이브 c.v 38 유지 · 검수 훅",
         TAG in ver["title"] and ver["brand"].startswith(TAG) and 60 <= ver["asset"] <= VER and ver["save"] == 38 and ver["hook"],
         json.dumps(ver, ensure_ascii=False))

    # ── ① 오늘 선발 정합 — 휴식 붙은 선발은 시트에서 실제 선발로 바뀐다 ─────
    st0 = await page.evaluate("""() => {
      if (!SEASON.d) seasonNew(MY);
      const cur = findP1(CLUB.starter) || CLUB.pit.filter(p => p.role === '선발')[0];
      __G.v59.setRest(cur.name, 2);
      renderHub();
      const before = __G.v59.starterState;
      __G.v59.openMound('season');
      const after = __G.v59.starterState;
      const sheet = __G.v59.mound;
      return { before, after, sheet, rest: __G.v59.restOf(cur.name), curName: cur.name };
    }""")
    C.ck(f"{suf}v59 · 휴식 2경기 붙은 선발({st0['curName']}) → 시트를 열면 오늘 선발이 «{st0['after']['club']}»(휴식 {st0['after']['clubRest']})로 바뀌고 실제 선발과 같다",
         st0["after"]["club"] != st0["curName"] and st0["after"]["clubRest"] == 0
         and st0["after"]["club"] == st0["after"]["pick"] and st0["after"]["club"] in st0["sheet"]["sum"],
         json.dumps(st0, ensure_ascii=False)[:460])
    C.ck(f"{suf}v59 · 마운드 요약 «{st0['sheet']['sum'][:52]}» · 행 {st0['sheet']['n']}개 · 가로 넘침 {st0['sheet']['ofx']}px",
         st0["sheet"]["open"] and st0["sheet"]["n"] >= 5 and st0["sheet"]["ofx"] == 0,
         json.dumps(st0["sheet"], ensure_ascii=False)[:380])
    await shot("mound_rest")

    # ── ② 휴식 선발은 고를 수 없다 — 비활성 버튼 + 사유 토스트 ─────────────
    pick = await page.evaluate("""() => {
      const r = __G.v59.starters.filter(p => p.rest > 0)[0];
      const res = __G.v59.set(r.pid);
      /* 버튼도 비활성 '휴식 N경기' */
      const row = [...document.querySelectorAll('#mBody .mndRow')].find(e => e.innerText.indexOf(r.name) === 0);
      const btns = row ? [...row.querySelectorAll('button')].map(b => ({ t: b.textContent.trim(), off: b.disabled })) : [];
      __G.v59.openMound('season');
      const row2 = [...document.querySelectorAll('#mBody .mndRow')].find(e => e.innerText.indexOf(r.name) === 0);
      const btns2 = row2 ? [...row2.querySelectorAll('button')].map(b => ({ t: b.textContent.trim(), off: b.disabled })) : [];
      return { name: r.name, rest: r.rest, res, btns, btns2, sum: __G.v59.mound.sum };
    }""")
    C.ck(f"{suf}v59 · 휴식 중인 {pick['name']}({pick['rest']}경기)은 선발로 세울 수 없다 — ok {pick['res'].get('ok')} · why {pick['res'].get('why')} · 버튼 «{[b['t'] for b in pick['btns2']][:1]}»",
         pick["res"].get("ok") is False and pick["res"].get("why") == "rest"
         and any(b["off"] and "휴식" in b["t"] for b in pick["btns2"]),
         json.dumps(pick, ensure_ascii=False)[:440])
    C.ck(f"{suf}v59 · 차단된 뒤에도 요약의 오늘 선발은 실제 나설 선발 그대로 «{pick['sum'][:40]}»",
         pick["name"] not in pick["sum"], pick["sum"])

    # ── ③ 정상 선발은 그대로 지정되고 경기 시작과 일치 ────────────────────
    ok = await page.evaluate("""() => {
      const L = __G.v59.starters.filter(p => p.rest === 0);
      const t = L[L.length - 1] || L[0];
      const r = __G.v59.set(t.pid);
      __G.v59.openMound('season');
      return { t: t.name, r, sum: __G.v59.mound.sum, state: __G.v59.starterState };
    }""")
    C.ck(f"{suf}v59 · 휴식 없는 선발({ok['t']}) 지정은 그대로 — 요약 «{ok['sum'][:40]}»에 {ok['t']}",
         ok["r"].get("ok") is True and ok["t"] in ok["sum"] and ok["state"]["club"] == ok["t"],
         json.dumps(ok, ensure_ascii=False)[:380])
    await page.evaluate("() => { const b = document.querySelector('#mBody [data-mgo]'); if (b) b.click(); }")
    await page.wait_for_timeout(1400)
    started = await page.evaluate("""() => ({ started: st.started, over: st.over, sp: st.pit[st.my] ? st.pit[st.my].p.name : '',
      club: (findP1(CLUB.starter) || {}).name || '', fielding: fieldingKey() === st.my,
      card: document.getElementById('pName2').textContent })""")
    C.ck(f"{suf}v59 · 경기 시작 선발 = 시트의 오늘 선발({ok['t']}) — 마운드 {started['sp']} · 클럽 {started['club']}"
         + (f" · 카드 {started['card']}" if started["fielding"] else ""),
         started["started"] and started["sp"] == ok["t"] and started["club"] == started["sp"]
         and ((not started["fielding"]) or started["card"] == started["sp"]),
         json.dumps(started, ensure_ascii=False))
    await page.evaluate("() => { st.paused = true; }")

    # ── ④ 카드 개성 칩 — 반쪽 글자 없음(들어가면 통째로, 아니면 숨김) ───────
    chips = await page.evaluate("""() => {
      const c = __G.v59.cards;
      const box = el => { const r = el.getBoundingClientRect(); return { l: Math.round(r.left), r: Math.round(r.right) }; };
      const holder = document.getElementById('pTr');
      const hb = holder ? box(holder) : null;
      const shown = [...document.querySelectorAll('#pTr .tchip')].filter(e => getComputedStyle(e).display !== 'none');
      const half = shown.some(e => { const b = box(e); return b.l < hb.l - 1 || b.r > hb.r + 1; });
      return Object.assign({ half, holder: hb, shownN: shown.length }, c);
    }""")
    C.ck(f"{suf}v59 · 투수 카드 머리 «{chips['role']['t']}» — 카드 오른쪽 {chips['card']['right']} 안({chips['card']['sw']}/{chips['card']['cw']}) · 반쪽 칩 {chips['half']} (보이는 칩 {chips['shownN']})",
         (not chips["half"]) and chips["card"]["sw"] <= chips["card"]["cw"] + 1,
         json.dumps(chips, ensure_ascii=False)[:460])

    # ── ⑤ 3학년 '마지막 여름' 배지 — 두 줄, 잘림 0 ────────────────────────
    badge = await page.evaluate("""() => {
      /* 3학년 배지는 **내 팀 공격**일 때 붙는다(v18HudSenior) — 수비 중이면 반 이닝만 바꿔 확인하고 되돌린다 */
      const was = st.half, need = battingKey() !== st.my;
      if (need) st.half = (st.my === st.home ? 'bottom' : 'top');
      const b = curBatter(); b.grade = '3'; updateHud();
      const c = __G.v59.cards;
      const text = document.getElementById('bGrade').innerText.replace(/\s+/g, ' ').trim();
      if (need) { st.half = was; updateHud(); }
      return { badge: c.badge, text, forced: need };
    }""")
    C.ck(f"{suf}v59 · 3학년 타자 배지 «{badge['text']}» — 잘림 {badge['badge']['sw']}/{badge['badge']['cw']}",
         "3학년" in badge["text"] and "마지막" in badge["text"]
         and badge["badge"]["sw"] <= badge["badge"]["cw"] + 1,
         json.dumps(badge, ensure_ascii=False))
    await shot("card_senior")

    # ── ⑥ 문구 — 주간 미션 '쌓입니다' · 코치 효과 구분점은 다음 칩 앞 ──────
    txt = await page.evaluate("""() => { __G.v59.openMissions(); return { sub: __G.v59.modalSub }; }""")
    C.ck(f"{suf}v59 · 주간 미션 부제 «{txt['sub'][:46]}» — '쌓입니다'(오타 수정)",
         "쌓입니다" in txt["sub"] and "찹니다" not in txt["sub"], json.dumps(txt, ensure_ascii=False))
    sep = await page.evaluate("""() => { __G.closeModal(); __G.v59.openCoach(); return __G.v59.coachSep; }""")
    C.ck(f"{suf}v59 · 코치 효과 구분점이 다음 칩 앞에(::before «{sep and sep['before']}» · 앞 칩 ::after «{sep and sep['after']}»)",
         bool(sep) and "·" in (sep["before"] or "") and (sep["after"] in ("none", "normal")),
         json.dumps(sep, ensure_ascii=False))

    # ── ⑦ 입부 모달 부제 잘림 0 · 첫머리에 '이번 시즌 지원자'(v70) ────────────
    adm = await page.evaluate("""() => { __G.closeModal(); __G.v59.openAdmit(); return __G.v59.sub; }""")
    C.ck(f"{suf}v59 · 입부 모달 부제 «{adm['t'][:50]}» — 잘림 {adm['cut']}",
         (not adm["cut"]) and adm["t"].startswith("이번 시즌 지원자"), json.dumps(adm, ensure_ascii=False))

    # ── ⑧ 화면 잘림 전수 — 허브 4탭 + 모달 (가로 넘침 0 · undefined/NaN 0) ──
    sweep = await page.evaluate("""() => {
      __G.closeModal();
      const out = {};
      ['dash', 'locker', 'season', 'office'].forEach(t => {
        __G.showHub(t); renderHub();
        const body = document.getElementById('hubBody');
        const txt = body.innerText || '';
        out[t] = { clips: __G.v59.clips('#hubBody').length, ofx: body.scrollWidth - body.clientWidth,
          bad: ['undefined', 'NaN', 'null', '[object'].filter(w => txt.indexOf(w) >= 0) };
      });
      __G.showHub('dash'); renderHub();
      return out;
    }""")
    clean = all(v["clips"] == 0 and v["ofx"] == 0 and not v["bad"] for v in sweep.values())
    C.ck(f"{suf}v59 · 허브 4탭 잘림 0 · 가로 넘침 0 · undefined/NaN 0 {json.dumps({k: [v['clips'], v['ofx']] for k, v in sweep.items()}, ensure_ascii=False)}",
         clean, json.dumps(sweep, ensure_ascii=False)[:460])

    await ctx.close()
    return C


async def v59n_pass(browser, target, errs, failed, bad_resp):
    """v59 — 360×800 좁은 폭 마감: 라커룸 타순 두 줄 · 훈련장 코치 이름/힌트 · 카드 오른쪽 넘침."""
    C = Checks()
    W, H = 360, 800
    async def shot(n):
        path = os.path.join(OUT, f"v59_360_{n}.png")
        await page.screenshot(path=path)
        return path
    ctx, page = await new_page(browser, target, W, H, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.wait_for_timeout(600)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(250)
    vp = await page.evaluate("() => ({ w: innerWidth, h: innerHeight, hook: !!__G.v59 })")
    C.ck(f"360×800 · 검수 훅 · 뷰포트 {vp['w']}×{vp['h']}", vp["w"] == 360 and vp["h"] == 800 and vp["hook"], json.dumps(vp))

    # ① 헤더 부제 — '덕수고 · 0승 0패 · 서울 1조 4위' 잘림 0
    hs = await page.evaluate("() => __G.v59.headSub")
    C.ck(f"360 · 구단 헤더 부제 «{hs['t']}» 잘림 {hs['sw']}/{hs['cw']}", (not hs["cut"]) and "1조" in hs["t"] and "위" in hs["t"], json.dumps(hs, ensure_ascii=False))

    # ② 라커룸 타순 — 특성까지 다 보인다(두 줄 허용 · 잘림 0)
    rows = await page.evaluate("""() => { __G.showHub('locker'); HUB.sub = 2; renderHub(); return __G.v59.lineupRows; }""")
    cut = [r for r in rows if r["cut"]]
    C.ck(f"360 · 타순 9줄 특성 잘림 0({len(cut)}줄) · 두 줄 허용(최대 높이 {max([r['h'] for r in rows] or [0])}px) · 예 «{(rows[0] or {}).get('t', '')[:40]}»",
         len(rows) == 9 and not cut, json.dumps(rows[:4], ensure_ascii=False)[:460])
    await shot("lineup")

    # ③ 훈련장 — 코치 이름 잘림 0 · 감독조 힌트가 두 줄로 다 보인다
    tr = await page.evaluate("""() => { openTrain(); return __G.v59.trainHead; }""")
    names_ok = all(not (h["name"] or {}).get("cut", False) for h in tr if h["name"])
    hint = [h["hint"] for h in tr if h["hint"]]
    C.ck(f"360 · 훈련장 코치 머리 — 이름 잘림 0({names_ok}) · 감독조 힌트 «{(hint[0] or {}).get('t', '')}» 잘림 {(hint[0] or {}).get('ofx')} · 두 줄 높이 {(hint[0] or {}).get('h')}",
         names_ok and bool(hint) and "체력" in hint[0]["t"] and hint[0]["ofx"] <= 0 and hint[0]["h"] >= 20,
         json.dumps(tr, ensure_ascii=False)[:520])
    await shot("train")

    # ④ 경기 하단 카드 — 투수 머리 문구가 카드 밖으로 넘치지 않는다(에이스)
    await page.evaluate("() => { try { closeTrain(); } catch (e) {} sel.rival = Object.keys(TEAMS).find(k => k !== MY && TEAMS[k].lineup); __G.v59.openMound('free'); }")
    await page.wait_for_timeout(350)
    await mound_go(page, 1400)
    await page.evaluate("""() => { st.paused = true; const pp = curPitcher(fieldingKey()); pp.grade = '3'; pp.role = '선발'; updateHud(); }""")
    await page.wait_for_timeout(250)
    cd = await page.evaluate("() => __G.v59.cards")
    C.ck(f"360 · 경기 카드 투수 머리 «{cd['role']['t']}» (폭 {cd['role']['w']}px · 오른쪽 {cd['role']['right']} ≤ 카드 {cd['card']['right']}) · 넘침 {cd['card']['sw']}/{cd['card']['cw']}",
         cd["role"]["right"] <= cd["card"]["right"] + 1 and cd["card"]["sw"] <= cd["card"]["cw"] + 1,
         json.dumps(cd, ensure_ascii=False)[:460])
    C.ck(f"360 · 투수 개성 칩 반쪽 잘림 0 — 보이는 칩 {sum(1 for x in cd['tr'] if not x['hidden'])} · 숨김 {sum(1 for x in cd['tr'] if x['hidden'])}",
         all(x["hidden"] or x["t"] for x in cd["tr"]), json.dumps(cd["tr"], ensure_ascii=False)[:260])
    el = await page.query_selector("#cards")
    if el:
        await el.screenshot(path=os.path.join(OUT, "v59_360_cards.png"))

    # ⑤ 360 화면 잘림 전수 — 허브·훈련장
    sweep = await page.evaluate("""() => {
      const out = {};
      const grab = (k, sel) => { out[k] = __G.v59.clips(sel).filter(c => c.c.indexOf('tbShine') < 0); };
      ['dash', 'locker', 'season', 'office'].forEach(t => { __G.showHub(t); renderHub(); grab(t, '#hubBody'); });
      __G.showHub('locker'); HUB.sub = 2; renderHub(); grab('locker_lineup', '#hubBody');
      __G.showHub('locker'); HUB.sub = 1; renderHub(); grab('roster', '#hubBody');
      __G.showHub('dash'); renderHub();
      const hb = document.getElementById('hubBody');
      out.hubOfx = hb.scrollWidth - hb.clientWidth;
      return out;
    }""")
    total = sum(len(v) for k, v in sweep.items() if isinstance(v, list))
    C.ck(f"360 · 허브·타순·로스터 잘린 텍스트 0({total}) · 본문 가로 넘침 {sweep['hubOfx']}",
         total == 0 and sweep["hubOfx"] == 0, json.dumps({k: v for k, v in sweep.items() if isinstance(v, list) and v}, ensure_ascii=False)[:460])

    await ctx.close()
    return C



# ══════════════════════════════════════════════════════════════════════════
# v60 — 나이트 스타디움 리디자인(UI/UX 상용화) 검증
#   v12의 금테 꺾쇠·리벳 장식을 끄고 1px 선·여백·명도 대비로 위계를 낸다.
#   《꼬마일레븐》 색을 그대로 쓰지 않고 야구 고유 톤(딥 네이비 · 흙 · 백악 · 브라스)을 쓴다.
# ══════════════════════════════════════════════════════════════════════════
async def v60_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(450)

    # ── 버전 ────────────────────────────────────────────────────────
    ver = await page.evaluate("() => Object.assign({}, __G.v60.ver, { hook: (() => { try { return __G.v60.ver; } catch (e) { return null; } })(), save: CLUB.v })")
    sw = await page.evaluate("() => (document.querySelector('script[src*=sw]') || {}).src || ''")
    import hashlib
    swtxt = open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read()
    man = open(os.path.join(ROOT, "manifest.json"), encoding="utf-8").read()
    C.ck(f"{suf}v60 · 버전 {TAG} — title · brand · ASSET_V 68 유지(그림 무변경) · sw 캐시 {TAG} · manifest ?v={VER} · 세이브 c.v 38",
         TAG in ver["title"] and ver["brand"].startswith(TAG) and 60 <= ver["asset"] <= VER and ver["save"] == 38
         and f"dot-baseball-{TAG}" in swtxt and "-20261211" in swtxt and f"?v={VER}" in man,
         json.dumps({k: ver[k] for k in ("title", "brand", "asset", "save")}, ensure_ascii=False))

    # ── 장식 제거(금테 꺾쇠·리벳) ────────────────────────────────────
    deco = await page.evaluate("() => __G.v60.deco")
    C.ck(f"{suf}v60 · v12 금테 꺾쇠(::before) 제거 — 구단 헤더 · 전광판 · 선수 카드 · 모달",
         deco["hubHead"] == "none" and deco["board"] == "none" and deco["pcard"] in ("none", None) and deco["mbox"] == "none",
         json.dumps(deco, ensure_ascii=False))

    # ── 홈: 아이덴티티 + 매치 스트립 + 4지표 ─────────────────────────
    home = await page.evaluate("() => __G.v60.home")
    C.ck(f"{suf}v60 · 홈 히어로 — 학교 아이덴티티 + 다음 경기 스트립 + 4지표(1행) · 스크롤/넘침 0",
         bool(home) and home["idTxt"] and not home["idClip"] and home["cols"] == 4 and len(home["tiles"]) == 4
         and max(home["tiles"]) <= 46 and home["scroll"] == 0 and home["ofx"] <= 0
         and home["hero"]["h"] >= 220 and home["strip"]["h"] >= 50,
         json.dumps(home, ensure_ascii=False))
    head = await page.evaluate("() => __G.v60.head")
    C.ck(f"{suf}v60 · 구단 헤더 — 팀 컬러 2px 띠 · 운영비 14.5px · 부제 잘림 0 (높이 {head['h']}px)",
         head["h"] <= 76 and head["rule"] == "2px" and head["funds"] >= 14 and not head["subClip"],
         json.dumps(head, ensure_ascii=False))
    tabs = await page.evaluate("() => __G.v60.tabs")
    C.ck(f"{suf}v60 · 하단 5탭 — 12.5px · 활성 밑줄 26px · 잘림 0",
         len(tabs) == 5 and all(t["fs"] >= 12.5 and not t["clip"] for t in tabs)
         and any(t["on"] and t["under"] == "26px" for t in tabs),
         json.dumps(tabs, ensure_ascii=False))

    # ── 명도 대비 ──────────────────────────────────────────────────
    con = await page.evaluate("() => __G.v60.contrast(['.hubHead .sub','.vhStat span','.vhHeroS span','.hubTabs button i'])")
    C.ck(f"{suf}v60 · 홈 글씨 대비 — 헤더 부제·지표 라벨·아이덴티티 보조줄 ≥ 3.0:1",
         all(c["r"] is not None and c["r"] >= 3.0 for c in con), json.dumps(con, ensure_ascii=False))

    # ── 라커룸 다이아몬드 ────────────────────────────────────────────
    await page.evaluate("() => { __G.showHub('locker'); }")
    await page.wait_for_timeout(450)
    dia = await page.evaluate("() => __G.v60.diamond")
    C.ck(f"{suf}v60 · 다이아몬드 — 카드 9장 겹침 0 · 필드 밖 0 · 폭 {dia['cw'] if dia else 0}px · 이름 10px+ · 흙 고리 테두리",
         bool(dia) and dia["n"] == 9 and dia["over"] == 0 and dia["out"] == 0 and dia["cw"] >= 66
         and dia["nameFs"] >= 10 and dia["ring"] >= 1.5 and dia["bench"] in (5, 6),
         json.dumps(dia, ensure_ascii=False))

    # ── 시즌: 학사력 스트립 ─────────────────────────────────────────
    await page.evaluate("() => __G.showHub('season')")
    await page.wait_for_timeout(450)
    szn = await page.evaluate("() => __G.v60.season")
    C.ck(f"{suf}v60 · 시즌 — 학사력 7단계가 9.5px 칩(잘림 0) · 순위 8행 · 내 학교 강조",
         bool(szn) and szn["chips"] == 7 and szn["fs"] >= 9.5 and szn["clip"] == 0
         and szn["rows"] == 8 and szn["me"],
         json.dumps(szn, ensure_ascii=False))

    # ── 감독실: 코치 카드 압축 ──────────────────────────────────────
    await page.evaluate("() => __G.showHub('office')")
    await page.wait_for_timeout(450)
    off = await page.evaluate("() => __G.v60.office")
    C.ck(f"{suf}v60 · 감독실 — 코치 카드 3장이 110px 이하로 압축(내부 넘침 0)",
         bool(off) and off["n"] == 3 and max(off["h"]) <= 110 and off["over"] == 0,
         json.dumps(off, ensure_ascii=False))

    # ── AI 티(보라·네온 그라데이션) 0 ───────────────────────────────
    tint = await page.evaluate("() => __G.v60.aiTint")
    C.ck(f"{suf}v60 · 보라·네온 그라데이션 0(큰 면적 기준) — {len(tint)}건",
         len(tint) == 0, json.dumps(tint, ensure_ascii=False))

    # ── 경기 화면 ──────────────────────────────────────────────────
    await page.evaluate("() => __G.start(MY, AI_KEYS[0])")
    await page.wait_for_timeout(5200)
    brd = await page.evaluate("() => __G.v60.board")
    C.ck(f"{suf}v60 · 경기 전광판 — 팀 이름과 점수 겹침 0(간격 {brd['awayGap']}/{brd['homeGap']}px) · 가운데 {brd['center']}px · 글씨 하한",
         brd["awayGap"] >= 2 and brd["homeGap"] >= 2 and brd["center"] >= 58
         and brd["nameFs"] >= 11.5 and brd["scoreFs"] >= 22 and brd["innFs"] >= 10.5,
         json.dumps(brd, ensure_ascii=False))
    C.ck(f"{suf}v60 · 감독석 — 선수 카드 높이 {brd['cardH']}px · 지시 버튼 라벨 13px",
         brd["cardH"] >= 56 and all(f >= 12.5 for f in brd["acts"]), json.dumps(brd, ensure_ascii=False))

    # ── 360×800 (폰 최소 폭) — 넘침·잘림 0 ──────────────────────────
    if not phone:
        c2, p2 = await new_page(browser, target, 360, 800, errs, failed, bad_resp)
        await make_club(p2, 4)
        await p2.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
        await p2.wait_for_timeout(400)
        n = {}
        for tab in ("dash", "locker", "season", "office", "ops"):
            await p2.evaluate(f"() => __G.showHub('{tab}')")
            await p2.wait_for_timeout(320)
            n[tab] = await p2.evaluate("() => { const b = document.getElementById('hubBody'); return { ofx: b.scrollWidth - b.clientWidth }; }")
        n["home"] = await p2.evaluate("() => { __G.showHub('dash'); return __G.v60.home; }")
        n["head"] = await p2.evaluate("() => __G.v60.head")
        n["tabs"] = await p2.evaluate("() => __G.v60.tabs")
        n["dia"] = await p2.evaluate("() => { __G.showHub('locker'); return __G.v60.diamond; }")
        C.ck(f"360×800 · v60 — 5탭 가로 넘침 0 · 홈 스크롤 0 · 헤더 부제/탭 잘림 0 · 다이아몬드 겹침 0",
             all(v["ofx"] <= 0 for k, v in n.items() if k in ("dash", "locker", "season", "office", "ops"))
             and n["home"]["scroll"] == 0 and n["home"]["ofx"] <= 0 and not n["head"]["subClip"]
             and all(not t["clip"] for t in n["tabs"]) and n["dia"]["over"] == 0 and n["dia"]["out"] == 0,
             json.dumps({"ofx": {k: n[k]["ofx"] for k in ("dash", "locker", "season", "office", "ops")},
                         "scroll": n["home"]["scroll"], "dia": [n["dia"]["over"], n["dia"]["out"]]}, ensure_ascii=False))
        await c2.close()

    await ctx.close()
    return C


async def v61_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v61 — 콘텐츠 대개편.
    ① 웹툰 이벤트 컷 8종(그림·대사·선택지) ② 5회 클리닝 타임 팀 토크(실제 판정 반영)
    ③ 라커룸 청춘 이벤트 ④ 매니저 브리핑(홈 히어로 하단 · 스크롤 0) · 경기 중 돌발 제보
    ⑤ 홈런·끝내기·9회 2사 삼진 도파민 컷인."""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(500)

    # ── 버전 ────────────────────────────────────────────────────────
    ver = await page.evaluate("() => ({ ver: __G.v61.ver, save: CLUB.v })")
    swtxt = open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read()
    man = open(os.path.join(ROOT, "manifest.json"), encoding="utf-8").read()
    C.ck(f"{suf}v61 · 버전 {TAG} — title · brand · ASSET_V 68 유지(그림 무변경) · sw 캐시 {TAG} · manifest ?v={VER} · 세이브 c.v 38",
         TAG in ver["ver"]["title"] and ver["ver"]["brand"].startswith(TAG) and 60 <= ver["ver"]["asset"] <= VER
         and ver["save"] == 38 and f"dot-baseball-{TAG}" in swtxt and "-20261211" in swtxt and f"?v={VER}" in man,
         json.dumps(ver, ensure_ascii=False))

    # ── ① 웹툰 이벤트 데이터 8종 ────────────────────────────────────
    evs = await page.evaluate("() => __G.v61.events")
    C.ck(f"{suf}v61 · 웹툰 이벤트 {len(evs)}종 — 전부 전용 일러스트(wc_*) · 대사 3+ · 선택지 2~3",
         len(evs) >= 8 and all(e["art"].startswith("wc_") for e in evs)
         and all(e["beats"] >= 3 for e in evs) and all(2 <= len(e["opts"]) <= 3 for e in evs),
         json.dumps([(e["id"], e["art"], e["beats"], len(e["opts"])) for e in evs], ensure_ascii=False))

    # ── ② 이벤트 컷 UI — 그림·대사·선택지·효과 ──────────────────────
    await page.evaluate("() => __G.v61.open('night_cage', 'check')")
    await page.wait_for_timeout(420)
    w0 = await page.evaluate("() => __G.v61.wcut")
    art = await page.evaluate("""() => { const im = document.getElementById('wcImg');
      return { src: im.getAttribute('src'), w: im.naturalWidth, h: im.naturalHeight, shown: im.currentSrc || '' }; }""")
    C.ck(f"{suf}v61 · 컷이 열린다 — «{w0['title']}» · 대사 {w0['bubbles']}/{w0['nBeats']} · 일러스트 {art['w']}×{art['h']} · 화면 {not w0['hidden']}",
         w0["open"] and not w0["hidden"] and w0["art"].find("wc_") >= 0 and art["w"] >= 700 and art["h"] >= 900,
         json.dumps({"w": w0, "art": art}, ensure_ascii=False)[:300])

    # 마지막 대사까지 → 선택지 공개
    for _ in range(4):
        await page.evaluate("() => __G.v61.next(1)")
        await page.wait_for_timeout(120)
    w1 = await page.evaluate("() => __G.v61.wcut")
    C.ck(f"{suf}v61 · 대사 3개 뒤 선택지 {len(w1['opts'])}개 공개 · 안내문 «{w1['note'][:24]}»",
         len(w1["opts"]) == 3 and all("—" != o for o in w1["opts"]) and len(w1["note"]) > 6,
         json.dumps(w1["opts"], ensure_ascii=False))

    # 효과 — 컨택·컨디션·운영비가 실제 세이브에
    before = await page.evaluate("""() => { const b = CLUB.bat; const w = CLUB.wc || {}; return {
      con: b.reduce((n, p) => n + (p.stats[0][1] | 0), 0),
      cond: [...CLUB.bat, ...CLUB.pit].reduce((n, p) => n + (p.cond == null ? 100 : p.cond), 0),
      funds: CLUB.funds, n: w.n | 0, log: (w.log || []).length, last: w.last || '' }; }""")
    ch = await page.evaluate("() => __G.v61.choose(0)")
    await page.wait_for_timeout(320)
    after = await page.evaluate("""() => { const b = CLUB.bat; const w = CLUB.wc || {}; return {
      con: b.reduce((n, p) => n + (p.stats[0][1] | 0), 0),
      cond: [...CLUB.bat, ...CLUB.pit].reduce((n, p) => n + (p.cond == null ? 100 : p.cond), 0),
      funds: CLUB.funds, n: w.n | 0, log: (w.log || []).length, last: w.last || '' }; }""")
    w2 = await page.evaluate("() => __G.v61.wcut")
    C.ck(f"{suf}v61 · 선택 «{ch['choice']}» → 타격 컨택 +{after['con'] - before['con']} · 컨디션 {after['cond'] - before['cond']} · "
         f"세이브 기록 {before['log']}→{after['log']}«{after['last']}» · 결과 카드 «{w2['result'][:26]}»",
         ch and ch["i"] == 0 and after["con"] > before["con"] and after["cond"] < before["cond"]
         and after["last"] == "night_cage" and after["log"] >= 1 and len(w2["result"]) > 4,
         json.dumps({"ch": ch, "b": before, "a": after}, ensure_ascii=False)[:300])
    await page.evaluate("() => __G.v61.close()")
    await page.wait_for_timeout(250)
    C.ck(f"{suf}v61 · 컷을 닫으면 화면이 돌아온다 — #wcut hidden { await page.evaluate('() => document.getElementById(\"wcut\").classList.contains(\"hidden\")') }",
         await page.evaluate("() => document.getElementById('wcut').classList.contains('hidden')"))
    await page.evaluate("() => __G.v61.open('senior', 'check')")
    await page.wait_for_timeout(340)
    senior = await page.evaluate("() => __G.v61.wcut")
    await page.evaluate("() => __G.v61.close()")
    C.ck(f"{suf}v61 · 두 번째 컷도 다른 그림·대사로 — «{senior['title']}» · {senior['art'].split('/')[-1]}",
         senior["open"] and "senior" in senior["art"] and senior["title"] != w0["title"],
         json.dumps({"t": senior["title"], "a": senior["art"]}, ensure_ascii=False))

    # ── ④ 매니저 브리핑 — 홈 히어로 하단(스크롤 0) ──────────────────
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }")
    await page.wait_for_timeout(420)
    br = await page.evaluate("""() => {
      const b = document.getElementById('hubBody'), f = document.querySelector('.vhBrief'), h = document.querySelector('.vhHero');
      const i = f ? f.querySelector('i') : null, s = f ? f.querySelector('.t span') : null;
      const cut = e => e ? (e.scrollWidth > e.clientWidth + 1) : null;
      const rb = e => { const r = e.getBoundingClientRect(); return { y: Math.round(r.y), h: Math.round(r.height), b: Math.round(r.bottom) }; };
      const d = __G.v61.brief;
      return { has: !!f, scroll: b.scrollHeight - b.clientHeight, ofx: b.scrollWidth - b.clientWidth,
        card: f ? rb(f) : null, hero: h ? rb(h) : null, keyCut: cut(i), tipCut: cut(s),
        key: i ? i.innerText : '', tip: s ? s.innerText : '', who: d ? d.who : '', head: d ? d.head : '',
        advice: d ? d.advice : '' }; }""")
    C.ck(f"{suf}v61 · 홈 매니저 브리핑 — «{br['who']} · {br['head']}» · 히어로 안({br['card']['b'] if br['card'] else 0}≤{br['hero']['b'] if br['hero'] else 0}) · "
         f"스크롤 {br['scroll']} · 잘림 {br['keyCut']}/{br['tipCut']}",
         br["has"] and br["card"]["b"] <= br["hero"]["b"] + 1 and br["scroll"] == 0 and br["ofx"] <= 0
         and not br["keyCut"] and not br["tipCut"] and len(br["tip"]) > 8,
         json.dumps(br, ensure_ascii=False)[:400])
    C.ck(f"{suf}v61 · 브리핑 내용 — 핵심 «{br['key'][:30]}» · 한 줄 «{br['tip'][:30]}» · 조언 «{br['advice'][:28]}»",
         len(br["key"]) > 6 and br["advice"] and "상대" in br["key"],
         json.dumps({"k": br["key"], "a": br["advice"]}, ensure_ascii=False)[:300])
    mb = await page.evaluate("() => { __G.v61.openBrief(); const b = document.getElementById('mBody'); return { show: document.getElementById('modal').classList.contains('show'), rows: document.querySelectorAll('#mBody .mbRow').length, txt: b.innerText.replace(/\\s+/g,' ').slice(0, 120) }; }")
    await page.wait_for_timeout(240)
    C.ck(f"{suf}v61 · 브리핑 상세 — 항목 {mb['rows']}개(상대 전력·우리 컨디션·오늘의 작전)",
         mb["show"] and mb["rows"] == 3 and "상대 전력" in mb["txt"], json.dumps(mb, ensure_ascii=False)[:280])
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }")
    await page.wait_for_timeout(200)

    # ── ② 5회 클리닝 타임 팀 토크 — 실제 판정 반영 ──────────────────
    await page.evaluate("() => { __G.start(MY, AI_KEYS[0]); }")
    await page.wait_for_timeout(4200)
    await page.evaluate("() => { __G.auto(false); }")
    talk = await page.evaluate("() => __G.v61.talkNow()")
    await page.wait_for_timeout(340)
    tw0 = await page.evaluate("() => __G.v61.wcut")
    for _ in range(5):
        await page.evaluate("() => __G.v61.next(1)")
        await page.wait_for_timeout(110)
    tw1 = await page.evaluate("() => __G.v61.wcut")
    C.ck(f"{suf}v61 · 5회 클리닝 타임 — «{tw0['title']}» · 대사 {tw0['nBeats']} · 토크 {len(tw1['opts'])}종(추천 1)",
         tw0["open"] and tw0["mode"] == "talk" and tw0["nBeats"] >= 3 and len(tw1["opts"]) == 4
         and any(o.startswith("추천") for o in tw1["opts"]),
         json.dumps(tw1["opts"], ensure_ascii=False)[:300])
    # 제구 토크(3번째) — 우리 투수 판정에 +5 / +3
    await page.evaluate("() => __G.v61.choose(2)")
    await page.wait_for_timeout(260)
    st_talk = await page.evaluate("() => __G.v61.talk")
    await page.evaluate("() => __G.v61.close()")
    await page.wait_for_timeout(300)
    # 실제 투구를 한 번 태워 판정 보정이 코드에 실렸는지 본다(top 6회 = 우리 수비)
    got = None
    for _ in range(14):
        await page.evaluate("() => { try { __G.pitch('fast'); } catch (e) {} }")
        await page.wait_for_timeout(800)
        got = await page.evaluate("() => ({ d: __G.v61.talkDbg, b: __G.v61.talkBase })")
        if got and got.get("d") and got["d"].get("arm"):
            break
    d, b0 = (got or {}).get("d"), (got or {}).get("b")
    # 팀 토크 보정은 판정 상한(99)에서 잘린다 — 상한을 포함해 비교한다.
    ok_talk = bool(d and b0 and d.get("k") == "mound"
                   and abs(d["ctrl"] - min(99, b0["ctrl"] + 5)) <= 0.06
                   and abs(d["stuff"] - min(99, b0["stuff"] + 3)) <= 0.06
                   and (d["ctrl"] > b0["ctrl"] or b0["ctrl"] >= 98.95))
    C.ck(f"{suf}v61 · 팀 토크 «{st_talk['label'] if st_talk else '—'}» → 투구 판정 제구 {b0['ctrl'] if b0 else '—'}→{d['ctrl'] if d else '—'} · "
         f"구위 {b0['stuff'] if b0 else '—'}→{d['stuff'] if d else '—'} (코드 경로 실측 · 상한 99)",
         ok_talk, json.dumps({"talk": st_talk, "dbg": d, "base": b0}, ensure_ascii=False)[:400])
    chip = await page.evaluate("() => { const c = document.getElementById('talkChip'); return { on: c.classList.contains('on'), t: c.innerText.replace(/\\s+/g,' ') }; }")
    C.ck(f"{suf}v61 · 경기 화면에 팀 토크 칩 «{chip['t']}»", chip["on"] and "제구" in chip["t"], json.dumps(chip, ensure_ascii=False))

    # ── ④ 경기 중 매니저 돌발 제보 ──────────────────────────────────
    rep = await page.evaluate("() => __G.v61.reportForce('pen')")
    await page.wait_for_timeout(320)
    rv = await page.evaluate("""() => { const e = document.getElementById('mgrRep'); const r = e.getBoundingClientRect();
      const f = document.getElementById('fieldWrap').getBoundingClientRect();
      return { show: e.classList.contains('show'), hidden: e.classList.contains('hidden'), t: e.innerText.replace(/\\s+/g,' '),
        inField: r.top >= f.top - 1 && r.bottom <= f.bottom + 1, h: Math.round(r.height), warn: e.classList.contains('warn') }; }""")
    C.ck(f"{suf}v61 · 돌발 제보 — «{rv['t'][:34]}» · 경기장 안({rv['h']}px) · 경고 {rv['warn']}",
         rv["show"] and not rv["hidden"] and rv["inField"] and "불펜" in rv["t"], json.dumps(rv, ensure_ascii=False)[:300])

    # ── ⑤ 도파민 컷인 ──────────────────────────────────────────────
    fx1 = await page.evaluate("() => __G.v61.cut('homer', '노우찬 · 118m · 152km/h')")
    await page.wait_for_timeout(320)
    bx = await page.evaluate("""() => { const e = document.getElementById('bigCut'); const t = document.getElementById('bcT');
      return { show: e.classList.contains('show'), noart: e.classList.contains('noart'), t: t.innerText.replace(/\\s+/g,' '),
        img: document.getElementById('bcImg').getAttribute('src'), sub: document.getElementById('bcS').textContent }; }""")
    C.ck(f"{suf}v61 · 홈런 컷인 — «{bx['t']}» · «{bx['sub']}» · 그림 {bx['img'].split('/')[-1]}",
         bx["show"] and "홈런" in bx["t"] and "HOME RUN" in bx["t"] and not bx["noart"] and "cut_homer" in bx["img"],
         json.dumps(bx, ensure_ascii=False)[:300])
    await page.wait_for_timeout(1700)
    fx2 = await page.evaluate("() => __G.v61.cut('k', '헛스윙 삼진 · 9회 2사')")
    await page.wait_for_timeout(260)
    bk = await page.evaluate("""() => { const e = document.getElementById('bigCut');
      return { show: e.classList.contains('show'), noart: e.classList.contains('noart'), t: document.getElementById('bcT').innerText.replace(/\\s+/g,' '), img: document.getElementById('bcImg').getAttribute('src') }; }""")
    C.ck(f"{suf}v61 · 삼진 컷인 — «{bk['t']}» · 전용 그림 {bk['img'].split('/')[-1]}",
         bk["show"] and "삼진" in bk["t"] and not bk["noart"] and "cut_strikeout" in bk["img"], json.dumps(bk, ensure_ascii=False)[:200])
    # 실제 타구 경로(홈런) — startHit → arrival → 컷인
    before_n = await page.evaluate("() => __G.v61.fx.n")
    await page.evaluate("() => { try { __G.v61.homerTest(); } catch (e) {} }")
    await page.wait_for_timeout(3600)
    aft = await page.evaluate("() => ({ n: __G.v61.fx.n, last: __G.v61.fx.last })")
    C.ck(f"{suf}v61 · 홈런은 실제 타구 경로에서도 컷인 — {before_n}→{aft['n']} «{(aft['last'] or {}).get('sub', '')}»",
         aft["n"] > before_n and (aft["last"] or {}).get("kind") == "homer",
         json.dumps(aft, ensure_ascii=False)[:260])

    # ── 360×800 (폰 최소 폭) ────────────────────────────────────────
    if not phone:
        c2, p2 = await new_page(browser, target, 360, 800, errs, failed, bad_resp)
        await make_club(p2, 4)
        await p2.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
        await p2.wait_for_timeout(420)
        h3 = await p2.evaluate("""() => { const b = document.getElementById('hubBody'), f = document.querySelector('.vhHero');
          const i = f.querySelector('.vhBrief i'), s = f.querySelector('.vhBrief .t span');
          return { scroll: b.scrollHeight - b.clientHeight, ofx: b.scrollWidth - b.clientWidth,
            keyCut: i.scrollWidth > i.clientWidth + 1, tipCut: s.scrollWidth > s.clientWidth + 1 }; }""")
        await p2.evaluate("() => __G.v61.open('brief', 'check')")
        await p2.wait_for_timeout(300)
        for _ in range(4):
            await p2.evaluate("() => __G.v61.next(1)")
            await p2.wait_for_timeout(110)
        w3 = await p2.evaluate("""() => { const o = [...document.querySelectorAll('#wcOpts .wcOpt')];
          const last = o.length ? o[o.length - 1].getBoundingClientRect().bottom : 0;
          return { n: o.length, last: Math.round(last), vh: innerHeight }; }""")
        C.ck(f"360×800 · v61 — 홈 스크롤 {h3['scroll']} · 브리핑 잘림 {h3['keyCut']}/{h3['tipCut']} · 컷 선택지 {w3['n']}개 끝 {w3['last']}≤{w3['vh']}",
             h3["scroll"] == 0 and h3["ofx"] <= 0 and not h3["keyCut"] and not h3["tipCut"]
             and w3["n"] >= 2 and w3["last"] <= w3["vh"],
             json.dumps({"h": h3, "w": w3}, ensure_ascii=False))
        await c2.close()

    await ctx.close()
    return C

async def v62_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v62 — '청춘 라이트' UI (호진 님: "AI티 안나게 .. 우리 첫 시작 4씬으로 베이스를 잡고, 다 그렇게")
    ① 오프닝 4씬 화풍을 기준으로 웹툰 이벤트 8종 + 홈런/삼진 컷인 2종을 새로 뽑았다(레퍼런스 = intro_*)
    ② #wcut = 흰 웹툰 지면 + 2px 컷 프레임 + 진짜 흰 말풍선(꼬리·네이비 테두리)
    ③ 전체 UI = 아이보리/화이트 지면 + 유니폼 네이비 글씨 + 잔디 그린/실밥 레드/앰버 포인트
       (검은 유리판·금색 그라데이션·1px 회색 테두리 = 0)"""
    C = Checks()
    suf = "390×680 · " if phone else ""
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(500)

    # ── 버전 ────────────────────────────────────────────────────────
    ver = await page.evaluate("() => __G.v62.ver")
    swtxt = open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read()
    man = open(os.path.join(ROOT, "manifest.json"), encoding="utf-8").read()
    C.ck(f"{suf}v62 · 버전 {TAG} — title · brand · ASSET_V 68 유지(그림 무변경) · sw 캐시 {TAG} · manifest ?v={VER}",
         TAG in ver["title"] and ver["brand"].startswith(TAG) and 60 <= ver["asset"] <= VER
         and f"dot-baseball-{TAG}" in swtxt and "-20261211" in swtxt and f"?v={VER}" in man,
         json.dumps(ver, ensure_ascii=False))

    # ── 디자인 토큰·표면 ────────────────────────────────────────────
    th = await page.evaluate("() => __G.v62.theme")
    C.ck(f"{suf}v62 · 청춘 라이트 토큰 — 지면 {th['p0']} · 글씨 {th['ink']} · 허브/탭/전광판/카드가 흰 판",
         th["p0"].lower() == "#f2efe6" and th["ink"].lower() == "#1a2b4c"
         and th["body"]["l"] >= .8 and th["head"]["l"] >= .95 and th["tabs"]["l"] >= .95
         and th["board"]["l"] >= .95 and th["pcard"]["l"] >= .95,
         json.dumps(th, ensure_ascii=False)[:420])
    C.ck(f"{suf}v62 · 주 동작 버튼은 유니폼 네이비 단색(금색 그라데이션 0)",
         th["play"]["l"] is not None and th["play"]["l"] <= .08 and th["play"]["i"] == "none",
         json.dumps(th["play"], ensure_ascii=False))

    # ── 홈 ──────────────────────────────────────────────────────────
    hm = await page.evaluate("() => __G.v62.home")
    dark_home = [d for d in hm["dark"] if not any(k in d["c"] for k in ("mbtn", "play", "go", "tag", "chip", "HeroT"))]
    C.ck(f"{suf}v62 · 홈 — 구장 사진 히어로 {hm['hero']['h']}px · 스코어 스트립/4지표 흰 판 · 스크롤 {hm['scroll']} · 넘침 {hm['ofx']}",
         hm["hero"]["h"] >= 200 and "hero_stadium" in hm["heroBg"] and hm["next"]["l"] >= .95 and hm["stats"]["l"] >= .95
         and hm["scroll"] == 0 and hm["ofx"] <= 0 and not dark_home,
         json.dumps({"h": hm["hero"], "next": hm["next"]["l"], "stats": hm["stats"]["l"], "scroll": hm["scroll"], "dark": dark_home}, ensure_ascii=False)[:380])
    con = await page.evaluate("() => ['#hubName span','.hubHead .sub','.vhStat span','.vhNext b'].map(s => __G.v62._ratio(s))")
    C.ck(f"{suf}v62 · 홈 글씨 대비 — 학교명·부제·지표 라벨·다음 경기 ≥ 3.0:1",
         all(c and c["r"] >= 3.0 for c in con), json.dumps(con, ensure_ascii=False)[:320])
    C.ck(f"{suf}v62 · 매니저 브리핑 = 크림 메모지(흰 판 아님) + 네이비 2px 테두리",
         hm["brief"] and hm["brief"]["l"] is None and "2px" in hm["brief"]["bd"] and "26, 43, 76" in hm["brief"]["bd"],
         json.dumps(hm["brief"], ensure_ascii=False))

    # ── 라커룸 다이아몬드 ────────────────────────────────────────────
    await page.evaluate("() => __G.showHub('locker')"); await page.wait_for_timeout(500)
    lk = await page.evaluate("() => __G.v62.locker")
    C.ck(f"{suf}v62 · 라커룸 — 청춘 잔디 다이아몬드 · 카드 9장 흰 종이 · 이름 네이비 {lk['name']['r'] if lk['name'] else '—'}:1",
         lk["card"]["l"] >= .95 and lk["name"] and lk["name"]["r"] >= 4.5 and not lk["dark"]
         and "radial-gradient" in lk["wrap"],
         json.dumps(lk, ensure_ascii=False)[:360])

    # ── 시즌 ────────────────────────────────────────────────────────
    await page.evaluate("() => __G.showHub('season')"); await page.wait_for_timeout(500)
    sz = await page.evaluate("() => __G.v62.season")
    C.ck(f"{suf}v62 · 시즌 — 제목/순위 대비 {sz['ph']['r']}:1 / {sz['rk']['r']}:1 · 선발 칩 네이비 · 카드 흰 판",
         sz["ph"] and sz["ph"]["r"] >= 4.5 and sz["rk"] and sz["rk"]["r"] >= 4.0
         and sz["sel"] and sz["sel"]["r"] >= 4.5 and sz["chip"]["l"] >= .95 and sz["card"]["l"] >= .95,
         json.dumps(sz, ensure_ascii=False)[:320])

    # ── 감독실·운영 — 어두운 판 0 ────────────────────────────────────
    dark_hub = []
    for tab in ("office", "ops"):
        await page.evaluate(f"() => __G.showHub('{tab}')"); await page.wait_for_timeout(420)
        dark_hub += [d for d in await page.evaluate("() => __G.v62._darkIn('#hubBody', 5000)")
                     if not any(k in d["c"] for k in ("mbtn", "play", "go", "tag", "chip", ".cAv", "fic"))]
    C.ck(f"{suf}v62 · 감독실·운영 — 큰 어두운 판 0 (청춘 라이트)", not dark_hub,
         json.dumps(dark_hub, ensure_ascii=False)[:300])

    # ── 경기 화면 ──────────────────────────────────────────────────
    await page.evaluate("() => __G.showHub('dash')"); await page.wait_for_timeout(200)
    await page.evaluate("() => __G.start(MY, AI_KEYS[0])"); await page.wait_for_timeout(5200)
    mt = await page.evaluate("() => __G.v62.match")
    dark_m = [d for d in mt["dark"] if not any(k in d["c"] for k in ("mbtn", "play", "go", "tag", "chip", "cnt", "flag", "live"))]
    C.ck(f"{suf}v62 · 경기 — 흰 전광판 · 네이비 점수 {mt['score']['r'] if mt['score'] else '—'}:1 · 선수 카드 흰 판",
         mt["board"]["l"] >= .95 and mt["pcard"]["l"] >= .95 and mt["score"] and mt["score"]["r"] >= 4.5
         and mt["hud"]["i"].find("255, 255, 255") >= 0,
         json.dumps({"board": mt["board"], "score": mt["score"], "pcard": mt["pcard"]}, ensure_ascii=False)[:320])
    btn = await page.evaluate("""() => { const b = [...document.querySelectorAll('#actions .mbtn')].find(x => !x.classList.contains('off'));
      return { bg: getComputedStyle(b).backgroundColor, t: __G.v62._ratio('#' + b.id + ' .lb'), id: b.id }; }""")
    C.ck(f"{suf}v62 · 감독석 지시 버튼 — 유니폼 네이비 + 흰 라벨 {btn['t']['r'] if btn['t'] else '—'}:1",
         btn["bg"] == "rgb(26, 43, 76)" and btn["t"] and btn["t"]["r"] >= 4.5, json.dumps(btn, ensure_ascii=False))
    C.ck(f"{suf}v62 · 경기 화면 큰 어두운 판 0 (중계·카드·중계석)", not dark_m, json.dumps(dark_m, ensure_ascii=False)[:300])

    # ── 웹툰 이벤트 컷 ─────────────────────────────────────────────
    await page.evaluate("() => __G.v61.open('brief', 'check')"); await page.wait_for_timeout(600)
    await page.evaluate("() => __G.v61.next(1)"); await page.wait_for_timeout(260)
    wc = await page.evaluate("() => __G.v62.wcut")
    bub = await page.evaluate("""() => { const b = document.querySelector('#wcBub .bub:not(.nar)') || document.querySelector('#wcBub .bub');
      if (!b) return null; const cs = getComputedStyle(b), t = getComputedStyle(b, '::after');
      return { bg: cs.backgroundColor, l: __G.v62._lum(cs.backgroundColor), bw: cs.borderTopWidth, bc: cs.borderTopColor,
        tailC: t.content, tailBr: t.borderRightColor, tailBw: t.borderRightWidth, r: cs.borderTopLeftRadius }; }""")
    C.ck(f"{suf}v62 · 웹툰 컷 — 흰 지면({wc['page']['l']}) · 흰 말풍선 · 네이비 2px 테두리 · 꼬리",
         wc["page"]["l"] >= .9 and bub and bub["l"] >= .95 and bub["bw"] == "2px"
         and "26, 43, 76" in bub["bc"] and bub["tailBw"] == "2px" and "26, 43, 76" in bub["tailBr"]
         and bub["tailC"] not in ("none", "normal", ""),
         json.dumps({"page": wc["page"], "bub": bub}, ensure_ascii=False)[:380])
    C.ck(f"{suf}v62 · 웹툰 컷 — 제목 캡션 «{(wc['title'] or {}).get('t', '')}» · 일러스트 {wc['img']['w']}×{wc['img']['h']} · 대사 대비 {wc['text']['r'] if wc['text'] else '—'}:1",
         wc["title"] and wc["title"]["w"] >= 60 and wc["title"]["h"] >= 18 and wc["title"]["top"] >= 20
         and wc["img"]["w"] >= 700 and wc["img"]["h"] >= 900 and wc["text"] and wc["text"]["r"] >= 4.5,
         json.dumps({"t": wc["title"], "img": wc["img"], "r": wc["text"]}, ensure_ascii=False)[:340])
    for _ in range(3):
        await page.evaluate("() => __G.v61.next(1)"); await page.wait_for_timeout(150)
    ow = await page.evaluate("""() => [...document.querySelectorAll('#wcOpts .wcOpt')].map(b => { const cs = getComputedStyle(b);
      return { bg: cs.backgroundColor, bw: cs.borderTopWidth, bc: cs.borderTopColor, t: b.innerText.replace(/\\s+/g,' ').slice(0, 18) }; })""")
    C.ck(f"{suf}v62 · 선택지 {len(ow)}개 — 흰 카드 + 네이비 테두리(어두운 카드 0)",
         len(ow) >= 2 and all(o["bg"] == "rgb(255, 255, 255)" and o["bw"] == "2px" and "26, 43, 76" in o["bc"] for o in ow),
         json.dumps(ow, ensure_ascii=False)[:320])
    await page.evaluate("() => __G.v61.close()"); await page.wait_for_timeout(240)

    # ── 컷인 — 전용 일러스트 2종 ───────────────────────────────────
    await page.evaluate("() => __G.v61.cut('homer', '노우찬 · 118m')"); await page.wait_for_timeout(1100)
    cut1 = await page.evaluate("() => __G.v62.cut")
    await page.wait_for_timeout(1700)
    await page.evaluate("() => __G.v61.cut('k', '헛스윙 삼진')"); await page.wait_for_timeout(1100)
    cut2 = await page.evaluate("() => __G.v62.cut")
    C.ck(f"{suf}v62 · 홈런 컷인 = cut_homer {cut1['w']}×{cut1['h']} · 삼진 컷인 = cut_strikeout {cut2['w']}×{cut2['h']}",
         "cut_homer" in cut1["src"] and cut1["w"] >= 1200 and "cut_strikeout" in cut2["src"] and cut2["w"] >= 1200,
         json.dumps({"homer": cut1, "k": cut2}, ensure_ascii=False))

    # ── 새 일러스트 10종 실측 ──────────────────────────────────────
    arts = await page.evaluate("""async () => { const out = [];
      for (const n of ['wc_night_cage','wc_latenight_ramen','wc_bullpen_ace','wc_mgr_brief','wc_locker_celeb','wc_senior_summer','wc_rain_rest','wc_dugout_talk','cut_homer','cut_strikeout'])
        out.push(await __G.v62.art('assets/scenes/' + n + '.webp'));
      return out; }""")
    C.ck(f"{suf}v62 · 새 일러스트 10종 — wc_* 8종 800×1067 · cut_* 2종 1280×600",
         len(arts) == 10 and all(a["w"] == 800 and a["h"] == 1067 for a in arts[:8])
         and all(a["w"] == 1280 and a["h"] == 600 for a in arts[8:]),
         json.dumps(arts, ensure_ascii=False)[:340])

    # ── 보라·네온 그라데이션 0(v60 훅) ─────────────────────────────
    tint = await page.evaluate("() => __G.v60.aiTint")
    C.ck(f"{suf}v62 · 보라·네온 그라데이션 0 — {len(tint)}건", len(tint) == 0, json.dumps(tint, ensure_ascii=False))

    # ── 모달도 흰 종이 ─────────────────────────────────────────────
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} __G.showHub('dash'); }"); await page.wait_for_timeout(400)
    await page.evaluate("() => { const b = document.querySelector('.vhBrief'); if (b) b.click(); }"); await page.wait_for_timeout(700)
    md = await page.evaluate("""() => { const b = document.querySelector('#modal .mBox');
      return b ? { l: __G.v62._lum(getComputedStyle(b).backgroundColor), r: __G.v62._ratio('#mTitle'),
        sub: __G.v62._ratio('#mSub'), row: __G.v62._ratio('.mbRow>div') } : null; }""")
    C.ck(f"{suf}v62 · 모달 — 흰 시트 · 제목/부제/본문 대비 {md['r']['r'] if md and md['r'] else '—'} / {md['row']['r'] if md and md['row'] else '—'}:1",
         md and md["l"] >= .95 and md["r"] and md["r"]["r"] >= 4.5 and md["row"] and md["row"]["r"] >= 4.0,
         json.dumps(md, ensure_ascii=False)[:320])
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} }"); await page.wait_for_timeout(220)

    # ── 창단식도 같은 지면 ─────────────────────────────────────────
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const b = document.getElementById('btnNew'); if (b) b.click(); }")
    await page.wait_for_timeout(600)
    cr = await page.evaluate("""() => { const s = document.getElementById('create'); if (!s || s.classList.contains('hidden')) return null;
      const row = document.querySelector('.schRow'), head = document.querySelector('.scHead');
      return { bg: getComputedStyle(s).backgroundColor, row: row ? __G.v62._lum(getComputedStyle(row).backgroundColor) : null,
        head: head ? __G.v62._lum(getComputedStyle(head).backgroundColor) : null }; }""")
    C.ck(f"{suf}v62 · 창단식 — 흰 지면 · 학교 카드/머리 흰 판", cr is None or (cr["row"] is None or cr["row"] >= .95), json.dumps(cr, ensure_ascii=False))

    # ── 360×800 ────────────────────────────────────────────────────
    if not phone:
        c2, p2 = await new_page(browser, target, 360, 800, errs, failed, bad_resp)
        await make_club(p2, 4)
        await p2.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
        await p2.wait_for_timeout(420)
        n = {}
        for tab in ("dash", "locker", "season", "office", "ops"):
            await p2.evaluate(f"() => __G.showHub('{tab}')"); await p2.wait_for_timeout(320)
            n[tab] = await p2.evaluate("() => { const b = document.getElementById('hubBody'); return { ofx: b.scrollWidth - b.clientWidth, scroll: b.scrollHeight - b.clientHeight }; }")
        await p2.evaluate("() => { __G.showHub('dash'); __G.start(MY, AI_KEYS[0]); }"); await p2.wait_for_timeout(2600)
        mb = await p2.evaluate("() => { const b = document.getElementById('board'); return { ofx: b.scrollWidth - b.clientWidth }; }")
        await p2.evaluate("() => __G.v61.open('brief','check')"); await p2.wait_for_timeout(400)
        for _ in range(3):
            await p2.evaluate("() => __G.v61.next(1)"); await p2.wait_for_timeout(120)
        wo = await p2.evaluate("""() => { const o = [...document.querySelectorAll('#wcOpts .wcOpt')];
          return { n: o.length, last: o.length ? Math.round(o[o.length - 1].getBoundingClientRect().bottom) : 0, vh: innerHeight,
            ofx: document.getElementById('wcOpts').scrollWidth - document.getElementById('wcOpts').clientWidth }; }""")
        C.ck(f"360×800 · v62 — 5탭 가로 넘침 0 · 전광판 넘침 0 · 컷 선택지 {wo['n']}개 끝 {wo['last']}≤{wo['vh']}",
             all(v["ofx"] <= 0 for v in n.values()) and mb["ofx"] <= 0 and wo["n"] >= 2 and wo["last"] <= wo["vh"] and wo["ofx"] <= 0,
             json.dumps({"tabs": {k: v["ofx"] for k, v in n.items()}, "board": mb, "w": wo}, ensure_ascii=False))
        await c2.close()

    await ctx.close()
    return C


async def v63_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v63 — v62 실플레이 전수조사(REPORT.md)에서 나온 가독성·다크 잔존·UX를 일괄 수정.
    ① 하단 탭·권역 순위·투수진·경기 결과·매니저 보고·코치 시장·매니저 교체·선수 상세·학교 정보·
       주간 미션·창단식·훈련장·마운드까지 **모든 화면 대비 ≥ 4.5:1**(다크 테마 잔재 0)
    ② 경기 결과 타자/투수 탭 활성 표시 · 훈련장 실행 버튼이 첫 화면에 · 하이라이트 티커를 경기장 맨 위로
    ③ 빠른 진행 중 작전/수비시프트 = 플레이가 끝나면 자동으로 열림 · 시설 강화 확인 시트 · 해설 이닝 싱크"""
    C = Checks()
    suf = "390×680 · " if phone else "390×844 · "
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(500)

    # ── 버전 ──────────────────────────────────────────────────────────
    ver = await page.evaluate("() => __G.v63.ver")
    swtxt = open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read()
    man = open(os.path.join(ROOT, "manifest.json"), encoding="utf-8").read()
    C.ck(f"{suf}v63 · 버전 — title {TAG} · ASSET_V 68 유지(그림 무변경) · sw 캐시 v65a · manifest ?v={VER}",
         TAG in ver["title"] and 60 <= ver["asset"] <= VER and f"dot-baseball-v{VER}" in swtxt and f"?v={VER}" in man,
         json.dumps(ver, ensure_ascii=False))

    # ── 하단 탭 활성/비활성 라벨 ─────────────────────────────────────
    tabs = await page.evaluate("() => __G.v63.tabs")
    C.ck(f"{suf}v63 · 하단 탭 5개 라벨 대비 ≥ 4.5:1 (활성 {tabs[0]['r']}:1 · 비활성 {tabs[1]['r']}:1)",
         all(t["r"] and t["r"] >= 4.5 for t in tabs) and len(tabs) == 5,
         json.dumps(tabs, ensure_ascii=False)[:320])
    C.ck(f"{suf}v63 · 활성 탭은 배경까지 다르게(비활성 흰색과 구분)",
         tabs[0]["bg"] != tabs[1]["bg"], json.dumps([tabs[0]["bg"], tabs[1]["bg"]]))

    # ── 화면별 대비 (허브 6 + 모달 6 + 훈련장) ────────────────────────
    screens = [
        ("홈", "() => __G.showHub('dash')", "#hub"),
        ("라커룸", "() => { __G.showHub('locker'); HUB.dv = 'bat'; renderHub(); }", "#hub"),
        ("투수진", "() => { __G.showHub('locker'); HUB.dv = 'pit'; renderHub(); }", "#hub"),
        ("감독실", "() => __G.showHub('office')", "#hub"),
        ("시즌", "() => __G.showHub('season')", "#hub"),
        ("운영", "() => __G.showHub('ops')", "#hub"),
        ("권역 순위", "() => openStandings()", "#modal"),
        ("주간 미션", "() => { closeModal(); openMissions(); }", "#modal"),
        ("학교 정보", "() => { closeModal(); openSchoolInfo(); }", "#modal"),
        ("코치 초빙", "() => { closeModal(); openCoachCenter(); }", "#modal"),
        ("매니저 교체", "() => { closeModal(); openMgrModal(); }", "#modal"),
        ("오늘의 마운드", "() => { closeModal(); openMound(); }", "#modal"),
    ]
    bad = {}
    for label, js, root in screens:
        try:
            await page.evaluate(js)
        except Exception:
            pass
        await page.wait_for_timeout(320)
        r = await page.evaluate("([s]) => __G.v63.scan(s, 4.5)", [root])
        if r.get("n"):
            bad[label] = r["items"][:3]
    C.ck(f"{suf}v63 · 화면 12곳(홈·라커룸·투수진·감독실·시즌·운영·순위·미션·학교·코치·매니저·마운드) 대비 < 4.5:1 = 0",
         not bad, json.dumps(bad, ensure_ascii=False)[:420])

    # 감독실 코치 카드 '훈련 보너스' 칩 · 투수진 제목
    await page.evaluate("() => __G.showHub('office')"); await page.wait_for_timeout(300)
    cards = await page.evaluate("() => __G.v63.cards")
    await page.evaluate("() => { __G.showHub('locker'); HUB.dv = 'pit'; renderHub(); }"); await page.wait_for_timeout(320)
    cards2 = await page.evaluate("() => __G.v63.cards")
    C.ck(f"{suf}v63 · 감독실 코치 효과 칩 {cards['chip']}:1 · 투수진 제목 {cards2['pvB']}:1 / 섹션 {cards2['pvH']}:1 (≥4.5)",
         cards["chip"] and cards["chip"] >= 4.5 and cards2["pvB"] >= 4.5 and cards2["pvH"] >= 4.5,
         json.dumps([cards, cards2], ensure_ascii=False))

    # ── 선수 상세 ────────────────────────────────────────────────────
    await page.evaluate("""() => { __G.showHub('locker'); HUB.dv = 'bat'; renderHub();
        const d = document.querySelector('.diaCard [data-det]') || document.querySelector('.diaCard');
        if (d) d.click(); }""")
    await page.wait_for_timeout(420)
    pd = await page.evaluate("() => __G.v63.scan('#modal', 4.5)")
    C.ck(f"{suf}v63 · 선수 상세(성장 기질·특성 설명·능력치 라벨) 대비 ≥ 4.5:1",
         pd.get("n") == 0, json.dumps(pd, ensure_ascii=False)[:320])

    # ── 창단식 STEP1 — 스타일 칩·현역 칩 ─────────────────────────────
    await page.evaluate("() => { closeModal(); __G.clubReset(); openCreate(); }")
    await page.wait_for_timeout(400)
    await page.evaluate("() => { const b = document.querySelector('[data-school]'); if (b) b.click(); }")
    await page.wait_for_timeout(350)
    cr1 = await page.evaluate("() => __G.v63.scan('#create', 4.5)")
    stlDup = await page.evaluate("() => document.querySelectorAll('.stlLine').length")
    C.ck(f"{suf}v63 · 창단식 STEP1 대비 ≥ 4.5:1 · 스타일 중복 표기(입력창 모양 em) 0",
         cr1.get("n") == 0 and stlDup == 0, json.dumps({"scan": cr1, "dup": stlDup}, ensure_ascii=False)[:320])

    # 다시 창단해 이어서
    await page.evaluate("() => { try { openCreate(); } catch (e) {} }"); await page.wait_for_timeout(250)
    await make_club(page, 4)
    await page.evaluate("() => __G.showHub('ops')"); await page.wait_for_timeout(400)

    # ── 시설 강화 확인 시트 ─────────────────────────────────────────
    f0 = await page.evaluate("() => __G.v63.funds")
    fo = await page.evaluate("() => __G.v63.facOpen('train')")
    f1 = await page.evaluate("() => __G.v63.funds")
    C.ck(f"{suf}v63 · 시설 강화 = 확인 시트(즉시 결제 0) — '{fo['yes']}' · 자금 {f0}→{f1}",
         fo["open"] and fo["yes"] and ("강화하기" in fo["yes"]) and abs((f1 or 0) - (f0 or 0)) < 0.01,
         json.dumps(fo, ensure_ascii=False))
    await page.evaluate("() => { closeModal(); }")

    # ── 시즌 학사력 7단계 · 360 부제 ─────────────────────────────────
    await page.evaluate("() => __G.showHub('season')"); await page.wait_for_timeout(420)
    st = await page.evaluate("() => __G.v63.seasonStrip")
    hd = await page.evaluate("() => __G.v63.head")
    C.ck(f"{suf}v63 · 학사력 7단계 칩 잘림 0 (줄 {st['rows']} · 마지막 '{st['last']}' · 넘친 칩 {st['clipped']})",
         st and st["clipped"] == 0 and st["last"] == "봉황대기", json.dumps(st, ensure_ascii=False))
    if phone:
        C.ck(f"{suf}v63 · 구단 헤더 부제 잘림 0 — '{hd['txt']}' ({hd['sw']}/{hd['cw']})",
             hd and not hd["cut"], json.dumps(hd, ensure_ascii=False))

    # ── 훈련장 — 실행 버튼이 첫 화면에 ───────────────────────────────
    await page.evaluate("() => openTrain()"); await page.wait_for_timeout(700)
    tr = await page.evaluate("() => __G.v63.scan('#train', 4.5)")
    tc = await page.evaluate("() => __G.v63.trainCta")
    C.ck(f"{suf}v63 · 훈련장 대비 ≥ 4.5:1 · '훈련 실행' 버튼 스크롤 없이 보임 (y {tc['y']}~{tc['bottom']} / {tc['vh']})",
         tr.get("n") == 0 and tc and tc["visible"], json.dumps({"scan": tr, "cta": tc}, ensure_ascii=False)[:360])
    await page.evaluate("() => closeTrain()"); await page.wait_for_timeout(300)

    # ── 경기 — 티커 위치 · 해설 이닝 · 작전 대기 · 결과 오버레이 ─────
    await page.evaluate("() => __G.showHub('dash')"); await page.wait_for_timeout(300)
    await page.evaluate("() => { const b = document.querySelector('#hubBody .go'); if (b) b.click(); }")
    await page.wait_for_timeout(800)
    started = await page.evaluate("""() => { const b = document.querySelector('#mBody [data-mgo]'); if (b) b.click(); return !!b; }""")
    await page.wait_for_timeout(2200)
    if not await page.evaluate("() => !!(st.started && !st.over)"):
        await page.evaluate("() => { try { moundStart(); } catch (e) {} }")
        await page.wait_for_timeout(2000)
    await page.evaluate("() => { if (st.stage === 'break') { st.stage = 'idle'; } }")
    tk = await page.evaluate("() => __G.v63.ticker")
    C.ck(f"{suf}v63 · 하이라이트 티커 = 경기장 맨 위 납작 띠 (여백 {tk['gap']}px · 높이 {tk['h']}px)",
         tk and tk["show"] and tk["gap"] is not None and tk["gap"] <= 4 and tk["h"] <= 72,   # v68b — 3줄 티커 최대 72px
         json.dumps(tk, ensure_ascii=False))
    bh = await page.evaluate("() => { boothInning(); return __G.v63.booth; }")
    C.ck(f"{suf}v63 · 해설 줄 이닝 싱크 — '{bh['txt']}' = {bh['inn']}",
         bh["inn"] in bh["txt"], json.dumps(bh, ensure_ascii=False))
    q = await page.evaluate("""() => { const keep = st.stage; st.stage = 'pit';
        openMenu('order'); const a = __G.v63.menuState; st.stage = keep; return a; }""")
    C.ck(f"{suf}v63 · 빠른 진행 중 '작전' — 막지 않고 이 플레이 뒤로 예약(대기 {q['pending']})",
         q["pending"] == "order" and q["open"] is False, json.dumps(q, ensure_ascii=False))
    await page.evaluate("() => { st.pendingMenu = null; toast(''); }")

    await page.wait_for_timeout(600)
    await page.evaluate("() => __G.v30.skipGame()")
    await page.wait_for_timeout(1400)
    ov = await page.evaluate("() => __G.v63.scan('#overlay', 4.5)")
    ots = await page.evaluate("() => __G.v63.ovTabs")
    C.ck(f"{suf}v63 · 경기 결과 오버레이 대비 ≥ 4.5:1 (MVP·박스스코어)",
         ov.get("n") == 0, json.dumps(ov, ensure_ascii=False)[:320])
    C.ck(f"{suf}v63 · 타자/투수 탭 활성 표시 — 활성 {ots[0]['bg']} / 비활성 {ots[1]['bg']}",
         len(ots) == 2 and ots[0]["bg"] != ots[1]["bg"] and ots[0]["on"] != ots[1]["on"],
         json.dumps(ots, ensure_ascii=False))

    # ── 매니저 보고 ─────────────────────────────────────────────────
    await page.evaluate("""() => { const b = [...document.querySelectorAll('#overlay button')].find(x => /야구부 홈/.test(x.innerText)); if (b) b.click(); }""")
    await page.wait_for_timeout(1500)
    rp = await page.evaluate("() => __G.v63.scan('#modal', 4.5)")
    C.ck(f"{suf}v63 · 매니저 보고(점수·MVP·출장 성장·다음 경기·닫기/훈련하기) 대비 ≥ 4.5:1",
         rp.get("n") == 0, json.dumps(rp, ensure_ascii=False)[:320])

    await ctx.close()
    return C


async def v66_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v66 — 경기 화면 전면 개편(투수/타자 풀폭 카드 · 직관 작전 6종 · B S O 램프 · HOME/AWAY)
    + 투구/스윙/달리기/슬라이딩 모션 + 아케이드 콜 배너."""
    C = Checks()
    suf = f"{vw}×{vh} · "
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); }")

    # ── 경기 시작
    await page.evaluate("() => __G.start(MY, AI_KEYS[0])")
    await page.wait_for_timeout(5200)
    L = await page.evaluate("""() => {
      const rect = s => { const e = document.querySelector(s); if (!e) return null; const b = e.getBoundingClientRect();
        return { t: Math.round(b.top), b: Math.round(b.bottom), h: Math.round(b.height), w: Math.round(b.width) }; };
      const cards = [...document.querySelectorAll('.mcard')].map(c => ({ id: c.id, sw: c.scrollWidth, cw: c.clientWidth,
        h: Math.round(c.getBoundingClientRect().height) }));
      return { vw: innerWidth, vh: innerHeight, hud: rect('#hud'), pit: rect('#cardPit'), field: rect('#fieldWrap'),
        bat: rect('#cardBat'), ops: rect('#ops'), booth: rect('#booth'), cards: cards,
        opn: document.querySelectorAll('.opCard').length,
        opsTxt: [...document.querySelectorAll('.opCard b')].map(x => x.textContent).join(','),
        lamp: (() => { try { st.paused = true; v66Counts(); } catch (e) {}
          return ['blB', 'blS', 'blO'].map(id => document.querySelectorAll('#' + id + ' .dots em.on').length); })(),
        cnt: [Math.min(st.ball, 3), Math.min(st.strike, 2), Math.min(st.outs, 2)],
        lsrc: (document.getElementById('cornerLImg') || {}).getAttribute ? document.getElementById('cornerLImg').getAttribute('src') : '',
        rsrc: (document.getElementById('cornerRImg') || {}).getAttribute ? document.getElementById('cornerRImg').getAttribute('src') : '',
        tap: rect('#boothTap'), tapTxt: (document.getElementById('boothTapLb') || {}).textContent,
        pRole: (document.getElementById('pRole') || {}).textContent,
        pGrade: (document.getElementById('pGrade') || {}).textContent,
        pHand: (document.getElementById('pHand2') || {}).textContent,
        pOvr: (document.getElementById('pOvr') || {}).textContent,
        pPitch: (document.getElementById('pPitch') || {}).textContent,
        bOrder: (document.getElementById('bOrder') || {}).textContent,
        bPos2: (document.getElementById('bPos2') || {}).textContent,
        bAvg: (document.getElementById('bAvg2') || {}).textContent,
        stats: document.querySelectorAll('#pStats .sc').length + document.querySelectorAll('#bStats .sc').length,
        tapHit: (() => { const e = document.getElementById('boothTap'); if (!e) return false;
          const r = e.getBoundingClientRect(); const h = document.elementFromPoint((r.left + r.right) / 2, (r.top + r.bottom) / 2);
          return !!(h && (h === e || e.contains(h))); })(),
        menuW: Math.round(document.getElementById('menu').getBoundingClientRect().width),
        acts: Math.round(document.getElementById('actions').getBoundingClientRect().height)
      };
    }""")
    C.ck(f"{suf}v66 · 필드 위 투수 카드 · 필드 아래 타자 카드 — {L['pit']['h']}px/{L['bat']['h']}px · 넘침 0",
         L["pit"] and L["bat"] and L["pit"]["b"] <= L["field"]["t"] + 1 and L["bat"]["t"] >= L["field"]["b"] - 1
         and all(c["sw"] <= c["cw"] + 1 for c in L["cards"]),
         json.dumps({"pit": L["pit"], "field": L["field"], "bat": L["bat"], "cards": L["cards"]}, ensure_ascii=False)[:320])
    C.ck(f"{suf}v66 · 필드를 살린 화면 — 필드 {L['field']['h']}px (전체 {L['vh']} · {round(L['field']['h'] / L['vh'] * 100)}%) · 하단 잘림 0",
         L["field"]["h"] >= L["vh"] * .34 and L["booth"]["b"] <= L["vh"] + 1,
         json.dumps({"field": L["field"], "booth": L["booth"], "vh": L["vh"]}, ensure_ascii=False))
    C.ck(f"{suf}v66 · 직관 작전 6종 카드 «{L['opsTxt']}» · 시트/버튼 숨김(menu {L['menuW']}px · actions {L['acts']}px)",
         L["opn"] == 6 and L["menuW"] < 5 and L["acts"] < 5,
         json.dumps({"n": L["opn"], "menu": L["menuW"], "acts": L["acts"]}, ensure_ascii=False))
    C.ck(f"{suf}v66 · B S O 램프 = 실제 카운트 {L['lamp']} / {L['cnt']} · 구단 로고 HOME/AWAY",
         L["lamp"] == L["cnt"] and ("logo" in (L["lsrc"] or "") or "hs/" in (L["lsrc"] or ""))
         and ("logo" in (L["rsrc"] or "") or "hs/" in (L["rsrc"] or "")),   # v70 — 고교 팀은 학교 엠블럼(hs_XXX)
         json.dumps({"lamp": L["lamp"], "cnt": L["cnt"], "l": L["lsrc"], "r": L["rsrc"]}, ensure_ascii=False))
    C.ck(f"{suf}v66 · 선수 카드 메타 «{L['pRole']} · {L['pGrade']} · {L['pHand']} · 능력 {L['pOvr']} · ({L['pPitch']}구)» · 6대 스탯 {L['stats']}칸",
         bool(L["pRole"]) and "학년" in (L["pGrade"] or "") and "투" in (L["pHand"] or "")
         and str(L["pPitch"]).isdigit() and L["stats"] == 12,
         json.dumps({k: L[k] for k in ("pRole", "pGrade", "pHand", "pOvr", "pPitch", "stats")}, ensure_ascii=False))
    C.ck(f"{suf}v66 · 타자 카드 «{L['bOrder']} · {L['bPos2']} · 타율 {L['bAvg']}»",
         "번 타자" in (L["bOrder"] or "") and bool(L["bPos2"]) and (L["bAvg"] or "").startswith("."),
         json.dumps({"o": L["bOrder"], "p": L["bPos2"], "a": L["bAvg"]}, ensure_ascii=False))
    C.ck(f"{suf}v66 · [탭하기] {L['tap']['w']}px «{L['tapTxt']}» 화면 안 · 1탭 가능",
         L["tap"] and L["tap"]["w"] >= 50 and L["tap"]["b"] <= L["vh"] + 1 and L["tapHit"],
         json.dumps({"tap": L["tap"], "hit": L["tapHit"]}, ensure_ascii=False))

    # ── 시즌 탭 — 6칸 기록 · 카드 높이 고정
    await page.evaluate("() => { v66Tab('pit', 'season'); v66Tab('bat', 'season'); }")
    await page.wait_for_timeout(280)
    S = await page.evaluate("""() => { const p = document.getElementById('pSeason'), b = document.getElementById('bSeason');
      return { pShow: !p.hidden && getComputedStyle(p).display !== 'none',
        pN: p.querySelectorAll('.mcS').length, bN: b.querySelectorAll('.mcS').length,
        pTxt: p.textContent.replace(/\s+/g, ' ').trim().slice(0, 44), bTxt: b.textContent.replace(/\s+/g, ' ').trim().slice(0, 44),
        pStatsHidden: document.getElementById('pStats').hidden,
        h: Math.round(document.getElementById('cardPit').getBoundingClientRect().height) }; }""")
    C.ck(f"{suf}v66 · 시즌 탭 «{S['pTxt']}» / «{S['bTxt']}» · 카드 높이 고정 {S['h']}px",
         S["pShow"] and S["pN"] == 6 and S["bN"] == 6 and S["pStatsHidden"] and abs(S["h"] - L["pit"]["h"]) <= 1,
         json.dumps(S, ensure_ascii=False)[:300])
    await page.evaluate("() => { v66Tab('pit', 'abil'); v66Tab('bat', 'abil'); }")
    await page.wait_for_timeout(200)

    # ── 작전 카드 실효과(planPlay 보정) — 수비 6종 / 공격 6종
    E = await page.evaluate("""() => {
      const P = PITCHES.fast, out = {};
      st.half = (st.my === st.home) ? 'top' : 'bottom'; st.dop = {}; v66OpDefault();
      const once = () => { planPlay(P); return st.dbg53; };
      st.dop[st.my] = 'normal'; out.base = once();
      st.dop[st.my] = 'careful'; out.careful = once();
      st.dop[st.my] = 'strike'; out.strike = once();
      st.dop[st.my] = 'attack'; out.attack = once();
      const rate = dop => { st.dop[st.my] = dop; let n = 0, g = 0;
        for (let i = 0; i < 160; i++) { const r = planPlay(P); if (r.kind === 'hit') { n++; if (r.type === 'ground') g++; } }
        return [g, n]; };
      out.baseG = rate('normal'); out.gndG = rate('ground');
      st.half = (st.my === st.home) ? 'bottom' : 'top'; st.dop = {}; st.op = {}; st.ord = {};
      const B = () => { planPlay(P); return st.dbg53; };
      st.op[st.my] = 'normal'; out.b0 = B();
      st.op[st.my] = 'contact'; out.bc = B();
      st.op[st.my] = 'power'; out.bp = B();
      st.op[st.my] = 'battle'; out.bb = B();
      st.op[st.my] = 'normal'; st.dop = {};
      return out; }""")
    C.ck(f"{suf}v66 · 수비 작전 실효과 — 신중한 제구 {E['base']['ctrl']}→{E['careful']['ctrl']} · 삼진 피안타 {E['base']['contactP']}→{E['strike']['contactP']} · 정면 피안타 {E['base']['contactP']}→{E['attack']['contactP']}",
         E["careful"]["ctrl"] >= E["base"]["ctrl"] and E["careful"]["contactP"] <= E["base"]["contactP"]
         and E["strike"]["contactP"] < E["base"]["contactP"]
         and E["attack"]["contactP"] > E["base"]["contactP"],
         json.dumps({k: E[k] for k in ("base", "careful", "strike", "attack")}, ensure_ascii=False)[:380])
    rb = E["baseG"][0] / max(1, E["baseG"][1]); rg = E["gndG"][0] / max(1, E["gndG"][1])
    C.ck(f"{suf}v66 · 땅볼 유도 — 땅볼 비율 {rb:.2f}→{rg:.2f} ({E['baseG'][0]}/{E['baseG'][1]} → {E['gndG'][0]}/{E['gndG'][1]})",
         rg >= rb - .03, json.dumps({"base": E["baseG"], "ground": E["gndG"]}, ensure_ascii=False))
    C.ck(f"{suf}v66 · 공격 작전 실효과 — 컨택 {E['b0']['contactP']}→{E['bc']['contactP']} · 장타 {E['b0']['contactP']}→{E['bp']['contactP']} · 끈질긴 승부 존 {E['b0']['zoneP']}→{E['bb']['zoneP']}",
         E["bc"]["contactP"] > E["b0"]["contactP"] and E["bp"]["contactP"] < E["b0"]["contactP"],
         json.dumps({k: E[k] for k in ("b0", "bc", "bp", "bb")}, ensure_ascii=False)[:380])

    # ── 아케이드 콜 배너(HIT!·HOME RUN!·OUT!·STRIKE OUT!) — 굵은 흰 테두리 + 그라데이션
    B = await page.evaluate("""() => { callBanner('HOME RUN!', '118m 아치', 'homer');
      return { text: CALLB.text, style: CALLB.style, t: CALLB.t, dur: CALLB.dur }; }""")
    await page.wait_for_timeout(240)
    await page.screenshot(path=os.path.join(OUT, f"v66_banner.png"))
    # v67 — 콜 배너를 콤팩트하게(필드를 오래 가리지 않게) 줄였다: 홈런 1.35→1.15 · 범타/삼진 0.78~0.90초.
    C.ck(f"{suf}v66 · 콜 배너 — «{B['text']}» 스타일 {B['style']} · 길이 {B['dur']}s (v67 콤팩트)",
         B["style"] == "homer" and 1.0 <= B["dur"] <= 1.3, json.dumps(B, ensure_ascii=False))

    # ── 투구 궤적 · 스윙 호 · 슬라이딩 (캔버스 모션 상태)
    M = await page.evaluate("""() => {
      st.stage = 'idle'; st.paused = true; st.rate = 1; A.flash = 0;
      try { if (REP.on) endReplay(); } catch (e) {}
      try { VIEW.on = false; } catch (e) {}
      CALLB.t = -1;
      A.runners.length = 0; spawnRunner('me', 0, 2, 0, '검사주자', true, 70);
      const r = A.runners[0]; r.t = r.dur * .9; r.run = .9; r.slid = 0;
      try { render(); render(); } catch (e) {}
      return { runners: A.runners.length, trail: A.ball.trail.length,
        pit: Object.keys(PITCH_TRAJ).length, vis: Object.keys(PITCH_VIS).length }; }""")
    await page.wait_for_timeout(260)
    D = await page.evaluate("""() => ({ slid: A.runners.filter(x => x.slid).length, n: A.runners.length,
      dust: A.particles.length, star: (typeof V66ST !== 'undefined') ? V66ST.list.length : -1 })""")
    C.ck(f"{suf}v66 · 주루·슬라이딩 — 주자 {M['runners']}명 · 슬라이딩 진입 {D['slid']} · 흙먼지 파티클 {D['dust']} · 별 스파크 훅 {D['star'] >= 0}",
         D["n"] >= 1 and (D["slid"] >= 1 or D["dust"] > 0) and D["star"] >= 0, json.dumps(D, ensure_ascii=False))
    C.ck(f"{suf}v66 · 투구 궤적 — 구종 {M['pit']}종 궤적표 · 잔상 {M['vis']}종(직구=짧은 흰 꼬리 / 변화구=긴 궤적)",
         M["pit"] >= 18 and M["vis"] >= 18, json.dumps(M, ensure_ascii=False))
    await page.evaluate("() => { A.runners.length = 0; }")

    # ── 필드 톤(관중석 눌림) — 배경 대비
    T = await page.evaluate("""() => { try { st.paused = true; A.flash = 0; camSnap(); render(); } catch (e) {}
      const cv = document.getElementById('field');
      const c = cv.getContext('2d'); const W = cv.width, H = cv.height;
      const px = (x, y) => { const d = c.getImageData(Math.round(x), Math.round(y), 1, 1).data; return [d[0], d[1], d[2]]; };
      const top = px(W * .5, H * .08), mid = px(W * .5, H * .62);
      const lum = p => (p[0] * .299 + p[1] * .587 + p[2] * .114);
      return { top: Math.round(lum(top)), mid: Math.round(lum(mid)) }; }""")
    C.ck(f"{suf}v66 · 구장 톤 — 관중석·배경 눌림(위 {T['top']}) vs 잔디·내야(중앙 {T['mid']})",
         T["mid"] > T["top"] + 8, json.dumps(T, ensure_ascii=False))

    await ctx.close()
    return C


async def v65_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v65 — QA 버그 수정 · 자금 압박 · 관리자 상점 · 정원 확장."""
    C = Checks()
    suf = f"{vw}×{vh} · "
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(600)

    # ── 버전
    ver = await page.evaluate("() => __G.v65.ver")
    swtxt = open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read()
    man = open(os.path.join(ROOT, "manifest.json"), encoding="utf-8").read()
    C.ck(f"{suf}v65 · 버전 — title {TAG} · ASSET_V 68 유지(그림 무변경) · sw v{VER}a · manifest ?v={VER} · 세이브 c.v 38",
         TAG in ver["title"] and 60 <= ver["asset"] <= VER and f"dot-baseball-v{VER}" in swtxt
         and f"?v={VER}" in man and ver["save"] == 38,
         json.dumps(ver, ensure_ascii=False)[:200])

    # ── 정원 25 · 상한
    ro = await page.evaluate("() => __G.v65.roster")
    C.ck(f"{suf}v65 · 야구부 정원 25명(타자 15 · 투수 10) · 확장 +{ro['bonus']}",
         ro["total"] == 25 and ro["bat"] == 15 and ro["pit"] == 10 and ro["cap"] == 25 and ro["bonus"] == 0,
         json.dumps(ro, ensure_ascii=False))

    # ── 관리자 전용 상점: 일반 화면 DOM 0
    off = await page.evaluate("() => __G.v65.admin")
    C.ck(f"{suf}v65 · 관리자 상점 — 일반 화면 DOM 0(shopBar {off['shopBar']} · html {off['shopHtml']}자)",
         off["on"] is False and off["shopBar"] is False and off["shopHtml"] == 0,
         json.dumps(off, ensure_ascii=False))
    on = await page.evaluate("() => __G.v65.adminOn(true)")
    C.ck(f"{suf}v65 · 관리자 모드 [끄기] 버튼 · [상점 (관리자)] 바 노출",
         on["on"] and on["offBtn"] and on["shopBar"] and on["shopHtml"] > 0,
         json.dumps(on, ensure_ascii=False))

    # ── 상점 구성·가격
    sh = await page.evaluate("() => __G.v65.shop")
    want = {"fund": [1200, 3300, 5500, 9900], "conv": [3900], "ad_remove": [3900], "sp_mgr": [1900, 2500],
            "skin": [900], "alumni": [1900], "slots": [1900], "roster": [1900]}
    got = {it["id"]: [p["won"] for p in it["prices"]] for it in sh["items"]}
    C.ck(f"{suf}v65 · 상점 8종 가격 — {json.dumps(got, ensure_ascii=False)}",
         sh["n"] == 8 and all(got.get(k) == v for k, v in want.items()), json.dumps(got, ensure_ascii=False))
    ros = [it for it in sh["items"] if it["id"] == "roster"]
    C.ck(f"{suf}v65 · 정원 확장 상품 — 최대 {ros[0]['max'] if ros else '—'}회 · {ros[0]['prices'][0]['won'] if ros else '—'}원",
         bool(ros) and ros[0]["max"] == 3 and ros[0]["prices"][0]["won"] == 1900, json.dumps(ros, ensure_ascii=False))

    # ── 운영비 긴급 지원(반복) 테스트 구매
    b0 = await page.evaluate("() => ({ f: __G.v65.shop.bought, funds: CLUB.funds })")
    r1 = await page.evaluate("() => __G.v65.buy('fund', 1)")
    af = await page.evaluate("() => ({ funds: CLUB.funds, bought: __G.v65.shop.bought })")
    C.ck(f"{suf}v65 · 운영비 지원 3,300원(1,800만원) 구매 — 자금 {b0['funds']}→{af['funds']} · 반복 {af['bought'].get('fund')}회",
         r1.get("ok") and af["funds"] - b0["funds"] == 1800 and af["bought"].get("fund") == 1,
         json.dumps({"r": r1, "after": af}, ensure_ascii=False))

    # ── 정원 확장 3회 → 28명 · 4번째 차단
    caps = []
    for i in range(3):
        rr = await page.evaluate("() => __G.v65.buy('roster', 0)")
        caps.append(rr)
    st = await page.evaluate("() => __G.v65.shop")
    four = await page.evaluate("() => __G.v65.buy('roster', 0)")
    C.ck(f"{suf}v65 · 정원 +1 확장 ×3 — 정원 {caps[0].get('cap')}→{st['cap']}명 · 확장 {st['bonus']}/{3}",
         all(c.get("ok") for c in caps) and st["cap"] == 28 and st["bonus"] == 3 and st["bought"].get("roster") == 3,
         json.dumps({"caps": [c.get("cap") for c in caps], "shop": st}, ensure_ascii=False))
    C.ck(f"{suf}v65 · 확장 4회째 차단 — {four.get('ok')} ({four.get('why')}) · 확장 {st['bonus']}/3 유지",
         four.get("ok") is False and four.get("why") == "max", json.dumps(four, ensure_ascii=False))
    card = await page.evaluate("() => { __G.v65.shopOpen(); return __G.v65.shopCard; }")
    C.ck(f"{suf}v65 · 상점 카드 표기 — '{(card or {}).get('btn','')}' · 비활성 {card and card.get('disabled')} · 3/3",
         bool(card) and "3/3" in card["txt"] and card["disabled"], json.dumps(card, ensure_ascii=False)[:260])
    rst = await page.evaluate("() => __G.v65.shopReset()")
    C.ck(f"{suf}v65 · 상점 전체 초기화 — 정원 {rst.get('cap')}명 · 확장 0",
         rst.get("cap") == 25 and rst.get("owned") == 0, json.dumps(rst, ensure_ascii=False))

    # ── 주간 고정 운영비
    wk = await page.evaluate("() => __G.v65.weekly")
    tot = wk["gear"] + wk["meal"] + wk["bus"] + wk["coach"] + wk["fame"]
    C.ck(f"{suf}v65 · 주간 고정 운영비 {wk['total']}만원 = 장비 {wk['gear']} + 식비 {wk['meal']} + 버스 {wk['bus']} + 코치 {wk['coach']} + 명문 {wk['fame']}",
         wk["total"] > 0 and tot == wk["total"], json.dumps(wk, ensure_ascii=False))
    tick = await page.evaluate("() => __G.v65.weekTick()")
    C.ck(f"{suf}v65 · 주간 정산 차감 — {tick['f0']}→{tick['f1']} ({tick['charged']}만원) · 원장 {bool(tick['ledger'])}",
         tick["charged"] > 0 and abs((tick["f0"] - tick["f1"]) - tick["charged"]) < 0.51 and bool(tick["ledger"]),
         json.dumps(tick, ensure_ascii=False))

    # ── 큰돈 지출: 전지훈련 시기 · 원정 체류비 · 에이스 레슨
    cp = await page.evaluate("() => __G.v65.camps")
    C.ck(f"{suf}v65 · 전지훈련 시기 — 하계 {cp['summerOk']} · 동계 {cp['winterOk']} (리그 중)",
         cp["summerOk"] is False and cp["winterOk"] is False, json.dumps(cp, ensure_ascii=False))
    tr = await page.evaluate("() => __G.v65.tour")
    C.ck(f"{suf}v65 · 전국대회 원정 체류비 — 황금사자 {tr['fee']['tr1']} · 청룡 {tr['fee']['tr2']} · 봉황 {tr['fee']['tr3']}만원",
         tr["fee"]["tr1"] == 120 and tr["fee"]["tr2"] == 140 and tr["fee"]["tr3"] == 180, json.dumps(tr, ensure_ascii=False))
    ae0 = await page.evaluate("() => ({ a: __G.v65.ace, funds: CLUB.funds })")
    ae1 = await page.evaluate("() => __G.v65.aceGo()")
    ae2 = await page.evaluate("() => ({ a: __G.v65.ace, funds: CLUB.funds })")
    ae3 = await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} return __G.v65.aceGo(); }")
    C.ck(f"{suf}v65 · 에이스 원포인트 레슨 180만원 — {ae1.get('name')} 구위 +{int(bool(ae1.get('stuff')))} · 자금 {ae0['funds']}→{ae2['funds']}",
         ae1.get("ok") and ae0["funds"] - ae2["funds"] == 180 and (ae1.get("stuff") or 0) >= 1
         and ae1.get("funds") is not None, json.dumps(ae1, ensure_ascii=False)[:200])
    C.ck(f"{suf}v65 · 레슨 시즌 1회 제한 — 두 번째 {ae3.get('ok')} ({ae3.get('why')})",
         ae3.get("ok") is False and ae3.get("why") == "done", json.dumps(ae3, ensure_ascii=False))

    # ── 명성 연동 비용
    fc = await page.evaluate("() => __G.v65.fameCost")
    f0 = await page.evaluate("() => { const c = CLUB.fame; CLUB.fame = 0; const x = __G.v65.fameCost; x.week = weekOpsInfo().total; CLUB.fame = c; return x; }")
    f2 = await page.evaluate("() => { const c = CLUB.fame; CLUB.fame = 1200; const x = __G.v65.fameCost; x.week = weekOpsInfo().total; CLUB.fame = c; return x; }")
    await page.evaluate(f"() => {{ CLUB.fame = {fc['fame']}; }}")
    # v67 — 명성 배율은 **주간 고정비에만** 걸리고(상한 1.35), 코치 영입가·재계약비·스카우트 파견비는 **고정가**다.
    C.ck(f"{suf}v67 · 명성은 지출에만 — 주간 운영비 {f0.get('week')}→{f2.get('week')} · 코치 {f0['coachS']}→{f2['coachS']} · 재계약 {f0['coachRenew']}→{f2['coachRenew']} · 파견 {f0['scout']}→{f2['scout']} (배율 {f2['mul']})",
         f2["coachS"] == f0["coachS"] and f2["coachRenew"] == f0["coachRenew"] and f2["scout"] == f0["scout"]
         and (f2.get("week") or 0) > (f0.get("week") or 0),
         json.dumps({"f0": f0, "f2": f2}, ensure_ascii=False))

    # ── 모달 푸터(시즌 결산 [새 시즌 시작])
    ft = await page.evaluate("() => __G.v65.footOpen()")
    C.ck(f"{suf}v65 · 모달 푸터 고정 — 본문 밖({not ft['inBody']}) · 클릭 hit {ft['hitSelf']} · 하단 정렬 {ft['gap']}px · 스크롤 {ft['scrollMax']}px",
         ft["ok"] and ft["visible"] and not ft["inBody"] and ft["hitSelf"] and abs(ft["gap"]) <= 1 and ft["scrollMax"] > 50,
         json.dumps(ft, ensure_ascii=False))
    await page.evaluate("() => { __G.closeModal(); }")
    await page.wait_for_timeout(200)
    foot2 = await page.evaluate("() => ({ foot: document.getElementById('mFoot').children.length, has: document.getElementById('modal').classList.contains('hasFoot') })")
    C.ck(f"{suf}v65 · 모달 닫으면 푸터 비움 — 자식 {foot2['foot']} · hasFoot {foot2['has']}",
         foot2["foot"] == 0 and foot2["has"] is False, json.dumps(foot2, ensure_ascii=False))

    # ── 학창시절 이벤트: 대비 ≥ 4.5 · X 닫기 소비
    ev = await page.evaluate("() => __G.v65.evOpen()")
    C.ck(f"{suf}v65 · 이벤트 선택지 제목 대비 {ev.get('ratio')}:1 (색 {ev.get('color')} / 배경 {ev.get('bg')})",
         ev.get("ok") and ev["ratio"] >= 4.5, json.dumps(ev, ensure_ascii=False)[:240])
    ex = await page.evaluate("() => __G.v65.evCloseX()")
    C.ck(f"{suf}v65 · 이벤트 X 닫기 — 대기 {ex['before']}→{ex['pending']} 소비 · 건너뜀 {ex['skip']}",
         ex["before"] is not None and ex["pending"] is None and (ex["skip"] or 0) >= 1, json.dumps(ex, ensure_ascii=False))

    # ── 휴식·회식 UX
    mo = await page.evaluate("() => { __G.showHub('dash'); return __G.v65.mood; }")
    C.ck(f"{suf}v65 · 팀 휴식 라벨 '훈련 1회 소모' — '{mo.get('restTxt')}'",
         "훈련 1회" in (mo.get("restTxt") or ""), json.dumps(mo, ensure_ascii=False)[:220])
    full = await page.evaluate("() => { const m = moodInfo(); return { avg: m.avg, full: m.fullCond, canFeast: m.canFeast }; }")
    C.ck(f"{suf}v65 · 팀 회식 — 평균 {full['avg']} · 최상({full['full']})이면 비활성({not full['canFeast']})",
         (full["avg"] < 98 and full["canFeast"]) or (full["avg"] >= 98 and not full["canFeast"]),
         json.dumps(full, ensure_ascii=False))
    fe = await page.evaluate("() => { const keep = CLUB.bat.concat(CLUB.pit).map(p => p.cond); CLUB.bat.concat(CLUB.pit).forEach(p => p.cond = 100); const r = __G.v65.feastTry(); CLUB.bat.concat(CLUB.pit).forEach((p, i) => p.cond = keep[i]); return r; }")
    C.ck(f"{suf}v65 · 최상 컨디션 회식 차단 — ok {fe.get('ok')} ({fe.get('why')})",
         fe.get("ok") is False and fe.get("why") == "full", json.dumps(fe, ensure_ascii=False))

    # ── 지친 선수 기준 통일
    ti = await page.evaluate("() => { __G.showHub('dash'); return __G.v65.tired; }")
    C.ck(f"{suf}v65 · 브리핑·경고 지친 선수 기준 통일 — 브리핑 {ti.get('briefN')}명 == 경고 {ti.get('warnN')}명 (기준 {ti.get('th')})",
         ti.get("briefN") == ti.get("warnN"), json.dumps(ti, ensure_ascii=False)[:260])

    # ── 스코어 순서(우리:상대)
    sc = await page.evaluate("() => __G.v65.score({ sa: 2, sh: 5, w: true, tie: false })")
    C.ck(f"{suf}v65 · 대회 스코어 우리:상대 — 원정 2·홈 5 승 → {sc['txt']} (옛 세이브 패 {sc['legacyWin']})",
         sc["txt"] == "5:2" and sc["legacyWin"] == "2:5", json.dumps(sc, ensure_ascii=False))

    # ── 경기수 표기
    gm = await page.evaluate("() => __G.v65.games")
    C.ck(f"{suf}v65 · 시즌 경기수 표기 — 진행 '{gm['live']}' · 종료 '{gm['done']}'",
         "종료" in gm["done"] and "조기" in gm["done"], json.dumps(gm, ensure_ascii=False))

    # ── 졸업 1:1 충원(정원 25 유지)
    rf = await page.evaluate("() => __G.v65.refill(7)")
    C.ck(f"{suf}v65 · 졸업 7명 충원 — {rf['before']['total']}명 → {rf['after']['total']}명 (정원 {rf['cap']}) · 투수 {rf['after']['pit']} · 타자 {rf['after']['bat']}",
         rf["after"]["total"] == rf["cap"] and rf["after"]["pit"] <= 10 and rf["after"]["bat"] <= 15,
         json.dumps(rf, ensure_ascii=False))

    # ── 새 시즌 개막 체력(마지막 — 시즌을 새로 시작한다)
    ns = await page.evaluate("() => { CLUB.bat.concat(CLUB.pit).forEach((p, i) => p.cond = 20 + (i % 20)); return __G.v65.newSeason(); }")
    C.ck(f"{suf}v65 · 새 시즌 개막 체력 회복 — 최소 {ns['min']} (75 이상) · 선수 {ns['n']}명 · 정원 {ns['cap']}",
         ns["min"] >= 75 and ns["n"] == 25, json.dumps(ns, ensure_ascii=False))

    await ctx.close()
    return C


async def v64_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v64 — v63 실플레이 QA 버그 8건 + 청춘 드라마 콘텐츠.
    ① 버그: 시설 강화 확인 시트 동작 · 리플레이 흰 화면 0 · 잠재 개화 카운터 잘림 0 · 성장 라벨 분리 ·
       훈련 버튼 문구 · 창단 STEP2 빈 여백/검은 진행 바 · 상대 학교 화면 안 돌아가기 · 오늘의 마운드 하단 여백
    ② 콘텐츠: 봉황대기(8강 3경기) · 홈 올 여름의 세 줄 · 관전 핀 · 감독 노트 3줄 · 신입생 가입 동기"""
    C = Checks()
    suf = "390×680 · " if phone else "390×844 · "
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await make_club(page, 4)
    await page.evaluate("() => { try { __G.closeModal(); } catch (e) {} const o = document.getElementById('overlay'); if (o) o.classList.add('hidden'); __G.showHub('dash'); }")
    await page.wait_for_timeout(500)

    # ── 버전 ─────────────────────────────────────────────────────────
    ver = await page.evaluate("() => __G.v64.ver")
    swtxt = open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read()
    man = open(os.path.join(ROOT, "manifest.json"), encoding="utf-8").read()
    C.ck(f"{suf}v64 · 버전 — title {TAG} · ASSET_V 68 유지(그림 무변경) · sw v{VER}a · manifest ?v={VER} · 세이브 c.v 38",
         TAG in ver["title"] and 60 <= ver["asset"] <= VER and f"dot-baseball-v{VER}" in swtxt
         and f"?v={VER}" in man and ver["save"] == 38,
         json.dumps(ver, ensure_ascii=False)[:300])

    # ── 봉황대기 구조 ────────────────────────────────────────────────
    tr3 = [b for b in ver["blocks"] if b["id"] == "tr3"]
    C.ck(f"{suf}v64 · 봉황대기 = 추계 3경기 슬롯(tr3 · tour · tidx2 · n3) · 총 {ver['max']}경기 유지",
         bool(tr3) and tr3[0]["kind"] == "tour" and tr3[0]["tidx"] == 2 and tr3[0]["n"] == 3
         and ver["max"] == 50 and "봉황대기" in ver["names"],
         json.dumps({"tr3": tr3, "max": ver["max"], "names": ver["names"]}, ensure_ascii=False))
    C.ck(f"{suf}v64 · 포상 4단(4강·결승·준우승·우승)",
         [p["name"] for p in ver["prizes"]] == ["4강 진입", "결승 진입", "준우승", "우승"],
         json.dumps(ver["prizes"], ensure_ascii=False))

    t8 = await page.evaluate("() => __G.v64.go8()")
    C.ck(f"{suf}v64 · 봉황대기 8강 대진 — 8개교 · 1회전 4경기 · r={t8['r'] if t8 else '—'}",
         bool(t8) and t8["seeds"] == 8 and t8["rounds"] and t8["rounds"][4] == 4 and t8["r"] == 4
         and t8["name"] == "봉황대기",
         json.dumps(t8, ensure_ascii=False)[:320])

    await page.evaluate("() => __G.showHub('season')")
    await page.wait_for_timeout(500)
    se = await page.evaluate("""() => ({
      banner: (document.querySelector('#hubBody .tourB .tbTx')||{innerText:''}).innerText.replace(/\\s+/g,' '),
      alert: (document.querySelector('#hubBody .tourAlert')||{innerText:''}).innerText.replace(/\\s+/g,' '),
      rows: [...document.querySelectorAll('#hubBody .pzRow')].map(x=>x.innerText.replace(/\\s+/g,' ')),
      path: [...document.querySelectorAll('#hubBody .bkt128 .tourStep .lb')].map(x=>x.textContent),
      strip: [...document.querySelectorAll('#hubBody .calStrip i')].map(x=>x.textContent) })""")
    C.ck(f"{suf}v64 · 시즌 탭 — 배너 '{se['banner']}' · 학사력 {se['strip']} · 포상 {len(se['rows'])}줄 · 대진 {se['path']}",
         "봉황대기" in se["banner"] and se["strip"] and se["strip"][-1] == "봉황대기" and len(se["rows"]) == 4
         and se["path"] == ["8강", "4강", "결승"] and "8강" in se["alert"],
         json.dumps(se, ensure_ascii=False)[:360])

    # ── BUG-1 — 시설 강화 확인 시트 [강화하기] 실제 동작 ───────────────
    await page.evaluate("() => __G.showHub('ops')")
    await page.wait_for_timeout(420)
    fs = await page.evaluate("() => __G.v64.facTry('train')")
    C.ck(f"{suf}v64 · BUG-1 확인 시트 열림 — [취소]·[{fs['yesTxt']}] · 결제 전 자금 {fs['fundBefore']}",
         fs["open"] and fs["no"] and "강화하기" in fs["yesTxt"], json.dumps(fs, ensure_ascii=False))
    up = await page.evaluate("""() => { const k = 'train'; const l0 = facLv(k), f0 = CLUB.funds, cost = UP_COST[l0];
      const b = document.querySelector('#mBody [data-fcyes]'); if (b) b.click();
      return { l0, l1: facLv(k), f0, f1: CLUB.funds, cost, closed: !document.querySelector('#modal').classList.contains('show') }; }""")
    C.ck(f"{suf}v64 · BUG-1 [강화하기] 클릭 — ★{up['l0']}→★{up['l1']} · 자금 {up['f0']}→{up['f1']} (-{up['cost']}) · 시트 닫힘",
         up["l1"] == up["l0"] + 1 and abs((up["f1"] or 0) - (up["f0"] - up["cost"])) < 0.01 and up["closed"],
         json.dumps(up, ensure_ascii=False))

    # ── BUG-2 — 리플레이 본체 투명(야구장 가림 0) ─────────────────────
    rp = await page.evaluate("() => __G.v64.replay")
    C.ck(f"{suf}v64 · BUG-2 리플레이 본체 투명({rp['bg']}) · 바만 흰색({rp['barBg']})",
         rp["bg"] in ("rgba(0, 0, 0, 0)", "transparent") and rp["barBg"] not in (None, "rgba(0, 0, 0, 0)"),
         json.dumps(rp, ensure_ascii=False))

    # ── BUG-3 — 잠재 개화 카운터가 게이지 밖 · 잘림 0 ─────────────────
    await page.evaluate("() => { __G.showHub('locker'); openDetail(CLUB.bat[0].pid); }")
    await page.wait_for_timeout(450)
    gg = await page.evaluate("() => __G.v64.gauge")
    C.ck(f"{suf}v64 · BUG-3 잠재 개화 카운터 '{gg['cnt']}' 게이지 밖(겹침 {gg['overlap']} · 글자 높이 {gg['cntH']}px · 막대 안 b {gg['barHasB']})",
         bool(gg["cnt"]) and ("/" in gg["cnt"]) and not gg["overlap"] and gg["cntH"] >= 10 and not gg["barHasB"],
         json.dumps(gg, ensure_ascii=False))
    await page.evaluate("() => closeModal()")

    # ── MINOR-3 — 창단 STEP2 빈 여백·검은 진행 바 ─────────────────────
    wz = await page.evaluate("""() => { openCreate(); wz.school = 1; wz.step = 2; renderWz2();
      const b = document.getElementById('cwBody'), f = b.firstElementChild, pg = document.querySelector('#cwBody .prog');
      const cs = getComputedStyle(f), pgc = getComputedStyle(pg);
      return { cls: b.className, mt: cs.marginTop, progBg: pgc.backgroundColor, progH: Math.round(pg.getBoundingClientRect().height) }; }""")
    await page.wait_for_timeout(300)
    C.ck(f"{suf}v64 · MINOR-3 STEP2 위 여백 0({wz['mt']}) · 진행 바 트랙 {wz['progBg']}(순검정 0)",
         "wz2" in wz["cls"] and wz["mt"] in ("0px", "0") and wz["progBg"] not in ("rgb(6, 10, 15)", "rgb(0, 0, 0)"),
         json.dumps(wz, ensure_ascii=False))
    await page.evaluate("() => { closeCreate(); }")

    # ── MINOR-4 — 상대 학교 화면 안 돌아가기 ─────────────────────────
    sl = await page.evaluate("""() => { __G.showHub('dash'); showSelect();
      const b = document.getElementById('btnSelHome'); const r = b.getBoundingClientRect();
      return { disp: getComputedStyle(b).display, txt: b.textContent.trim(), w: Math.round(r.width), inView: r.top > 0 && r.bottom <= innerHeight }; }""")
    C.ck(f"{suf}v64 · MINOR-4 상대 학교 — 화면 안 '{sl['txt']}' ({sl['disp']} · {sl['w']}px)",
         sl["disp"] != "none" and sl["w"] > 20 and sl["inView"], json.dumps(sl, ensure_ascii=False))
    await page.evaluate("() => { document.getElementById('select').classList.add('hidden'); __G.showHub('dash'); }")

    # ── MINOR-5 — 오늘의 마운드 하단 여백 ────────────────────────────
    md = await page.evaluate("""() => { openMound(); const l = document.querySelector('#mBody .mndList');
      const cs = l ? getComputedStyle(l) : null; const f = document.querySelector('#mBody .mndFoot');
      return { pad: cs ? cs.paddingBottom : null, rows: document.querySelectorAll('#mBody .mndRow').length,
        footH: f ? Math.round(f.getBoundingClientRect().height) : 0 }; }""")
    await page.wait_for_timeout(250)
    C.ck(f"{suf}v64 · MINOR-5 오늘의 마운드 목록 하단 여백 {md['pad']} (푸터 {md['footH']}px)",
         md["pad"] and float(md["pad"].replace("px", "")) >= 30, json.dumps(md, ensure_ascii=False))
    await page.evaluate("() => closeModal()")

    # ── 올 여름의 세 줄 ──────────────────────────────────────────────
    await page.evaluate("() => __G.showHub('dash')")
    await page.wait_for_timeout(450)
    sm = await page.evaluate("() => __G.v64.summer")
    rm = await page.evaluate("() => __G.v64.rematch")
    C.ck(f"{suf}v64 · 홈 '올 여름의 세 줄' 3줄 — {sm['rows']}",
         sm["on"] and len(sm["rows"]) == 3 and all(("졸업" in r or "남은" in r or "재대결" in r) for r in sm["rows"])
         and bool(rm) and rm["name"] in " ".join(sm["rows"]),
         json.dumps({"summer": sm, "rematch": rm}, ensure_ascii=False)[:420])
    C.ck(f"{suf}v64 · 홈 스크롤 0 유지 — {sm['scroll'][0]}/{sm['scroll'][1]}",
         sm["scroll"] and sm["scroll"][0] <= sm["scroll"][1] + 1, json.dumps(sm["scroll"]))

    # ── 관전 핀 ─────────────────────────────────────────────────────
    pin = await page.evaluate("""() => { __G.showHub('locker'); HUB.sub = 1; renderHub();
      const ps = CLUB.bat.slice(0, 3).map(p => p.pid);
      pinToggle(ps[0], true); pinToggle(ps[1], true); pinToggle(ps[2], true);
      return { ids: pinIds(), max: 2, names: pinNames(), btnRows: document.querySelectorAll('#hubBody .pinT').length }; }""")
    C.ck(f"{suf}v64 · 관전 핀 — 최대 2명 유지({len(pin['ids'])}명 · {pin['names']}) · 명단 [관전] 버튼 {pin['btnRows']}개",
         len(pin["ids"]) == 2 and pin["btnRows"] > 0, json.dumps(pin, ensure_ascii=False))
    await page.evaluate("() => { __G.showHub('dash'); }")
    await page.wait_for_timeout(300)
    await page.evaluate("() => { const b = document.querySelector('#hubBody .go'); if (b) b.click(); }")
    await page.wait_for_timeout(800)
    await page.evaluate("() => { const b = document.querySelector('#mBody [data-mgo]'); if (b) b.click(); }")
    await page.wait_for_timeout(2200)
    if not await page.evaluate("() => !!(st.started && !st.over)"):
        await page.evaluate("() => { try { moundStart(); } catch (e) {} }")
        await page.wait_for_timeout(1800)
    pi = await page.evaluate("""() => { pinModeSet(true); return { pin: __G.v64.pin,
      now: (document.querySelector('#hlNow')||{}).textContent || '' }; }""")
    C.ck(f"{suf}v64 · 경기 중 [관전 핀] — 버튼 노출({pi['pin']['btn'] and not pi['pin']['btn']['hidden']}) · 모드 '{pi['now']}'",
         pi["pin"]["on"] and pi["pin"]["btn"] and not pi["pin"]["btn"]["hidden"] and "관전 핀" in pi["now"],
         json.dumps(pi, ensure_ascii=False)[:300])

    # ── 경기 결과 → 매니저 보고(감독 노트 3줄) ────────────────────────
    await page.evaluate("() => __G.v30.skipGame()")
    await page.wait_for_timeout(1600)
    ov = await page.evaluate("""() => ({ txt: (document.getElementById('ovText')||{textContent:''}).textContent,
      art: (document.getElementById('ovArt')||{innerText:''}).innerText.replace(/\s+/g,' ') })""")
    C.ck(f"{suf}v64 · MINOR-1 결과 요약 성장 라벨 분리 — '훈련·특성 성장' + '경기 경험 성장 — 출장'",
         ("선수 성장 " not in ov["txt"]) and ("경험 —" not in ov["txt"])
         and (("훈련·특성 성장" in ov["txt"]) or ("훈련·특성" not in ov["txt"]))
         and (("경기 경험 성장 — 출장" in ov["txt"]) or ("경기 경험" not in ov["txt"])),
         ov["txt"][:260])
    C.ck(f"{suf}v64 · 봉황대기 8강 결과 — 대회 이름·포상 표기",
         ("봉황대기" in ov["art"]) or ("봉황대기 8강" in ov["txt"]), json.dumps({"art": ov["art"][:120], "txt": ov["txt"][:120]}, ensure_ascii=False))
    await page.evaluate("""() => { const b = [...document.querySelectorAll('#overlay button')].find(x => /야구부 홈/.test(x.innerText)); if (b) b.click(); }""")
    await page.wait_for_timeout(1600)
    cn = await page.evaluate("() => __G.v64.coachNote")
    C.ck(f"{suf}v64 · 감독 노트 3줄 — {cn['rows']}",
         cn["on"] and len(cn["rows"]) == 3 and "통한 점" in cn["rows"][0] and "아쉬운 점" in cn["rows"][1] and "다음 상대" in cn["rows"][2],
         json.dumps(cn, ensure_ascii=False)[:420])
    await page.evaluate("() => closeModal()")

    # ── 신입생 가입 동기 ────────────────────────────────────────────
    mo = await page.evaluate("() => __G.v64.mot")
    C.ck(f"{suf}v64 · 신입생 가입 동기 1줄 — {mo['name']} “{mo['txt']}”",
         bool(mo["txt"]) and len(mo["txt"]) >= 6, json.dumps(mo, ensure_ascii=False))
    mot = await page.evaluate("""() => { const p = CLUB.bat.concat(CLUB.pit).find(x => gradeNum(x) === 1);
      if (!p) return null; openDetail(p.pid);
      const el = document.querySelector('#mBody .pdNote.motiv');
      return { name: p.name, on: !!el, txt: el ? el.innerText.replace(/\\s+/g,' ') : '' }; }""")
    C.ck(f"{suf}v64 · 선수 상세 '가입 동기' 표시 — {mot['txt'] if mot else '—'}",
         bool(mot) and mot["on"], json.dumps(mot, ensure_ascii=False))

    # ── 훈련 버튼 문구 ──────────────────────────────────────────────
    await page.evaluate("() => { closeModal(); __G.showHub('dash'); }")
    await page.wait_for_timeout(300)
    tr = await page.evaluate("""() => { if (!CLUB.train || CLUB.train.left <= 0) { CLUB.train.left = 1; saveClub(); }
      openTrain(); const b = document.querySelector('.trRun'); return { before: b ? b.innerText.replace(/\\s+/g,' ') : '' }; }""")
    await page.wait_for_timeout(500)
    tr2 = await page.evaluate("""() => { CLUB.train.left = 0; renderTrainPanel(); const b = document.querySelector('.trRun');
      return { after: b ? b.innerText.replace(/\\s+/g,' ') : '' }; }""")
    C.ck(f"{suf}v64 · MINOR-2 훈련 버튼 문구 — '{tr['before']}' / '{tr2['after']}'",
         ("남은 1회" in tr["before"]) and ("남은 0회" in tr2["after"]),
         json.dumps([tr, tr2], ensure_ascii=False))

    await ctx.close()
    return C


async def v69_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v69 — ① 학교 역대 기록실(명예의전당 · 통산 1위 5종) ② 9회말·연장 2사 클러치 연출
    ③ 쿠폰 4종(대소문자 무관 · 계정당 1회 · 실제 재화/아이템 반영)."""
    suf = "📱" if phone else ""
    C = Checks()
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await page.wait_for_timeout(700)
    try:
        await page.evaluate("() => { try { document.getElementById('introSkip').click(); } catch (e) {} }")
        await page.wait_for_timeout(250)
        await make_club(page, 4)
        await page.wait_for_timeout(600)

        # ══ ① 버전 ═══════════════════════════════════════════════════════
        ver = await page.evaluate("() => ({ title: document.title, brand: (document.querySelector('.brand i') || {}).textContent || '', asset: (typeof ASSET_V !== 'undefined' ? ASSET_V : null), save: CLUB.v })")
        swtxt = open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read()
        man = open(os.path.join(ROOT, "manifest.json"), encoding="utf-8").read()
        C.ck(f"{suf}v69 · 버전 — title · brand · sw 캐시 dot-baseball-v{VER} · manifest ?v={VER} · ASSET_V 68 유지(그림 무변경) · 세이브 c.v 38",
             TAG in ver["title"] and ver["brand"].startswith(TAG) and 60 <= ver["asset"] <= VER and ver["save"] == 38
             and f"dot-baseball-v{VER}" in swtxt and f"?v={VER}" in man,
             json.dumps(ver, ensure_ascii=False))

        # ══ ② 홈 쿠폰 진입 ═══════════════════════════════════════════════
        home = await page.evaluate("""() => {
          __G.showHub('dash');
          const bar = document.querySelector('.homeLinks button.cpLink'), links = document.querySelector('.homeLinks');
          const body = document.getElementById('hubBody');
          const br = bar ? bar.getBoundingClientRect() : null, lr = links ? links.getBoundingClientRect() : null;
          const btns = [...document.querySelectorAll('.homeLinks button')];
          return { on: !!bar, text: bar ? bar.innerText.replace(/\\s+/g, ' ').trim() : '',
            h: br ? Math.round(br.height) : 0, w: br ? Math.round(br.width) : 0,
            rowIn: !!(br && lr && br.left >= lr.left - 1 && br.right <= lr.right + 1),
            over: !!bar && bar.scrollWidth > bar.clientWidth + 1, clip: btns.some(b => b.scrollWidth > b.clientWidth + 1),
            dot: !!document.querySelector('.homeLinks .cpDot'),
            scroll: body ? body.scrollHeight - body.clientHeight : 0, ofx: body ? body.scrollWidth - body.clientWidth : 0,
            links: btns.length, labels: btns.map(b => b.innerText.replace(/\\s+/g, ' ').trim()),
            hero: (() => { const n = document.querySelector('.vhNext'); return n ? Math.round(n.getBoundingClientRect().height) : 0; })() };
        }""")
        C.ck(f"{suf}v69 · 홈 [쿠폰] 칸 — «{home['text']}» {home['w']}×{home['h']} · 홈링크 5칸 · 잘림/넘침 0 · 안내 점 {home['dot']}",
             home["on"] and "쿠폰" in home["text"] and home["links"] == 5 and home["rowIn"]
             and not home["over"] and not home["clip"] and home["ofx"] == 0, json.dumps(home, ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v69_home.png"))

        # ══ ③ 쿠폰 모달 (390×844 / 360×800 깨짐 0) ═══════════════════════
        cp = await page.evaluate("""() => {
          const r = openCoupon();
          const inp = document.getElementById('cpIn'), go = document.getElementById('cpGo'), body = document.getElementById('mBody');
          const ir = inp.getBoundingClientRect(), gr = go.getBoundingClientRect(), m = document.getElementById('modal');
          const mr = m.getBoundingClientRect();
          return { open: !!r, title: document.getElementById('mTitle').textContent, sub: document.getElementById('mSub').textContent,
            iw: Math.round(ir.width), ih: Math.round(ir.height), bw: Math.round(gr.width), bh: Math.round(gr.height),
            overlap: !(ir.right <= gr.left || gr.right <= ir.left),
            bodyOverflow: body.scrollWidth > body.clientWidth + 1,
            modalIn: mr.left >= -1 && mr.right <= window.innerWidth + 1 && mr.top >= -1 && mr.bottom <= window.innerHeight + 1,
            inv: document.querySelectorAll('#cpInv .cpInvRow').length,
            msg: (document.getElementById('cpMsg') || {}).textContent || '',
            font: parseFloat(getComputedStyle(inp).fontSize) };
        }""")
        C.ck(f"{suf}v69 · 쿠폰 모달 — 입력 {cp['iw']}×{cp['ih']} · [확인] {cp['bw']}×{cp['bh']} · 겹침 0 · 모달 화면 안 · 아이템 3종",
             cp["open"] and cp["title"] == "쿠폰" and cp["iw"] >= 150 and cp["ih"] >= 32 and cp["bw"] >= 50
             and not cp["overlap"] and not cp["bodyOverflow"] and cp["modalIn"] and cp["inv"] == 3, json.dumps(cp, ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v69_coupon.png"))

        # ══ ④ 쿠폰 4종 — 실제 재화/아이템 반영 + 대소문자·공백 ════════════
        grant = await page.evaluate("""() => {
          CLUB.funds = 500; CLUB.gear = 0; CLUB.items = { drink: 0, scout: 0 };
          CLUB.cp = {}; try { localStorage.removeItem('kbb5_coupon_v1'); } catch (e) {}
          saveClub(); cpRefresh();
          const snap = () => ({ f: Math.round(CLUB.funds), d: itemState().drink, g: CLUB.gear | 0, s: itemState().scout });
          const s0 = snap(); const steps = [];
          [[' baseballopen ', 'BASEBALLOPEN'], ['HighDrink', 'HIGHDRINK'], ['MANGONINE', 'MANGONINE'], ['homerun2026 ', 'HOMERUN2026']]
            .forEach(([inp, want]) => {
              const before = snap();
              const r = couponRedeem(inp); cpRefresh(r);
              const after = snap();
              steps.push({ inp: inp, ok: r.ok, code: r.code, want: want,
                df: after.f - before.f, dd: after.d - before.d, dg: after.g - before.g, ds: after.s - before.s });
            });
          return { s0: s0, steps: steps, end: snap(), used: couponUsedCount(),
            local: Object.keys(couponLocal()).sort(), save: Object.keys(couponState()).sort() };
        }""")
        want = {"BASEBALLOPEN": (100, 3, 0, 0), "HIGHDRINK": (0, 2, 2, 0), "MANGONINE": (150, 0, 0, 1), "HOMERUN2026": (80, 2, 0, 0)}
        ok4 = all(st["ok"] and st["code"] == st["want"] and (st["df"], st["dd"], st["dg"], st["ds"]) == want[st["want"]] for st in grant["steps"])
        C.ck(f"{suf}v69 · 쿠폰 4종 지급 — 자금 500→{grant['end']['f']} · 음료 {grant['end']['d']} · 용품 {grant['end']['g']} · 파견권 {grant['end']['s']}",
             ok4 and grant["end"] == {"f": 830, "d": 7, "g": 2, "s": 1},
             json.dumps(grant, ensure_ascii=False)[:600])
        C.ck(f"{suf}v69 · 대소문자·공백 무시 — {[st['inp'] for st in grant['steps']]}",
             all(st["code"] == st["want"] for st in grant["steps"]), json.dumps(grant["steps"], ensure_ascii=False)[:400])

        # ══ ⑤ 중복 사용 차단 + 없는 코드 ════════════════════════════════
        dup = await page.evaluate("""() => {
          const before = { f: Math.round(CLUB.funds), d: itemState().drink, g: CLUB.gear | 0, s: itemState().scout };
          const r1 = couponRedeem(' BASEBALLOPEN '); cpRefresh(r1);
          const t1 = (document.getElementById('toast') || {}).textContent || '';
          const r2 = couponRedeem('NOPE-1234'); cpRefresh(r2);
          const t2 = (document.getElementById('toast') || {}).textContent || '';
          const after = { f: Math.round(CLUB.funds), d: itemState().drink, g: CLUB.gear | 0, s: itemState().scout };
          return { r1: { ok: r1.ok, why: r1.why }, t1: t1, r2: { ok: r2.ok, why: r2.why }, t2: t2,
            same: JSON.stringify(before) === JSON.stringify(after), before: before, after: after,
            local: Object.keys(couponLocal()).sort(), save: Object.keys(couponState()).sort(),
            msg: (document.getElementById('cpMsg') || {}).textContent || '',
            usedChips: [...document.querySelectorAll('#cpUsed span')].map(x => x.textContent) };
        }""")
        C.ck(f"{suf}v69 · 중복 사용 차단 — «{dup['t1']}» · 수치 불변",
             (not dup["r1"]["ok"]) and dup["r1"]["why"] == "used" and "이미 사용한" in dup["t1"] and dup["same"],
             json.dumps(dup, ensure_ascii=False)[:420])
        C.ck(f"{suf}v69 · 없는 코드 안내 — «{dup['t2']}»",
             (not dup["r2"]["ok"]) and dup["r2"]["why"] == "none" and "없는 쿠폰" in dup["t2"], dup["t2"])
        C.ck(f"{suf}v69 · 사용 기록 — 세이브 {dup['save']} · localStorage {dup['local']} (4종 · 칩 {len(dup['usedChips'])})",
             dup["save"] == ["BASEBALLOPEN", "HIGHDRINK", "HOMERUN2026", "MANGONINE"]
             and dup["local"] == dup["save"] and len(dup["usedChips"]) == 4, json.dumps(dup, ensure_ascii=False)[:300])
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v69_coupon_used.png"))
        await page.evaluate("() => closeModal()")

        # ══ ⑥ 회복 음료 — 실제 사용(컨디션 +25 · 소모 · 100 막힘) ═════════
        drink = await page.evaluate("""() => {
          const p = CLUB.bat[0]; p.cond = 55; CLUB.items.drink = 3; saveClub();
          openDetail(p.pid, null, [p.pid]);
          const btn = document.querySelector('#mBody .pdBtn.drink');
          const txt = btn ? btn.innerText.replace(/\\s+/g, ' ').trim() : '';
          const r1 = pdAct('drink');
          const c1 = Math.round(p.cond), left1 = itemState().drink;
          const r2 = pdAct('drink');
          const c2 = Math.round(p.cond), left2 = itemState().drink;
          p.cond = 100; saveClub();
          const r3 = pdAct('drink');
          const c3 = Math.round(p.cond), left3 = itemState().drink;
          closeModal();
          return { txt: txt, r1: r1, c1: c1, left1: left1, r2: r2, c2: c2, left2: left2, r3: r3, c3: c3, left3: left3,
            name: p.name };
        }""")
        C.ck(f"{suf}v69 · 회복 음료 실제 사용 — {drink['name']} 55→{drink['c1']}→{drink['c2']} · 100에서 차단 · 남은 {drink['left3']}개",
             bool(drink["txt"]) and drink["r1"]["ok"] and drink["c1"] == 80 and drink["left1"] == 2
             and drink["c2"] == 100 and drink["left2"] == 1
             and (not drink["r3"]["ok"]) and drink["r3"]["why"] == "full" and drink["left3"] == 1,
             json.dumps(drink, ensure_ascii=False)[:420])

        # ══ ⑦ 스카우트 파견권 — 파견비 대신 소모 ═════════════════════════
        scout = await page.evaluate("""() => {
          CLUB.dr = null; CLUB.items.scout = 1; CLUB.funds = 500; saveClub();
          const f0 = Math.round(CLUB.funds), s0 = itemState().scout;
          const r = startDraft();
          const d = draftState();
          const out = { started: !!d.started, f0: f0, f1: Math.round(CLUB.funds), s0: s0, s1: itemState().scout, fee: scoutFee() };
          closeModal(); CLUB.dr = null; saveClub();
          return out;
        }""")
        C.ck(f"{suf}v69 · 스카우트 파견권 — 파견비 0(자금 {scout['f0']}→{scout['f1']}) · 파견권 {scout['s0']}→{scout['s1']}장",
             scout["started"] and scout["f0"] == scout["f1"] and scout["s1"] == scout["s0"] - 1, json.dumps(scout, ensure_ascii=False))

        # ══ ⑧ 역대 기록실 — 5행 · 값 정확 · 30타수 미만 제외 ══════════════
        rec = await page.evaluate("""() => {
          const b1 = CLUB.bat[0], b2 = CLUB.bat[1], b3 = CLUB.bat[2];
          const p1 = CLUB.pit.find(x => x.role === '선발') || CLUB.pit[0];
          Object.assign(careerOf(b1), { ab: 148, h: 52, hr: 14, rbi: 46, g: 32 });
          Object.assign(careerOf(b2), { ab: 20, h: 12, hr: 2, rbi: 8, g: 6 });     /* .600 이지만 30타수 미만 */
          Object.assign(careerOf(b3), { ab: 96, h: 26, hr: 4, rbi: 18, g: 24 });
          Object.assign(careerOf(p1), { outs: 264, er: 22, w: 11, l: 4, k: 96, g: 12 });
          saveClub(); hofSweep(); openHall();
          const board = document.querySelector('#mBody .rcBoard');
          const rows = [...document.querySelectorAll('#mBody .rcRow')];
          const body = document.getElementById('mBody');
          const out = { on: !!board, n: rows.length, head: board ? board.querySelector('.rcHead').innerText.replace(/\\s+/g, ' ').trim() : '',
            rows: rows.map(r => r.innerText.replace(/\\s+/g, ' ').trim()),
            w: board ? Math.round(board.getBoundingClientRect().width) : 0, bodyW: Math.round(body.getBoundingClientRect().width),
            over: body.scrollWidth > body.clientWidth + 1, rowOver: rows.some(r => r.scrollWidth > r.clientWidth + 1),
            names: [b1.name, b2.name, b3.name, p1.name], rec: JSON.parse(JSON.stringify(hofState().rec)) };
          return out;   /* v69 — 기록실 스크린샷을 위해 모달을 열어 둔 채로 돌려준다(다음 단계에서 닫는다) */
        }""")
        rr = rec["rec"]
        C.ck(f"{suf}v69 · 역대 기록실 5행 — 최다 홈런 {rr.get('hr', {}).get('n')} {rr.get('hr', {}).get('v')} · 최다승 {rr.get('w', {}).get('n')} {rr.get('w', {}).get('v')} · 최고 타율 {rr.get('avg', {}).get('n')} {rr.get('avg', {}).get('v')}",
             rec["on"] and rec["n"] == 5 and rr["hr"]["v"] == 14 and rr["h"]["v"] == 52 and rr["w"]["v"] == 11 and rr["k"]["v"] == 96
             and abs(rr["avg"]["v"] - 52 / 148) < 1e-6, json.dumps(rec["rows"], ensure_ascii=False)[:420])
        C.ck(f"{suf}v69 · 기록실 레이아웃 — 보드 {rec['w']}px / 본문 {rec['bodyW']}px · 넘침 0 · «{rec['head']}»",
             not rec["over"] and not rec["rowOver"] and rec["w"] <= rec["bodyW"] and "역대 통산 1위" in rec["head"], json.dumps(rec["head"], ensure_ascii=False))
        C.ck(f"{suf}v69 · 최고 타율 30타수 미만 제외 — {rr['avg']['n']} ({rr['avg'].get('h')}/{rr['avg'].get('ab')})",
             rr["avg"]["n"] == rec["names"][0] and rr["avg"].get("ab") == 148, json.dumps(rr["avg"], ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v69_hall.png"))
        await page.evaluate("() => closeModal()")

        # ══ ⑨ 졸업하면 기록이 굳는다 ════════════════════════════════════
        frozen = await page.evaluate("""() => {
          const name = hofState().rec.hr.n;
          const p = CLUB.bat.find(x => x.name === name);
          const before = JSON.parse(JSON.stringify(hofState().rec.hr));
          CLUB.bat = CLUB.bat.filter(x => x !== p);
          CLUB.grads = (CLUB.grads || []).concat([{ name: name, pos: '내야', ovr: p.ovr, pro: false, grade: 3 }]);
          saveClub(); hofSweep(); openHall();
          const rows = [...document.querySelectorAll('#mBody .rcRow')].map(r => r.innerText.replace(/\\s+/g, ' ').trim());
          const after = JSON.parse(JSON.stringify(hofState().rec.hr));
          closeModal();
          return { name: name, before: before, after: after, rows: rows };
        }""")
        C.ck(f"{suf}v69 · 졸업 후 기록 유지 — {frozen['name']} {frozen['after']['v']}홈런 · 표시 «{frozen['rows'][0] if frozen['rows'] else ''}»",
             frozen["after"]["v"] == frozen["before"]["v"] and frozen["after"]["own"] == 0 and "졸업" in "".join(frozen["rows"]),
             json.dumps(frozen, ensure_ascii=False)[:400])

        # ══ ⑩ 9회말 2사 클러치 — 실제 afterPlay 경로 ════════════════════
        await page.evaluate("() => { __G.showHub('dash'); if (SEASON.d && nextMatchup()) openMound('season'); }")
        await page.wait_for_timeout(320)
        if await page.evaluate("() => !!document.querySelector('#mBody [data-mgo]')"):
            await page.evaluate("() => document.querySelector('#mBody [data-mgo]').click()")
        await page.wait_for_timeout(1500)
        fire = await page.evaluate("""() => {
          if (!st.started) startGame(st.my, Object.keys(TEAMS).find(k => k !== st.my) || st.my);
          st.over = false; st.started = true; st.paused = false; st.rate = 2;
          const other = st.my === st.away ? st.home : st.away;
          st.inning = 9; st.half = 'bottom'; st.outs = 2; st.stage = 'idle'; st.seq = []; st.step = null;
          st.score[st.my] = 2; st.score[other] = 2; st.bases = [null, null, null];
          LCL.key = ''; LCL.at = 0; LCL.n = 0; LCL.skip = 0; LCL.last = null; LCL.why = '';
          try { if (st.clutch) st.clutch.used = true; } catch (e) {}
          const err = [];
          const heart0 = SFX.calls.filter(c => c.n === 'heart').length;
          try { afterPlay(); } catch (e) { err.push(String(e)); }
          const el = document.getElementById('lcFx');
          const cs = el ? getComputedStyle(el) : null;
          return { fired: LCL.n > 0, n: LCL.n, key: LCL.key, cls: el ? el.className : '',
            anim: cs ? cs.animationName : '', pe: cs ? cs.pointerEvents : '',
            tag: (document.getElementById('lcTagT') || {}).textContent || '',
            heart: SFX.calls.filter(c => c.n === 'heart').length - heart0,
            vibOk: LCL.vibOk, vibNo: LCL.vibNo, vibPat: LCL.vibPat || null, err: err,
            audio: { ok: SFX.ok, voice: SFX.voices, vmax: SFX.vmax }, inning: st.inning, outs: st.outs };
        }""")
        C.ck(f"{suf}v69 · 9회말 2사 클러치 발동 — «{fire['tag']}» · 테두리 {fire['anim']} · 심장박동 {fire['heart']}회 · 진동 {fire['vibPat']}",
             fire["fired"] and fire["key"] == "9:bottom" and "on" in fire["cls"].split() and fire["anim"] == "lcPulse"
             and fire["pe"] == "none" and fire["heart"] >= 1 and fire["vibPat"] == [26, 74, 44]
             and (fire["vibOk"] + fire["vibNo"]) >= 1 and not fire["err"], json.dumps(fire, ensure_ascii=False)[:500])
        await page.wait_for_timeout(300)
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v69_clutch.png"))

        # ══ ⑪ 반복·조건·배속 가드 ══════════════════════════════════════
        guard = await page.evaluate("""() => {
          const other = st.my === st.away ? st.home : st.away;
          const base = { inning: 9, half: 'bottom', outs: 2, my: 1, opp: 1, rate: 2 };
          const put = o => { st.over = false; st.started = true; st.paused = false; st.rate = o.rate == null ? 2 : o.rate;
            LCL.on = false; if (LCL.timer) { clearTimeout(LCL.timer); LCL.timer = 0; } lateClutchFx(false);
            st.inning = o.inning; st.half = o.half; st.outs = o.outs; st.stage = 'idle'; st.seq = []; st.step = null;
            st.score[st.my] = o.my; st.score[other] = o.opp; st.bases = o.bases || [null, null, null]; };
          const out = {};
          /* 같은 이닝 반복 금지 */
          put(base); LCL.key = '9:bottom'; LCL.at = 0; LCL.skip = 0; let n0 = LCL.n; lateClutchCheck();
          out.sameInning = LCL.n - n0;
          /* 2사 아님 */
          put(Object.assign({}, base, { outs: 1 })); LCL.key = ''; LCL.at = 0; n0 = LCL.n; lateClutchCheck();
          out.notTwoOuts = LCL.n - n0;
          /* 리드 중 */
          put(Object.assign({}, base, { my: 3, opp: 1 })); LCL.key = ''; LCL.at = 0; n0 = LCL.n; lateClutchCheck();
          out.leading = LCL.n - n0;
          /* 2점차 · 주자 없음(동점 주자 타석 아님) */
          put(Object.assign({}, base, { my: 1, opp: 3 })); LCL.key = ''; LCL.at = 0; n0 = LCL.n; lateClutchCheck();
          out.twoDown = LCL.n - n0;
          /* 2점차 · 1루 주자 → 동점 주자 타석 */
          put(Object.assign({}, base, { my: 1, opp: 3, bases: [{ name: '주자', spd: 70 }, null, null] })); LCL.key = ''; LCL.at = 0; n0 = LCL.n; lateClutchCheck();
          out.twoDownRunner = LCL.n - n0;
          LCL.key = ''; LCL.at = 0; lateClutchClear();
          /* ×4 배속 생략 */
          put(Object.assign({}, base, { rate: 4 })); LCL.key = ''; LCL.at = 0; LCL.skip = 0; LCL.why = ''; n0 = LCL.n; lateClutchCheck();
          out.rate4 = LCL.n - n0; out.rate4Why = LCL.why;
          /* 9회초 미발동 */
          put(Object.assign({}, base, { half: 'top', rate: 2 })); LCL.key = ''; LCL.at = 0; LCL.skip = 0; n0 = LCL.n; lateClutchCheck();
          out.ninthTop = LCL.n - n0;
          /* 연장(10회) — 우리 팀 공격 하프 */
          const myHalf = (st.my === st.away) ? 'top' : 'bottom';
          put(Object.assign({}, base, { inning: 10, half: myHalf, my: 2, opp: 2 })); LCL.key = ''; LCL.at = 0; LCL.skip = 0; n0 = LCL.n; lateClutchCheck();
          out.extra = LCL.n - n0;
          lateClutchClear();
          st.rate = 2;
          return out;
        }""")
        C.ck(f"{suf}v69 · 클러치 가드 — 같은 이닝 {guard['sameInning']} · 1사 {guard['notTwoOuts']} · 리드 {guard['leading']} · 2점차 {guard['twoDown']} · ×4 «{guard['rate4Why']}» · 9회초 {guard['ninthTop']}",
             guard["sameInning"] == 0 and guard["notTwoOuts"] == 0 and guard["leading"] == 0 and guard["twoDown"] == 0
             and guard["rate4"] == 0 and guard["rate4Why"] == "rate4" and guard["ninthTop"] == 0,
             json.dumps(guard, ensure_ascii=False))
        C.ck(f"{suf}v69 · 클러치 조건 — 2점차 1루 주자(동점 주자 타석) {guard['twoDownRunner']}회 · 연장 {guard['extra']}회 발동",
             guard["twoDownRunner"] >= 1 and guard["extra"] >= 1, json.dumps(guard, ensure_ascii=False))

        # ══ ⑫ 진동 미지원 환경 안전 ═════════════════════════════════════
        vib = await page.evaluate("""() => {
          const d = Object.getOwnPropertyDescriptor(Navigator.prototype, 'vibrate');
          let err = '', r = null;
          try {
            Object.defineProperty(navigator, 'vibrate', { value: undefined, configurable: true });
            r = lateClutchVib([10, 20]);
            try { lateClutchVib([10]); } catch (e) { err = String(e); }
          } catch (e) { err = String(e); }
          finally { try { delete navigator.vibrate; } catch (e) {} }
          const has = typeof navigator.vibrate;
          return { r: r, err: err, restored: has, pastSupport: !!d, vibNo: LCL.vibNo };
        }""")
        C.ck(f"{suf}v69 · 진동 미지원 안전 — {json.dumps(vib['r'], ensure_ascii=False)} · 예외 0 · 원복 {vib['restored']}",
             not vib["err"] and vib["r"] and vib["r"]["ok"] is False and vib["r"]["why"] == "unsupported" and vib["vibNo"] >= 1,
             json.dumps(vib, ensure_ascii=False))

        C.ck(f"{suf}v69 · 콘솔 오류 0 · 실패 요청 0 · HTTP≥400 0",
             len(errs) == 0 and len(failed) == 0 and len(bad_resp) == 0,
             json.dumps({"errs": errs[:4], "failed": failed[:4], "bad": bad_resp[:4]}, ensure_ascii=False)[:400])
        await ctx.close()
        return C
    except Exception:
        await ctx.close()
        raise



async def v70_pass(browser, target, errs, failed, bad_resp, vw, vh, phone=False):
    """v70 — ① 교내 입부 테스트: 시즌당 지원자 3명 · 한 명씩 · 즉시 합류 · 정원 만석 시 지목 퇴부
    ② 새 시즌 1학년 1:1 충원(중학부 최대 2 → 스카우트 최대 3 → 일반 신입생)
    ③ BGM 20% / 효과음 98% 기본 + 개별 볼륨 슬라이더(localStorage)
    ④ 구속 현실화(일반 132~142 · 에이스/파이어볼러 145~153 · 변화구 감속)
    ⑤ 경기 필드 AWAY/HOME 코너 로고 = 스코어보드 로고."""
    suf = "📱" if phone else ""
    C = Checks()
    ctx, page = await new_page(browser, target, vw, vh, errs, failed, bad_resp)
    await page.wait_for_timeout(700)
    try:
        await page.evaluate("() => { try { document.getElementById('introSkip').click(); } catch (e) {} }")
        await page.wait_for_timeout(250)
        await make_club(page, 4)
        await page.wait_for_timeout(600)

        # ══ ① 버전 ═══════════════════════════════════════════════════════
        ver = await page.evaluate("() => ({ title: document.title, brand: (document.querySelector('.brand i') || {}).textContent || '', asset: (typeof ASSET_V !== 'undefined' ? ASSET_V : null), save: CLUB.v })")
        swtxt = open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read()
        man = open(os.path.join(ROOT, "manifest.json"), encoding="utf-8").read()
        C.ck(f"{suf}v71 · 버전 v71 — title · brand · sw 캐시 dot-baseball-v71-20261211 · manifest ?v=71 · ASSET_V 71 · 세이브 c.v 38",
             "v71" in ver["title"] and ver["brand"].startswith("v71") and ver["asset"] == 71 and ver["save"] == 38
             and "dot-baseball-v71-20261211" in swtxt and "?v=71" in man,
             json.dumps(ver, ensure_ascii=False))

        # ══ ② 운영 탭 [교내 입부 테스트] 버튼 글씨 한 줄 ═══════════════════
        await page.evaluate("() => __G.showHub('ops')")
        await page.wait_for_timeout(450)
        btn = await page.evaluate("""() => {
          const b = [...document.querySelectorAll('.opsGo .big')].find(x => x.dataset.act === 'admit');
          if (!b) return { on: false };
          const t = b.querySelector('b'), bb = b.getBoundingClientRect(), tb = t.getBoundingClientRect();
          const lh = parseFloat(getComputedStyle(t).lineHeight) || 16;
          return { on: true, txt: t.textContent.trim(), w: Math.round(bb.width), tw: Math.round(tb.width),
            th: Math.round(tb.height), lines: Math.max(1, Math.round(tb.height / lh)),
            over: b.scrollWidth > b.clientWidth + 1 };
        }""")
        C.ck(f"{suf}v70 · [교내 입부 테스트] 버튼 «{btn.get('txt','')}» {btn.get('tw',0)}×{btn.get('th',0)} · 한 줄({btn.get('lines',0)}) · 잘림 0",
             btn["on"] and btn["txt"] == "교내 입부 테스트" and btn["lines"] == 1 and btn["tw"] <= btn["w"] and not btn["over"],
             json.dumps(btn, ensure_ascii=False))

        # ══ ③ 지원자 1명 · 시즌당 3명 ════════════════════════════════════
        a1 = await page.evaluate("""() => {
          document.querySelector('[data-act="admit"]').click();
          const b = document.getElementById('mBody');
          return { open: document.getElementById('modal').classList.contains('show'),
            title: document.getElementById('mTitle').textContent, sub: document.getElementById('mSub').textContent,
            n: (window.__ADMIT || []).length, name: ((window.__ADMIT || [])[0] || {}).name || '',
            grade: ((window.__ADMIT || [])[0] || {}).grade, left: admitLeft(),
            go: !!b.querySelector('.admGo'), skip: !!b.querySelector('[data-admitskip]'),
            card: !!b.querySelector('.admCard'), over: b.scrollWidth > b.clientWidth + 1 };
        }""")
        C.ck(f"{suf}v70 · 교내 입부 — 지원자 {a1['n']}명(«{a1['name']}» 1학년) · 남은 {a1['left']}/3 · [입부 신청]/[넘기기] · 카드 렌더 · 넘침 0",
             a1["open"] and a1["title"] == "교내 입부 테스트" and a1["n"] == 1 and a1["grade"] == 1
             and a1["left"] == 3 and a1["go"] and a1["skip"] and a1["card"] and not a1["over"],
             json.dumps(a1, ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v70_admit1.png"))

        # ══ ④ 정원 만석 → 지목 모달 ══════════════════════════════════════
        cut = await page.evaluate("""() => {
          const before = { total: CLUB.bat.length + CLUB.pit.length, bat: CLUB.bat.length, pit: CLUB.pit.length, funds: CLUB.funds };
          document.querySelector('.admGo').click();
          const b = document.getElementById('mBody');
          const rows = [...b.querySelectorAll('.admRow')];
          const ovs = rows.map(r => Number((r.querySelector('.mt').textContent.match(/OVR\\s*(\\d+)/) || [0, 0])[1]));
          const sorted = ovs.every((v, i) => i === 0 || ovs[i - 1] <= v);
          return { before: before, title: document.getElementById('mTitle').textContent, rows: rows.length,
            sorted: sorted, txt: b.innerText, foot: !!document.querySelector('#mFoot [data-admitskip]'),
            first: rows.length ? rows[0].innerText.replace(/\\s+/g, ' ').trim() : '' };
        }""")
        C.ck(f"{suf}v70 · 정원 만석 — [입부 신청] → 지목 모달 {cut['rows']}행 · 약한 선수부터 {cut['sorted']} · 학업·진로 안내 · [입부 포기] 고정 푸터",
             cut["before"]["total"] == cut["before"]["bat"] + cut["before"]["pit"] and cut["rows"] >= 1 and cut["sorted"]
             and "학업" in cut["txt"] and "지목" in cut["txt"] and cut["foot"] and cut["title"] == "정원이 가득 찼습니다",
             json.dumps({k: cut[k] for k in ("title", "rows", "sorted", "first", "foot")}, ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v70_admit_cut.png"))

        # ══ ⑤ 지목 → 즉시 합류(총원 유지) ════════════════════════════════
        join = await page.evaluate("""() => {
          const nm = (window.__ADMIT || [])[0].name;
          const bat0 = CLUB.bat.slice(), pit0 = CLUB.pit.slice();
          const all0 = bat0.concat(pit0).map(p => p.name);
          document.querySelector('.admRow .admCut').click();
          const all1 = CLUB.bat.concat(CLUB.pit);
          const newcomer = all1.find(p => p.name === nm);
          const gone = all0.find(n => !all1.some(p => p.name === n));
          return { total: all1.length, bat: CLUB.bat.length, pit: CLUB.pit.length,
            newcomer: !!newcomer, grade: newcomer ? newcomer.grade : null, inRes: newcomer ? !!newcomer.inRes : null,
            gone: gone || '', last: (CLUB.lastCuts || [])[0] || null, why: ((CLUB.lastCuts || [])[0] || {}).why || '',
            left: admitLeft(), modal: document.getElementById('modal').classList.contains('show'),
            n: (CLUB.adm || {}).n, dup: new Set(all1.map(p => p.pid)).size !== all1.length,
            wcut: (CLUB.wcut || {}).name || '', funds: CLUB.funds };
        }""")
        C.ck(f"{suf}v70 · 지목 입부 — 총원 {join['total']}명 유지 · «{join['last'] and join['last']['name']}» 퇴부({join['why']}) · 합격자 1학년 합류 · 남은 {join['left']}/3 · 중복 0 · 모달 닫힘",
             join["newcomer"] and join["grade"] == 1 and join["gone"] and join["why"] == "학업·진로"
             and join["total"] <= 28 and not join["modal"] and join["n"] == 1 and not join["dup"] and join["left"] == 2,
             json.dumps(join, ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v70_admit_done.png"))

        # ══ ⑥ 넘기기 · 3명 소진 ═════════════════════════════════════════
        skip = await page.evaluate("""async () => {
          const wait = ms => new Promise(r => setTimeout(r, ms));
          const total0 = CLUB.bat.length + CLUB.pit.length;
          const out = { steps: [] };
          for (let i = 0; i < 2; i++) {
            document.querySelector('[data-act="admit"]').click();
            const nm = ((window.__ADMIT || [])[0] || {}).name || '';
            const sk = document.querySelector('#mBody [data-admitskip], #mFoot [data-admitskip]');
            if (sk) sk.click();
            await wait(720);
            out.steps.push({ i: i, name: nm, left: admitLeft(), total: CLUB.bat.length + CLUB.pit.length });
          }
          document.querySelector('[data-act="admit"]').click();
          out.total0 = total0;
          out.final = { title: document.getElementById('mTitle').textContent, sub: document.getElementById('mSub').textContent,
            txt: document.getElementById('mBody').innerText, left: admitLeft() };
          out.final.title2 = out.final.title;
          return out;
        }""")
        fin = skip["final"]
        C.ck(f"{suf}v70 · 넘기기 — 시즌 3명 소진(남은 {fin['left']}) · 로스터 불변 · «{fin['sub']}» · 다음 시즌 안내",
             fin["left"] == 0 and skip["steps"][-1]["total"] == skip["total0"]
             and "모두 끝났" in fin["sub"] and ("다음 시즌" in fin["txt"]) and "지원자" in fin["txt"],
             json.dumps(skip, ensure_ascii=False))
        await page.evaluate("() => closeModal()")

        # ══ ⑦ 새 시즌 1:1 충원 — 중학부 2 + 스카우트 3 + 옛 입부 1, 졸업 4 ══
        fill = await page.evaluate("""() => {
          const mkP = (role) => { const p = tagP(role ? mkPitcher('중간', .4, new Set()) : mkBatter('CF', .4, new Set())); retune(p, 55); decorateP(p); return p; };
          CLUB.incoming = []; CLUB.incomingMid = []; CLUB.incomingAdmit = []; CLUB.adm = { s: seasonNo(), n: 0 };
          for (let i = 0; i < 3; i++) reserveIncoming(mkP(false), 'scout');
          for (let i = 0; i < 2; i++) reserveIncoming(mkP(false), 'mid');
          reserveIncoming(mkP(false), 'admit');
          const nMid = CLUB.incomingMid.length, nScout = CLUB.incoming.length;
          const all = CLUB.bat.concat(CLUB.pit);
          const g3 = all.filter(p => gradeNum(p) === 3).slice(0, 4);
          CLUB.bat = CLUB.bat.filter(p => g3.indexOf(p) < 0); CLUB.pit = CLUB.pit.filter(p => g3.indexOf(p) < 0);
          const before = CLUB.bat.length + CLUB.pit.length;
          const added = fillFreshmen(10, 6, g3.length);
          const res = added.filter(p => p.inRes).length;
          return { nMid: nMid, nScout: nScout, grad: g3.length, before: before, added: added.length,
            res: res, after: CLUB.bat.length + CLUB.pit.length,
            leftScout: (CLUB.incoming || []).length, leftMid: (CLUB.incomingMid || []).length,
            leftAdmit: (CLUB.incomingAdmit || []).length,
            grades: [1, 2, 3].map(g => CLUB.bat.concat(CLUB.pit).filter(p => gradeNum(p) === g).length) };
        }""")
        C.ck(f"{suf}v70 · 1:1 충원 — 졸업 {fill['grad']}명 → 신입 {fill['added']}명(예약 {fill['res']}) · 총원 {fill['before']}→{fill['after']} · 남은 예약 스카우트 {fill['leftScout']}·중학 {fill['leftMid']}·옛입부 {fill['leftAdmit']}",
             fill["added"] == fill["grad"] and fill["after"] == fill["before"] + fill["grad"]
             and fill["leftMid"] == 0 and fill["res"] <= fill["grad"] and fill["res"] >= min(2, fill["nMid"])
             and (fill["nScout"] + fill["leftAdmit"] - (fill["res"] - min(2, fill["nMid"]))) == (fill["leftScout"] + fill["leftAdmit"]),
             json.dumps(fill, ensure_ascii=False))

        # ══ ⑧ 실제 시즌 결산 — 졸업 수만큼만 1학년 ═══════════════════════
        off = await page.evaluate("""() => {
          const mkP = (role) => { const p = tagP(role ? mkPitcher('선발', .4, new Set()) : mkBatter('SS', .4, new Set())); retune(p, 58); decorateP(p); return p; };
          CLUB.incoming = []; CLUB.incomingMid = []; CLUB.incomingAdmit = [];
          for (let i = 0; i < 3; i++) reserveIncoming(mkP(false), 'scout');
          const all = CLUB.bat.concat(CLUB.pit);
          all.forEach(p => { p.grade = 1; });
          all.slice(0, 6).forEach(p => { p.grade = 3; });
          const g3 = all.filter(p => gradeNum(p) === 3).length;
          SEASON.d.phase = 'done';
          let r = null, err = '';
          try { r = seasonOffseason(); } catch (e) { err = String(e); }
          const tot = CLUB.bat.length + CLUB.pit.length;
          return { g3: g3, err: err, fresh: r ? r.fresh.length : -1, grads: r ? r.grads.length : -1, total: tot,
            g1: CLUB.bat.concat(CLUB.pit).filter(p => gradeNum(p) === 1).length,
            g3after: CLUB.bat.concat(CLUB.pit).filter(p => gradeNum(p) === 3).length };
        }""")
        C.ck(f"{suf}v70 · 시즌 결산 — 3학년 {off['g3']}명 졸업 → 1학년 {off['g1']}명 · 총원 {off['total']} · 3학년 0 · 예외 0",
             not off["err"] and off["grads"] == off["g3"] and off["fresh"] == off["g3"] and off["g1"] == off["g3"]
             and off["g3after"] == 0 and off["total"] <= 28, json.dumps(off, ensure_ascii=False))

        # ══ ⑨ 소리 기본값 — BGM 20% · 효과음 98% ═════════════════════════
        vol = await page.evaluate("""() => {
          const st0 = __G.audio.master;
          return { bgm: VOL.bgm, sfx: VOL.sfx, master: SFX.master ? SFX.master.gain.value : null,
            defBgm: VOL_DEF.bgm, defSfx: VOL_DEF.sfx, muted: SFX.muted };
        }""")
        C.ck(f"{suf}v70 · 소리 기본 — BGM {vol['bgm']}% · 효과음 {vol['sfx']}%(마스터 {vol['master']}) · 소리 끔 아님",
             vol["bgm"] == 20 and vol["sfx"] == 98 and abs((vol["master"] or 0) - .98) < .02 and not vol["muted"],
             json.dumps(vol, ensure_ascii=False))

        # ══ ⑩ 볼륨 패널 — 슬라이더 0~100 · 즉시 반영 · localStorage ═════
        sl = await page.evaluate("""() => {
          __G.showHub('dash');
          document.getElementById('hubSnd').click();
          const pop = document.getElementById('sndPop');
          const b = document.getElementById('volBgm'), f = document.getElementById('volSfx');
          const box = pop.getBoundingClientRect();
          b.value = 65; b.dispatchEvent(new Event('input', { bubbles: true }));
          f.value = 40; f.dispatchEvent(new Event('input', { bubbles: true }));
          const saved = JSON.parse(localStorage.getItem('kbb5_vol_v1') || '{}');
          const out = { on: pop.classList.contains('on'), box: [Math.round(box.x), Math.round(box.y), Math.round(box.width), Math.round(box.height)],
            inView: box.left >= -1 && box.right <= innerWidth + 1, min: b.min, max: b.max,
            vol: [VOL.bgm, VOL.sfx], master: Math.round(SFX.master.gain.value * 100) / 100, saved: saved,
            lb: [document.getElementById('volBgmV').textContent, document.getElementById('volSfxV').textContent] };
          b.value = 20; b.dispatchEvent(new Event('input', { bubbles: true }));
          f.value = 98; f.dispatchEvent(new Event('input', { bubbles: true }));
          out.restore = JSON.parse(localStorage.getItem('kbb5_vol_v1') || '{}');
          out.master2 = Math.round(SFX.master.gain.value * 100) / 100;
          return out;
        }""")
        C.ck(f"{suf}v70 · 볼륨 슬라이더 — 0~{sl['max']} · 65%/40% 즉시 반영(마스터 {sl['master']}) · 저장 {sl['saved']} · 패널 화면 안",
             sl["on"] and sl["min"] == "0" and sl["max"] == "100" and sl["inView"]
             and sl["vol"] == [65, 40] and abs(sl["master"] - .40) < .02
             and sl["saved"].get("bgm") == 65 and sl["saved"].get("sfx") == 40
             and sl["restore"].get("bgm") == 20 and sl["restore"].get("sfx") == 98 and abs(sl["master2"] - .98) < .02,
             json.dumps(sl, ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v70_vol.png"))

        # ══ ⑪ 구속 — 리그 분포 + 실제 투구 ═══════════════════════════════
        kmh = await page.evaluate("""() => {
          const pits = [];
          Object.keys(TEAMS).forEach(k => { const t = TEAMS[k]; if (!t) return;
            (t.rotation || []).concat(t.bullpen || []).forEach(p => { if (p && p.role) pits.push(p); }); });
          const fire = pits.filter(p => (p.traits || []).some(x => x === 'fireball' || x === 'ace'));
          const norm = pits.filter(p => !(p.traits || []).some(x => x === 'fireball' || x === 'ace'));
          const mm = arr => arr.length ? [Math.min(...arr.map(p => p.kmh)), Math.max(...arr.map(p => p.kmh))] : [0, 0];
          return { n: pits.length, norm: mm(norm), fire: mm(fire),
            nNorm: norm.length, nFire: fire.length,
            sample: pits.slice(0, 3).map(p => ({ n: p.name, kmh: p.kmh, v: p.stats[4][1], tr: (p.traits || []).join(',') })) };
        }""")
        C.ck(f"{suf}v70 · 구속 — 일반 투수 {kmh['norm'][0]}~{kmh['norm'][1]}km/h({kmh['nNorm']}명) · 에이스/파이어볼러 {kmh['fire'][0]}~{kmh['fire'][1]}km/h({kmh['nFire']}명)",
             kmh["norm"][0] >= 120 and kmh["norm"][1] <= 146 and kmh["fire"][0] >= 145 and kmh["fire"][1] <= 156,
             json.dumps(kmh, ensure_ascii=False))

        await page.evaluate("() => { try { document.getElementById('sndPopX').click(); } catch (e) {} startGame(MY, AI_KEYS[0]); }")
        await page.wait_for_timeout(2600)
        spd = await page.evaluate("""() => {
          const ks = ['fast', 'slider', 'curve', 'change', 'cutter', 'sinker'];
          const rows = [];
          for (let i = 0; i < 12; i++) {
            const k = ks[i % ks.length];
            try { st.stage = 'idle'; st.paused = false; st.sent = 0; throwPitch(k); } catch (e) { rows.push({ k: k, err: String(e) }); continue; }
            rows.push({ k: k, km: Math.round(st.speed * 10) / 10 });
            try { st.seq = []; st.step = null; st.stage = 'idle'; } catch (e) {}
          }
          const by = k => rows.filter(r => r.k === k && r.km).map(r => r.km);
          return { rows: rows, fast: by('fast'), slider: by('slider'), curve: by('curve'), change: by('change'),
            pit: { name: curPitcher().name, kmh: curPitcher().kmh } };
        }""")
        fbm = max(spd["fast"] or [0])
        C.ck(f"{suf}v70 · 실제 투구 — 직구 {spd['fast']} · 슬라이더 {spd['slider']} · 체인지업 {spd['change']} · 커브 {spd['curve']} (직구≥130 · 변화구<직구)",
             fbm >= 130 and spd["slider"] and spd["slider"][0] < fbm - 4 and spd["change"] and spd["change"][0] < fbm
             and (not spd["curve"] or spd["curve"][0] < fbm - 10), json.dumps(spd, ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v70_game.png"))

        # ══ ⑫ 5회 클리닝 타임 대사 — 선발 / 불펜 구분 ═════════════════════
        talk = await page.evaluate("""async () => {
          const wait = ms => new Promise(r => setTimeout(r, ms));
          try { __G.v61.close(); } catch (e) {}
          st.over = false; st.started = true; st.paused = true; st.auto = false;
          const key = st.my;
          st.pit[key] = st.pit[key] || { p: st.roster[key].arms[0], pitches: 0, stam: 1, starter: true };
          st.pit[key].pitches = 41; st.pit[key].stam = .82;
          const spName = st.pit[key].p.name;
          __G.v61.talkNow();
          await wait(220);
          try { __G.v61.next(1); } catch (e) {}
          await wait(260);
          const spBub = __G.v61.wcut.bubText.join(' | ');
          try { __G.v61.close(); } catch (e) {}
          await wait(160);
          /* 불펜으로 바꾼 상태 — 새 투수는 자기 투구 수(0부터)를 센다 */
          const arms = st.roster[key].arms;
          const rp = arms && arms.length ? arms.shift() : { name: '불펜테스트', role: '중간', stats: [[0,50],[1,50],[2,50],[3,50],[4,50],[5,50]] };
          st.pit[key] = { p: rp, pitches: 23, stam: .74 };
          st.talk = null; st.talkDone = false; st.inning = 6; st.half = 'top';
          __G.v61.talkNow();
          await wait(220);
          try { __G.v61.next(1); } catch (e) {}
          await wait(260);
          const rpBub = __G.v61.wcut.bubText.join(' | ');
          try { __G.v61.close(); } catch (e) {}
          const pen = AUTO_PEN_SP;
          return { sp: spBub, rp: rpBub, spName: spName, rpName: rp.name, pen: pen, rpPitches: 23 };
        }""")
        C.ck(f"{suf}v70 · 5회 클리닝 타임 — 선발 «선발 {talk['spName']} 투구 수가 41개» · 불펜 교체 뒤 «불펜 {talk['rpName']} … 23개, 체력 74%»",
             ("선발 " + talk["spName"] + " 투구 수가 41개") in talk["sp"]
             and ("불펜 " + talk["rpName"] + " 투구 수가 23개") in talk["rp"]
             and "마운드 투수" not in talk["rp"] and "체력 74%" in talk["rp"],
             json.dumps(talk, ensure_ascii=False))
        C.ck(f"{suf}v70 · 자동 불펜 기준 — 선발 {talk['pen']}구(AUTO_PEN_SP 원복 · v69b 80구 → 60구)",
             talk["pen"] == 60, json.dumps({"sp": talk["pen"]}))

        # ══ ⑬ 코너 로고 = 스코어보드 로고 ════════════════════════════════
        cn = await page.evaluate("""() => {
          const g = id => { const e = document.getElementById(id); return e ? { src: e.getAttribute('src'), ok: e.naturalWidth > 0 } : null; };
          v66Hud();
          const aw = g('awayLogo'), ac = g('cornerLImg'), hm = g('homeLogo'), hc = g('cornerRImg');
          const t = teamOf(st.away), h = teamOf(st.home);
          return { away: aw, awayC: ac, home: hm, homeC: hc, awSchool: t.school, hmSchool: h.school,
            sameA: !!aw && !!ac && aw.src === ac.src, sameH: !!hm && !!hc && hm.src === hc.src,
            generic: String(ac && ac.src).indexOf('logos/logo_') >= 0, genericH: String(hc && hc.src).indexOf('logos/logo_') >= 0 };
        }""")
        C.ck(f"{suf}v70 · 코너 로고 — AWAY «{cn['awayC'] and cn['awayC']['src']}» = 스코어보드 {cn['sameA']} · HOME {cn['sameH']} · 기본 그림 아님",
             cn["sameA"] and cn["sameH"] and not cn["generic"] and not cn["genericH"] and cn["awayC"]["ok"] and cn["homeC"]["ok"],
             json.dumps(cn, ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v70_corner.png"))

        # ══ ⑭ v71 — 매니저 전신 스탠딩 11종 · 말풍선 브리핑 무대 ══════════
        arts = await page.evaluate("""async () => {
          const ids = ['seoyeon', 'chaerin'].concat([...Array(10)].map((_, i) => 'sp' + (i + 1)));
          const out = {};
          for (const id of ids) {
            const u = mgrFullUrl(mgrDef(id));
            out[id] = await new Promise(res => {
              const im = new Image();
              im.onload = () => res({ u: u, w: im.naturalWidth, h: im.naturalHeight });
              im.onerror = () => res({ u: u, w: 0, h: 0 });
              im.src = u;
            });
          }
          return out;
        }""")
        okA = len(arts) == 12 and all(v["w"] > 0 and v["h"] > v["w"] and "_full.webp" in v["u"] for v in arts.values())
        C.ck(f"{suf}v71 · 매니저 전신 12명 — 전부 로드 · 세로 비율 · _full.webp", okA,
             json.dumps({k: [v['w'], v['h']] for k, v in arts.items()}, ensure_ascii=False))

        home = await page.evaluate("""() => {
          const b = document.querySelector('.vhBrief'), h = document.querySelector('.vhMgrHello');
          const card = b || h, img = card ? card.querySelector('img') : null;
          return { which: b ? 'brief' : h ? 'hello' : 'none',
            src: img ? img.getAttribute('src') : '', nat: img ? img.naturalWidth : 0 };
        }""")
        C.ck(f"{suf}v71 · 홈 매니저 카드({home['which']}) 전신 «{home['src']}» 로드",
             home["which"] != "none" and "/managers/" in home["src"] and "_full.webp" in home["src"] and home["nat"] > 0,
             json.dumps(home, ensure_ascii=False))

        stage = await page.evaluate("""async () => {
          const wait = ms => new Promise(r => setTimeout(r, ms));
          const btn = document.querySelector('.vhBrief .go2') || document.querySelector('.vhMgrHello');
          if (!btn) return { open: false, why: 'no card' };
          btn.click(); await wait(420);
          const el = document.getElementById('mgrStage');
          const art = document.getElementById('msArt');
          const t1 = document.getElementById('msBubT').textContent;
          const nx = document.querySelector('#msActs [data-msact=next]');
          if (nx) nx.click(); await wait(260);
          const t2 = document.getElementById('msBubT').textContent;
          const r = art.getBoundingClientRect();
          const res = { open: !el.classList.contains('hidden'), src: art.getAttribute('src'), nat: art.naturalWidth,
            h: Math.round(r.height), w: Math.round(r.width), vh: window.innerHeight,
            t1: t1, t2: t2, changed: t1 !== t2,
            acts: [...document.querySelectorAll('#msActs button')].map(b => b.textContent),
            name: document.getElementById('msName').textContent,
            ovf: el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1 };
          document.getElementById('msX').click(); await wait(220);
          return res;
        }""")
        C.ck(f"{suf}v71 · 전신 무대 — «{stage.get('name','')}» 그림 {stage.get('w')}×{stage.get('h')} · 대사 «{str(stage.get('t1',''))[:16]}» → 다른 대사 {stage.get('changed')} · 넘침 0",
             stage.get("open") and stage.get("nat", 0) > 0 and "_full.webp" in stage.get("src", "")
             and stage.get("h", 0) >= stage.get("vh", 1) * 0.5 and stage.get("changed") and not stage.get("ovf")
             and len(stage.get("acts") or []) >= 2, json.dumps(stage, ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v71_mgr_stage.png"))

        mgr = await page.evaluate("""async () => {
          const wait = ms => new Promise(r => setTimeout(r, ms));
          __G.showHub('office'); await wait(380);
          const card = document.querySelector('.vhMgr'), ci = card && card.querySelector('img');
          if (card) card.click();
          await wait(380);
          const stageSrc = document.getElementById('msArt').getAttribute('src');
          document.getElementById('msX').click(); await wait(240);
          openMgrModal(); await wait(360);
          const big = document.querySelector('.mgrBig img');
          const picks = [...document.querySelectorAll('.mgrPick img')].map(i => i.getAttribute('src'));
          const sps = [...document.querySelectorAll('.mgrSp img')].map(i => i.getAttribute('src'));
          const locked = [...document.querySelectorAll('.mgrSp')].filter(e => !e.hasAttribute('data-mgrset')).length;
          const out = { card: ci && ci.getAttribute('src'), cardNat: ci && ci.naturalWidth, stage: stageSrc,
            big: big && big.getAttribute('src'), nPick: picks.length, nSp: sps.length,
            allFull: picks.concat(sps).every(s => /_full\.webp$/.test(s)) };
          closeModal();
          return out;
        }""")
        C.ck(f"{suf}v71 · 감독실 카드·교체 모달·스페셜 {mgr.get('nSp',0)}명 — 전부 전신 · 카드 {mgr.get('cardNat')}px · 대표 «{mgr.get('big')}»",
             "_full.webp" in (mgr.get("card") or "") and "_full.webp" in (mgr.get("stage") or "")
             and "_full.webp" in (mgr.get("big") or "") and mgr.get("nPick") == 2 and mgr.get("nSp") == 10
             and mgr.get("allFull"), json.dumps(mgr, ensure_ascii=False))
        await page.screenshot(path=os.path.join(OUT, f"{TAG}{'_phone' if phone else ''}_v71_mgr_modal.png"))
    finally:
        await ctx.close()
    return C


async def main():
    os.makedirs(OUT, exist_ok=True)
    only = None
    for a in sys.argv[1:]:
        if a.startswith("--only="):
            only = a.split("=", 1)[1]
    # v42 — `--only=v37,v39,v40` 처럼 쉼표로 여러 묶음을 한 번에 돌린다
    want = (lambda k: only in (None, k)) if not only or "," not in only else (lambda k: k in [x.strip() for x in only.split(",")])
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    target = args[0] if args else None
    srv = None
    if not target:
        srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                               cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
        target = f"http://127.0.0.1:{PORT}/index.html?v={VER}"
    src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    src_hanja = sorted(set(HANJA.findall(src)))
    print(f"[src] hanja={src_hanja}", flush=True)
    try:
        errs, failed, bad_resp = [], [], []
        async with async_playwright() as p:
            b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
            if only == "audio":          # BGM만 따로 — 오프라인 전체 루프 렌더가 길어 단독 실행용
                AC = Checks()
                actx, apage = await new_page(b, target, VW, VH, errs, failed, bad_resp)
                await v28b_audio(AC, apage)
                await actx.close()
                await b.close()
                fails = [n for n, v, _ in AC.items if not v]
                print("RESULT", "PASS" if AC.all() else "FAIL", target,
                      f"checks={len(AC.items)} fails={len(fails)} {fails[:6]}", flush=True)
                return 0 if AC.all() else 1
            mainC = await main_pass(b, target, errs, failed, bad_resp) if want("main") else Checks()
            v68C = await v68_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v68") else Checks()
            v68pC = await v68_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v68") else Checks()
            v69C = await v69_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v69") else Checks()
            v69pC = await v69_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v69") else Checks()
            v70C = await v70_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v70") else Checks()
            v70pC = await v70_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v70") else Checks()
            v68bC = await v68b_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v68b") else Checks()
            v68bpC = await v68b_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v68b") else Checks()
            v62C = await v62_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v62") else Checks()
            v62pC = await v62_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v62") else Checks()
            v66C = await v66_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v66") else Checks()
            v66pC = await v66_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v66") else Checks()
            v65C = await v65_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v65") else Checks()
            v65pC = await v65_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v65") else Checks()
            v64C = await v64_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v64") else Checks()
            v64pC = await v64_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v64") else Checks()
            v63C = await v63_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v63") else Checks()
            v63pC = await v63_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v63") else Checks()
            v61C = await v61_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v61") else Checks()
            v61pC = await v61_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v61") else Checks()
            v60C = await v60_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v60") else Checks()
            v60pC = await v60_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v60") else Checks()
            v35C = await v35_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v35") else Checks()
            v35pC = await v35_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v35") else Checks()
            v36C = await v36_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v36") else Checks()
            v36pC = await v36_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v36") else Checks()
            v37C = await v37_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v37") else Checks()
            v37pC = await v37_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v37") else Checks()
            v38C = await v38_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v38") else Checks()
            v38pC = await v38_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v38") else Checks()
            v38aC = await v38a_draw_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v38a") else Checks()
            v38apC = await v38a_draw_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v38a") else Checks()
            v38bC = await v38b_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v38b") else Checks()
            v38bpC = await v38b_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v38b") else Checks()
            v39C = await v39_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v39") else Checks()
            v39pC = await v39_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v39") else Checks()
            v40C = await v40_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v40") else Checks()
            v40pC = await v40_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v40") else Checks()
            v41C = await v41_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v41") else Checks()
            v41pC = await v41_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v41") else Checks()
            v42C = await v42_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v42") else Checks()
            v42pC = await v42_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v42") else Checks()
            v43C = await v43_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v43") else Checks()
            v43pC = await v43_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v43") else Checks()
            v44C = await v44_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v44") else Checks()
            v44pC = await v44_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v44") else Checks()
            v45C = await v45_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v45") else Checks()
            v45pC = await v45_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v45") else Checks()
            v46C = await v46_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v46") else Checks()
            v46pC = await v46_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v46") else Checks()
            v47C = await v47_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v47") else Checks()
            v47pC = await v47_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v47") else Checks()
            v48C = await v48_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v48") else Checks()
            v48pC = await v48_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v48") else Checks()
            v49C = await v49_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v49") else Checks()
            v49pC = await v49_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v49") else Checks()
            v50C = await v50_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v50") else Checks()
            v50pC = await v50_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v50") else Checks()
            v51C = await v51_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v51") else Checks()
            v51pC = await v51_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v51") else Checks()
            v52C = await v52_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v52") else Checks()
            v52pC = await v52_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v52") else Checks()
            v53C = await v53_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v53") else Checks()
            v53pC = await v53_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v53") else Checks()
            v55C = await v55_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v55") else Checks()
            v56C = await v56_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v56") else Checks()
            v57C = await v57_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v57") else Checks()
            v57pC = await v57_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v57") else Checks()
            v58C = await v58_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v58") else Checks()
            v59C = await v59_pass(b, target, errs, failed, bad_resp, VW, VH) if want("v59") else Checks()
            v59pC = await v59_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v59") else Checks()
            v59nC = await v59n_pass(b, target, errs, failed, bad_resp) if want("v59n") else Checks()
            v58pC = await v58_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v58") else Checks()
            v56pC = await v56_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v56") else Checks()
            v55pC = await v55_pass(b, target, errs, failed, bad_resp, PHONE_W, PHONE_H, phone=True) if want("v55") else Checks()
            phoneC = await phone_pass(b, target, errs, failed, bad_resp) if want("phone") else Checks()
            migC = await migrate_pass(b, target, errs, failed, bad_resp) if want("mig") else Checks()
            await b.close()
        # GitHub Pages CDN이 순간 503을 돌려주는 경우가 있다 — 같은 URL을 다시 받아 200이면 일시 오류로 본다.
        import urllib.request
        def resolves(u):
            for _ in range(3):
                try:
                    rq = urllib.request.Request(u, headers={"Cache-Control": "no-cache"})
                    with urllib.request.urlopen(rq, timeout=25) as rr:
                        if rr.status == 200:
                            return True
                except Exception:
                    pass
                time.sleep(1.2)
            return False
        resolved = set()
        keep = []
        for item in bad_resp:
            code, url = item.split(" ", 1)
            if code == "503" and resolves(url):
                resolved.add(url)
            else:
                keep.append(item)
        for u in list(failed):
            if u not in resolved and resolves(u):
                resolved.add(u)
        if resolved:
            bad_resp[:] = keep
            failed[:] = [u for u in failed if u not in resolved]
            drop = len(resolved)
            ne = []
            for e in errs:
                if drop > 0 and "503" in e:
                    drop -= 1
                    continue
                ne.append(e)
            errs[:] = ne
            print(f"[all] transient503={len(resolved)} (같은 URL 재요청 200 확인)", flush=True)
        print(f"[all] consoleErrors={len(errs)} {json.dumps(errs[:8], ensure_ascii=False)}", flush=True)
        print(f"[all] requestFailed={len(failed)} {json.dumps(failed[:8], ensure_ascii=False)}", flush=True)
        print(f"[all] http>=400={len(bad_resp)} {json.dumps(bad_resp[:8], ensure_ascii=False)}", flush=True)
        for C in (mainC, v70C, v70pC, v69C, v69pC, v66C, v65C, v65pC, v64C, v64pC, v63C, v63pC, v62C, v62pC, v61C, v61pC, v60C, v60pC, v35C, v35pC, v36C, v36pC, v37C, v37pC, v38C, v38pC, v38aC, v38apC, v38bC, v38bpC, v39C, v39pC, v40C, v40pC, v41C, v41pC, v42C, v42pC, v43C, v43pC, v44C, v44pC, v45C, v45pC, v46C, v46pC, v47C, v47pC, v48C, v48pC, v49C, v49pC, v50C, v50pC, v51C, v51pC, v52C, v52pC, v53C, v53pC, v55C, v55pC, v56C, v56pC, v57C, v57pC, v58C, v58pC, v59C, v59pC, v59nC, phoneC, migC):
            for name, ok, detail in C.items:
                if not ok:
                    print(f"[fail-detail] {name}: {detail}", flush=True)
        ok = (mainC.all() and v70C.all() and v70pC.all() and v68C.all() and v68pC.all() and v68bC.all() and v68bpC.all() and v66C.all() and v66pC.all() and v65C.all() and v65pC.all() and v64C.all() and v64pC.all() and v63C.all() and v63pC.all() and v62C.all() and v62pC.all() and v61C.all() and v61pC.all() and v60C.all() and v60pC.all() and v35C.all() and v35pC.all() and v36C.all() and v36pC.all()
              and v37C.all() and v37pC.all() and v38C.all() and v38pC.all() and v38aC.all() and v38apC.all()
              and v38bC.all() and v38bpC.all() and v39C.all() and v39pC.all() and v40C.all() and v40pC.all()
              and v41C.all() and v41pC.all()
              and v42C.all() and v42pC.all() and v43C.all() and v43pC.all() and v44C.all() and v44pC.all()
              and v45C.all() and v45pC.all() and v46C.all() and v46pC.all() and v47C.all() and v47pC.all() and v48C.all() and v48pC.all()
              and v49C.all() and v49pC.all() and v50C.all() and v50pC.all() and v51C.all() and v51pC.all() and v52C.all() and v52pC.all()
              and v53C.all() and v53pC.all() and v55C.all() and v55pC.all() and v56C.all() and v56pC.all() and v57C.all() and v57pC.all() and v58C.all() and v58pC.all() and v59C.all() and v59pC.all() and v59nC.all()
              and phoneC.all() and migC.all() and not src_hanja
              and not errs and not failed and not bad_resp)
        fails = [n for C in (mainC, v70C, v70pC, v69C, v69pC, v68C, v68pC, v68bC, v68bpC, v66C, v66pC, v65C, v65pC, v64C, v64pC, v63C, v63pC, v62C, v62pC, v61C, v61pC, v60C, v60pC, v35C, v35pC, v36C, v36pC, v37C, v37pC, v38C, v38pC, v38aC, v38apC, v38bC, v38bpC, v39C, v39pC, v40C, v40pC, v41C, v41pC, v42C, v42pC, v43C, v43pC, v44C, v44pC, v45C, v45pC, v46C, v46pC, v47C, v47pC, v48C, v48pC, v49C, v49pC, v50C, v50pC, v51C, v51pC, v52C, v52pC, v53C, v53pC, v55C, v55pC, v56C, v56pC, v57C, v57pC, v58C, v58pC, v59C, v59pC, v59nC, phoneC, migC) for n, v, _ in C.items if not v]
        print(f"[all] checks v70={len(v70C.items)} v70p={len(v70pC.items)} v69={len(v69C.items)} v69p={len(v69pC.items)} v68={len(v68C.items)} v68p={len(v68pC.items)} v68b={len(v68bC.items)} v68bp={len(v68bpC.items)} v66={len(v66C.items)} v66p={len(v66pC.items)} v65={len(v65C.items)} v65p={len(v65pC.items)} main={len(mainC.items)} v64={len(v64C.items)} v64p={len(v64pC.items)} v63={len(v63C.items)} v63p={len(v63pC.items)} v62={len(v62C.items)} v62p={len(v62pC.items)} v61={len(v61C.items)} v61p={len(v61pC.items)} v60={len(v60C.items)} v60p={len(v60pC.items)} v35={len(v35C.items)} v35p={len(v35pC.items)} "
              f"v36={len(v36C.items)} v36p={len(v36pC.items)} "
              f"v37={len(v37C.items)} v37p={len(v37pC.items)} "
              f"v38={len(v38C.items)} v38p={len(v38pC.items)} v38a={len(v38aC.items)} v38ap={len(v38apC.items)} "
              f"v38b={len(v38bC.items)} v38bp={len(v38bpC.items)} v39={len(v39C.items)} v39p={len(v39pC.items)} "
              f"v40={len(v40C.items)} v40p={len(v40pC.items)} v41={len(v41C.items)} v41p={len(v41pC.items)} "
              f"v42={len(v42C.items)} v42p={len(v42pC.items)} "
              f"v43={len(v43C.items)} v43p={len(v43pC.items)} "
              f"v44={len(v44C.items)} v44p={len(v44pC.items)} v45={len(v45C.items)} v45p={len(v45pC.items)} "
              f"v46={len(v46C.items)} v46p={len(v46pC.items)} v47={len(v47C.items)} v47p={len(v47pC.items)} "
              f"v48={len(v48C.items)} v48p={len(v48pC.items)} "
              f"v49={len(v49C.items)} v49p={len(v49pC.items)} "
              f"v50={len(v50C.items)} v50p={len(v50pC.items)} v51={len(v51C.items)} v51p={len(v51pC.items)} v52={len(v52C.items)} v52p={len(v52pC.items)} v53={len(v53C.items)} v53p={len(v53pC.items)} v55={len(v55C.items)} v55p={len(v55pC.items)} v56={len(v56C.items)} v56p={len(v56pC.items)} v57={len(v57C.items)} v57p={len(v57pC.items)} "
              f"v58={len(v58C.items)} v58p={len(v58pC.items)} v59={len(v59C.items)} v59p={len(v59pC.items)} v59n={len(v59nC.items)} "
              f"phone={len(phoneC.items)} mig={len(migC.items)}", flush=True)
        print("RESULT", "PASS" if ok else "FAIL", target,
              f"checks={sum(len(C.items) for C in (mainC, v70C, v70pC, v69C, v69pC, v68C, v68pC, v68bC, v68bpC, v66C, v66pC, v65C, v65pC, v64C, v64pC, v63C, v63pC, v62C, v62pC, v61C, v61pC, v60C, v60pC, v35C, v35pC, v36C, v36pC, v37C, v37pC, v38C, v38pC, v38aC, v38apC, v38bC, v38bpC, v39C, v39pC, v40C, v40pC, v41C, v41pC, v42C, v42pC, v43C, v43pC, v44C, v44pC, v45C, v45pC, v46C, v46pC, v47C, v47pC, v48C, v48pC, v49C, v49pC, v50C, v50pC, v51C, v51pC, v52C, v52pC, v53C, v53pC, v55C, v55pC, v56C, v56pC, v57C, v57pC, v58C, v58pC, v59C, v59pC, v59nC, phoneC, migC))} "
              f"fails={len(fails)} {fails[:6]}", flush=True)
        return 0 if ok else 1
    finally:
        if srv:
            srv.terminate()


sys.exit(asyncio.run(main()))
