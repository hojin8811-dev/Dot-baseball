"""v6 검수 — 라커룸 & 구단 경영 허브(3탭) · 선수 상세(나이/잠재/연봉) · 시설 투자 · 밸런스.

확인 항목
  · 화면 꽉 참: #app 가로가 뷰포트와 같은지(양옆 여백 0), 세로 100dvh, 축소 배율 1(1:1)
  · 창단 1단계(엠블럼 20종) → 2단계 65명 → **구단 허브(라커룸)** 자동 진입
  · 라커룸: 1군 28 / 2군 37 / 라인업 + 포지션·정렬 필터, 나이·OVR·POT·연봉·투타 표시
  · 선수 상세 모달: 초상화·나이·연봉·현재/잠재·6능력 바·시즌 성적 · 모달에서 콜업/말소·타순 지정
  · 1↔2군 교환 → 라인업 보정, 라인업 9행 · 선발 투수 변경 · ▲▼
  · 대시보드: 내 구단 카드·팀 전력·타순·상대 선택(10구단)·플레이 볼·리그 순위(11구단)
  · 구단운영: 시설 6종 ★1~5, 자금 차감 + localStorage 저장(새로고침 유지)
  · 경기 시작 → 9이닝 완주 → 종료 오버레이(관중 수입으로 자금 증가)
  · 밸런스: 창단 1군 평균 50~65(핵심 64~70) / 2군 평균 38~55·잠재 68~92 / AI 10구단 58~75
  · 콘솔 오류 0, 요청 실패 0, 404 0, 문서 넘침 0, 뷰포트 밖 0, 한자 0, 글씨 하한

사용법:
  PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/pw-browsers \
  LD_LIBRARY_PATH=/workspace/.cache/syslibs/usr/lib/x86_64-linux-gnu \
  python3 tools/live_check.py [URL]
"""
import asyncio, json, os, re, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8823
TAG = "v6"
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
    broken: [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src')),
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
    broken: [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src')),
    hanja: (document.body.innerText.match(/[\\u4e00-\\u9fff]/g) || []).length,
    hub: hub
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
    scHead: fs('.scHead h2'), mcName: fs('.mc .nm')
  };
}"""

FONT_MIN = {
    "hubName": 14, "hubFunds": 14, "lkTb": 12, "lkName": 12.5, "lkMeta": 9,
    "hubTab": 12.5, "facName": 12, "facEff": 10, "dashNm": 15, "lbOrder": 9.5,
    "pdName": 15, "pdOv": 18, "pdbLab": 9.5,
    "teamName": 12, "score": 26, "inning": 11, "cardName": 12.5, "booth": 11,
    "actionLb": 13, "scHead": 18, "mcName": 11,
}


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
    return {"n16": n16, "n16b": n16b, "rerollOff": reroll_off, "nextra": nx, "npit": np_, "nr2": nr2}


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


async def main_pass(browser, target, errs, failed, bad_resp):
    ctx, page = await new_page(browser, target, VW, VH, errs, failed, bad_resp)
    ok = {}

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
    print(f"[main] draw {json.dumps(dr)} count={cnt} random={rnd}", flush=True)
    print(f"[main] hub screens={hub['screens']} tab={hub['hub']['tab']} rows={len(hub['hub']['rows'])} funds={hub['hub']['funds']}", flush=True)
    print(f"[main] header={hub['header']} tabs={hub['tabs']} body={hub['body']}", flush=True)
    ok["draw"] = (dr["n16"] == 16 and dr["n16b"] == 16 and dr["rerollOff"] and dr["nextra"] == 2
                  and dr["npit"] == 10 and dr["nr2"] == 37 and cnt == 65)
    ok["club"] = (club["total"] == 65 and club["r1b"] == 18 and club["r1p"] == 10
                  and club["r2b"] == 20 and club["r2p"] == 17 and len(club["lineup"]) == 9
                  and club["bench"] == 9 and club["bullpen"] == 9 and bool(club["starter"]))
    ok["hub"] = (hub["screens"] == ["hub"] and hub["hub"]["tab"] == "locker" and len(hub["hub"]["rows"]) == 28
                 and hub["hub"]["funds"] == 50 and hub["header"]["inside"] and hub["tabs"]["inside"]
                 and abs(hub["tabs"]["bottom"] - VH) <= 2 and not hub["overflow"] and hub["hanja"] == 0
                 and not hub["broken"] and abs(hub["appW"] - VW) <= 1)

    # 라커룸 행 — 나이 · 현재/잠재 · 연봉 · 투타
    row0 = hub["hub"]["rows"][0]
    row_txt = await page.evaluate("() => document.querySelector('#hubBody .lkRow').innerText")
    print(f"[main] locker row0={json.dumps(row0, ensure_ascii=False)} text={row_txt!r}", flush=True)
    fnt = await page.evaluate(FONT_PROBE)
    print(f"[main] locker fonts {json.dumps(fnt, ensure_ascii=False)}", flush=True)
    ok["rowdata"] = (all(row0.get(k) is not None for k in ("age", "ovr", "pot", "sal", "bt"))
                     and "세" in row_txt and "억" in row_txt and "투" in row_txt)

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

    # ── 4. 선수 상세 모달 (야수 행에서)
    await page.click('[data-f="SS"]')
    await page.wait_for_timeout(250)
    await page.click("#hubBody .lkRow .det")
    await page.wait_for_timeout(400)
    det = await page.evaluate("""() => ({d: __G.detail,
      bars: document.querySelectorAll('.pdBars .pdb').length,
      ov: document.querySelectorAll('.pdOv b').length,
      season: (document.querySelector('.pdSeason') || {}).innerText || '',
      port: (() => { const i = document.querySelector('.pdPort'); return i ? i.naturalWidth : 0; })(),
      slots: document.querySelectorAll('.pdSlots button').length})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_detail.png"))
    print(f"[main] detail {json.dumps(det, ensure_ascii=False)}", flush=True)
    fnt = await page.evaluate(FONT_PROBE)
    print(f"[main] detail fonts {json.dumps({k: fnt[k] for k in ('pdName','pdOv','pdbLab')}, ensure_ascii=False)}", flush=True)
    ok["detail"] = (det["d"]["open"] and det["d"]["tier"] == 1 and det["bars"] == 6 and det["ov"] == 2
                    and "시즌 성적" in det["season"] and det["port"] > 0 and det["slots"] == 9
                    and det["d"]["pot"] >= det["d"]["ovr"] and det["d"]["age"] >= 18)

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
    target = page.locator("#pickList .lkRow").nth(3)
    picked = (await target.inner_text()).split("\n")[0].strip()
    await target.click()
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
      ups: document.querySelectorAll('.fac .up').length})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_ops.png"))
    cost = await page.evaluate("() => { const b = document.querySelector('[data-up=\"stad\"]'); return b ? b.textContent : ''; }")
    await page.click('[data-up="stad"]')
    await page.wait_for_timeout(400)
    ops2 = await page.evaluate("""() => ({funds: __G.hub.funds, stad: __G.hub.fac.stad,
      stored: JSON.parse(localStorage.getItem('kbb5_club_v1')).funds,
      storedStad: JSON.parse(localStorage.getItem('kbb5_club_v1')).fac.stad})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_ops_up.png"))
    print(f"[main] ops {json.dumps(ops, ensure_ascii=False)} cost='{cost}' → {json.dumps(ops2)}", flush=True)
    fnt = await page.evaluate(FONT_PROBE)
    print(f"[main] ops fonts {json.dumps({k: fnt[k] for k in ('facName','facEff')}, ensure_ascii=False)}", flush=True)
    ok["ops"] = (ops["cards"] == 6 and ops["stars"] == 6 and ops["ups"] == 6 and ops["funds"] == 50
                 and ops2["stad"] == ops["stad"] + 1 and ops2["funds"] == 39
                 and ops2["stored"] == 39 and ops2["storedStad"] == ops2["stad"])

    # ── 10. 새로고침 → 시설 저장 유지
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=20000)
    await page.wait_for_timeout(600)
    hub3 = await page.evaluate("() => __G.hub")
    print(f"[main] reload after ops funds={hub3['funds']} stad={hub3['fac']['stad']} tab={hub3['tab']}", flush=True)
    ok["opspersist"] = (hub3["funds"] == 39 and hub3["fac"]["stad"] == 3)

    # ── 11. 대시보드에서 상대 선택 → 플레이 볼 → 9이닝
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

    # 카메라 · 불펜 · 대타 · 순위 · 리플레이 · 음소거 (v4~v5 회귀)
    cam = await page.evaluate("""() => {
      __G.pause(false);
      for (let i = 0; i < 400 && __G.phase !== 'idle'; i++) __G.sim(.05);
      __G.pitch('fast');
      let best = __G.camGoal();
      for (let i = 0; i < 20; i++) { __G.sim(.05); const c = __G.camGoal(); if (c.z > best.z) best = c; }
      __G.pause(true); return best; }""")
    await page.wait_for_timeout(200)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_live.png"))
    await page.evaluate("() => { __G.pause(false); for(let i=0;i<600 && __G.phase!=='idle';i++) __G.sim(.2); __G.pause(true); }")
    sub = await page.evaluate("() => ({p: document.getElementById('sPitch').textContent, h: document.getElementById('sHit').textContent})")
    await page.click("#mPitch")
    await page.wait_for_timeout(350)
    arm_rows = await page.evaluate("() => document.querySelectorAll('#mBody .prow2').length")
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
    print(f"[main] camera z={cam['z']} sub={json.dumps(sub, ensure_ascii=False)} bullpen {a0}→{a1}({arm_rows}) bench {b0}→{b1}({bench_rows})", flush=True)
    print(f"[main] standings {json.dumps(stand)} replay {json.dumps(rp, ensure_ascii=False)} mute {am0}→{am1}", flush=True)
    ok["game"] = (arm_rows == 9 and bench_rows == 9 and a0 != a1 and b0 != b1
                  and sub["p"].endswith("9명") and sub["h"].endswith("9명")
                  and cam["z"] > 1.02 and rp["on"] and "REPLAY" in rp["badge"]
                  and am0 is False and am1 is True and stand["rows"] == 11 and stand["me"])

    # ── 12. 9이닝 완주 · 종료 오버레이 · 자금 증가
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
    parts = {
        "over": end["game"]["over"], "inning": end["game"]["inning"], "ovInside": ov["inside"],
        "hanja": end["hanja"], "broken": end["broken"], "overflow": end["overflow"],
        "scroll": [end["scrollW"], end["scrollH"]], "title": end["title"],
        "income": end["game"]["income"], "funds0": funds0,
    }
    print(f"[main] end parts {json.dumps(parts, ensure_ascii=False)}", flush=True)
    ok["end"] = (end["game"]["over"] and end["game"]["inning"] >= 9 and ov["inside"]
                 and end["hanja"] == 0 and not end["broken"] and not end["overflow"]
                 and end["scrollW"] <= VW and end["scrollH"] <= VH and TAG in end["title"]
                 and end["game"]["income"] and round(end["hub"]["funds"], 1) == round(funds0 + end["game"]["income"]["total"], 1))

    fnt = await page.evaluate(FONT_PROBE)
    ffail = font_fail(fnt)
    print(f"[main] live fonts {json.dumps({k: fnt[k] for k in ('teamName','score','cardName','booth','actionLb')}, ensure_ascii=False)}", flush=True)
    ok["readable"] = not ffail
    if ffail:
        print(f"[main] FONT FAIL {json.dumps(ffail)}", flush=True)
    ok["fill"] = (abs(end["appW"] - VW) <= 1 and abs(end["gapL"]) <= 1 and abs(end["gapR"]) <= 1)

    # 오버레이 → 구단 허브 복귀
    await page.click("#btnTeams2")
    await page.wait_for_timeout(400)
    back = await page.evaluate("() => ({screens: __G.screen, funds: __G.hub.funds, tab: __G.hub.tab})")
    print(f"[main] back to hub {json.dumps(back, ensure_ascii=False)}", flush=True)
    ok["hubback"] = ("hub" in back["screens"] and back["funds"] > 39)
    await ctx.close()
    return ok


async def phone_pass(browser, target, errs, failed, bad_resp):
    """390×680 — 실제 폰 세로. 허브 3탭 · 상세 · 시설 · 9이닝까지 잘림 0."""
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
        h: Math.round(r.height), tier: __G.detail.tier, bars: document.querySelectorAll('.pdBars .pdb').length}; }""")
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

    # 대시보드 → 플레이 볼 → 9이닝
    await page.click('[data-tab="dash"]')
    await page.wait_for_timeout(300)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_dash.png"))
    await page.click('[data-rival="goc"]')
    await page.wait_for_timeout(150)
    await page.click('.hubBody .go')
    await page.wait_for_timeout(800)
    await page.evaluate("() => { __G.pause(false); __G.sim(26); for(let i=0;i<400 && __G.phase!=='idle';i++) __G.sim(.1); __G.pause(true); }")
    await page.wait_for_timeout(300)
    live = await page.evaluate(HUB_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_live.png"))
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
          and cnt == 65 and hub["screens"] == ["hub"] and len(hub["hub"]["rows"]) == 28
          and hub["header"]["inside"] and hub["tabs"]["inside"] and abs(hub["tabs"]["bottom"] - PHONE_H) <= 2
          and hub["body"]["h"] > 380 and not hub["overflow"]
          and dbox["inside"] and dbox["bars"] == 6
          and lnrows == 9 and ops["cards"] == 6 and ops["train"] == 3 and ops["funds"] == 39
          and end["game"]["over"] and end["game"]["inning"] >= 9 and ov["inside"]
          and not end["broken"] and not end["overflow"]
          and end["scrollW"] <= PHONE_W and end["scrollH"] <= PHONE_H)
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
        target = f"http://127.0.0.1:{PORT}/index.html?v=6"
    src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    src_hanja = sorted(set(HANJA.findall(src)))
    print(f"[src] hanja={src_hanja}", flush=True)
    try:
        errs, failed, bad_resp = [], [], []
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ok_phone = await phone_pass(b, target, errs, failed, bad_resp)
            ok_main = await main_pass(b, target, errs, failed, bad_resp)
            await b.close()
        print(f"[all] consoleErrors={len(errs)} {json.dumps(errs[:8], ensure_ascii=False)}", flush=True)
        print(f"[all] requestFailed={len(failed)} {json.dumps(failed[:8], ensure_ascii=False)}", flush=True)
        print(f"[all] http>=400={len(bad_resp)} {json.dumps(bad_resp[:8], ensure_ascii=False)}", flush=True)
        for k, v in ok_main.items():
            print(f"[check] {k}={'PASS' if v else 'FAIL'}", flush=True)
        print(f"[check] phone={'PASS' if ok_phone else 'FAIL'}", flush=True)
        ok = (all(ok_main.values()) and ok_phone and not src_hanja
              and not errs and not failed and not bad_resp)
        print("RESULT", "PASS" if ok else "FAIL", target,
              "phone=" + str(ok_phone), "main=" + str(all(ok_main.values())), flush=True)
        return 0 if ok else 1
    finally:
        if srv:
            srv.terminate()


sys.exit(asyncio.run(main()))
