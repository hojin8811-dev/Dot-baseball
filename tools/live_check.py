"""v5b 검수 — 폰 화면 껍 채우기(반응형 1:1) + 글씨 가독성.

확인 항목
  · 화면 껍 참: #app 가로가 뷰포트와 같은지(양옆 검은 여백 0), 세로 100dvh인지, 축소 배율 1(1:1)인지
  · 글씨 크기:스코어보드·선수카드·중계석·감독버튼·로비·선수단·라인업의 실제 computed font-size 하한
  · 구단 창단 1단계: 구단 이름·약칭·팀 컬러·**엠블럼 20종 로드/선택**, 화면 안(잘림 0)
  · 창단 2단계: 1군 야수 16(8포지션×2) + 추가 야수 2(포지션 직접 선택) + 투수 10 + 2군 37 = **65명**,
    재추첨 1회 동작, 2군 명단 37명 보기
  · 한자 0건(소스 + 화면), 로고 20장 404/깨짐 0
  · 로비 → 1·2군 선수단(콜업/말소 교환 · 포지션 필터) → 라인업(타순 9 · 선발 투수) → 상대 선택 → 플레이 볼
  · 경기 중 1군 벤치 9명(대타)·불펜 9명, 실제 교체, 9이닝 완주, 콘솔 오류 0, 404 0, 뷰포트 밖 0, 문서 넘침 0
  · 중계 연출 회귀: 동적 카메라 · 리플레이 · 음소거 · 순위표 11구단
  · 새로고침 후에도 내 구단(localStorage) 유지

사용법:
  PLAYWRIGHT_BROWSERS_PATH=/workspace/.cache/pw-browsers \
  LD_LIBRARY_PATH=/workspace/.cache/syslibs/usr/lib/x86_64-linux-gnu \
  python3 tools/live_check.py [URL]
"""
import asyncio, json, os, re, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "preview")
PORT = 8822
TAG = "v5b"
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

SCREEN_PROBE = """() => {
""" + OVERFLOW_JS + """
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
}"""

FONT_PROBE = """() => {
  const fs = sel => {
    const el = document.querySelector(sel);
    if (!el) return 0;
    return Math.round(parseFloat(getComputedStyle(el).fontSize) * 10) / 10;
  };
  return {
    teamName: fs('#awayName'), score: fs('#scoreAway'), inning: fs('#inningTxt'),
    lineAb: fs('.lsRow.tm .ab'), cardName: fs('#pName2'), statLabel: fs('.sc i'), statVal: fs('.sc b'),
    booth: fs('.brow .txt'), actionLb: fs('.mbtn .lb'), actionSub: fs('.mbtn .sub'),
    lobbyMenu: fs('.lcard b'), lobbySub: fs('.lcard span'), rosterName: fs('#rsList .prow3 .nm'),
    lineupName: fs('.lnRow .nm'), scHead: fs('.scHead h2'), wizName: fs('.cwPreview .nm'),
    mcName: fs('.mc .nm'), mcOvr: fs('.mc .ovr')
  };
}"""

# 가독성 하한(px) — 기준 폰(390px 폭)에서 1:1로 그려지는 실제 크기
FONT_MIN = {
  "teamName": 12, "score": 26, "inning": 11, "lineAb": 8.5,
  "cardName": 12.5, "statLabel": 8.5, "statVal": 11, "booth": 11,
  "actionLb": 13, "actionSub": 9,
  "lobbyMenu": 14, "rosterName": 12.5, "lineupName": 12.5,
  "scHead": 18, "wizName": 15, "mcName": 11,
}


def font_fail(f):
    """하한 미달만 골린다. 그 화면에 없는 요소(0)는 건너뛴다."""
    return {k: [f.get(k, 0), v] for k, v in FONT_MIN.items() if 0 < f.get(k, 0) < v}


WIZ_PROBE = """() => {
  const cells = [...document.querySelectorAll('.lgCell')];
  const logos = cells.map(c => c.querySelector('img')).filter(Boolean);
  const sw = document.querySelectorAll('.sw');
  const name = document.getElementById('cwName');
  const abbr = document.getElementById('cwAbbr');
  const nextBtn = document.querySelector('[data-act="next"]');
  const nb = nextBtn ? nextBtn.getBoundingClientRect() : null;
  return {
    step: window.__G.wizard.step,
    logoCells: cells.length,
    logoLoaded: logos.filter(i => i.naturalWidth > 0).length,
    swatches: sw.length,
    name: name ? name.value : '', abbr: abbr ? abbr.value : '',
    nextInView: nb ? (nb.left >= -0.6 && nb.top >= -0.6 && nb.right <= innerWidth + 0.6 && nb.bottom <= innerHeight + 0.6) : false,
    draw: window.__G.wizard
  };
}"""

LIVE_PROBE = """() => {
""" + OVERFLOW_JS + """
  const d = document.documentElement;
  const box = id => { const r = document.getElementById(id).getBoundingClientRect();
    return { top: Math.round(r.top), bottom: Math.round(r.bottom), h: Math.round(r.height), w: Math.round(r.width),
             inside: r.top >= -0.6 && r.bottom <= innerHeight + 0.6 && r.left >= -0.6 && r.right <= innerWidth + 0.6 }; };
  const imgs = [...document.images];
  const s = window.__G.state;
  return {
    title: document.title, innerW: innerWidth, innerH: innerHeight,
    appW: Math.round(_ar.width), gapL: Math.round(_ar.left), gapR: Math.round(innerWidth - _ar.right),
    scrollW: d.scrollWidth, scrollH: d.scrollHeight, overflow: _overflow(),
    field: box('fieldWrap'), cards: box('cards'), booth: box('booth'), actions: box('actions'), line: box('line'),
    capC: document.getElementById('capC').textContent,
    capA: document.getElementById('capA').textContent,
    imgs: imgs.length,
    broken: imgs.filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src')),
    logosLoaded: window.LOGOS ? LOGOS.filter(l => { const im = new Image(); im.src = 'assets/' + l + '.png'; return true; }).length : 0,
    hanja: (document.body.innerText.match(/[\\u4e00-\\u9fff]/g) || []).length,
    scoreSides: [document.getElementById('awayName').textContent, document.getElementById('homeName').textContent],
    logoImgs: [...document.querySelectorAll('#awayLogo,#homeLogo')].map(i => [i.getAttribute('src'), i.naturalWidth]),
    sub: { pitch: document.getElementById('sPitch').textContent, hit: document.getElementById('sHit').textContent },
    game: { over: s.over, inning: s.inning, half: s.half, score: s.score, hits: s.hits, errors: s.errors, pitches: s.delivered },
    ovTitle: document.getElementById('ovTitle').textContent,
    ovScore: document.getElementById('ovScore').textContent,
    ovText: document.getElementById('ovText').textContent,
    ovInside: (() => { const r = document.querySelector('.ovbox').getBoundingClientRect();
      return r.left >= -0.6 && r.top >= -0.6 && r.right <= innerWidth + 0.6 && r.bottom <= innerHeight + 0.6; })()
  };
}"""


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
    await page.click('[data-act="r16"]')          # 재추첨 1회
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


async def main_pass(browser, target, errs, failed, bad_resp):
    ctx, page = await new_page(browser, target, VW, VH, errs, failed, bad_resp)
    ok = {}

    # ── 1. 창단 1단계
    scr = await page.evaluate(SCREEN_PROBE)
    wiz = await page.evaluate(WIZ_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_create.png"))
    print(f"[main] create screens={scr['screens']} step={wiz['step']} logos={wiz['logoCells']}/{wiz['logoLoaded']} "
          f"swatches={wiz['swatches']} nextInView={wiz['nextInView']} hanja={scr['hanja']} broken={scr['broken']}", flush=True)
    fnt = await page.evaluate(FONT_PROBE)
    print(f"[main] create fonts {json.dumps(fnt, ensure_ascii=False)}", flush=True)
    ok["create"] = (scr["screens"] == ["create"] and wiz["logoCells"] == 20 and wiz["logoLoaded"] == 20
                    and wiz["swatches"] >= 8 and wiz["nextInView"] and scr["hanja"] == 0
                    and scr["appInside"] and abs(scr["appW"] - VW) <= 1
                    and abs(scr["gapL"]) <= 1 and abs(scr["gapR"]) <= 1
                    and scr["scale"] == 1 and not scr["overflow"] and not scr["broken"]
                    and fnt["scHead"] >= 18 and fnt["wizName"] >= 15)

    await page.click('[data-act="rname"]')
    await page.wait_for_timeout(150)
    rnd = await page.evaluate("() => [document.getElementById('cwName').value, document.getElementById('cwAbbr').value]")
    await page.fill("#cwName", "한강 청룡")
    await page.fill("#cwAbbr", "HOT")
    await page.click('[data-logo="logos/logo_12"]')
    await page.click('[data-color="#a82430"]')
    await page.wait_for_timeout(150)
    pick = await page.evaluate("() => ({logo: window.__G.wizard && document.querySelector('.lgCell.sel img').getAttribute('src'), name: document.getElementById('cwName').value})")
    await page.click('[data-act="next"]')
    await page.wait_for_timeout(250)
    print(f"[main] random={rnd} picked={pick}", flush=True)
    ok["step1"] = (len(rnd[0]) >= 2 and re.fullmatch(r"[A-Z]{2,3}", rnd[1]) is not None
                   and "logo_12" in (pick["logo"] or ""))

    # ── 2. 창단 2단계 (65명)
    dr = await draw_all(page)
    cnt = await page.evaluate("() => window.__G.wizard.count")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_draw.png"))
    print(f"[main] draw {json.dumps(dr)} count={cnt}", flush=True)
    fnt = await page.evaluate(FONT_PROBE)
    print(f"[main] draw fonts mc={fnt['mcName']} head={fnt['scHead']}", flush=True)
    ok["drawfont"] = fnt["mcName"] >= 11
    await page.click('[data-act="make"]')
    await page.wait_for_timeout(500)

    # ── 3. 로비
    club = await page.evaluate("() => __G.club")
    scr = await page.evaluate(SCREEN_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_lobby.png"))
    print(f"[main] lobby screens={scr['screens']} club={json.dumps({k: club[k] for k in ('name','abbr','logo','r1b','r1p','r2b','r2p','total','bench','bullpen','starter')}, ensure_ascii=False)}", flush=True)
    print(f"[main] lineup={club['lineup']} names={club['lineupNames']}", flush=True)
    fnt = await page.evaluate(FONT_PROBE)
    print(f"[main] lobby fonts menu={fnt['lobbyMenu']} sub={fnt['lobbySub']} head={fnt['scHead']}", flush=True)
    ok["club"] = (club["total"] == 65 and club["r1b"] == 18 and club["r1p"] == 10
                  and club["r2b"] == 20 and club["r2p"] == 17 and len(club["lineup"]) == 9
                  and sorted(club["lineup"]) == sorted(["C", "1B", "2B", "3B", "SS", "LF", "CF", "RF", "DH"])
                  and club["bench"] == 9 and club["bullpen"] == 9 and bool(club["starter"]))
    ok["draw"] = (dr["n16"] == 16 and dr["n16b"] == 16 and dr["rerollOff"] and dr["nextra"] == 2
                  and dr["npit"] == 10 and dr["nr2"] == 37 and cnt == 65)
    ok["lobby"] = (scr["screens"] == ["lobby"] and scr["appInside"] and not scr["overflow"] and scr["hanja"] == 0
                   and fnt["lobbyMenu"] >= 14)

    # ── 4. 선수단 관리 (1군↔2군 교환 · 포지션 필터)
    await page.click('[data-act="roster"]')
    await page.wait_for_timeout(300)
    r = await page.evaluate("""() => ({
      rows: document.querySelectorAll('#rsList .prow3').length,
      tabs: [document.getElementById('rsTab1').textContent, document.getElementById('rsTab2').textContent],
      meta: document.getElementById('rsMeta').textContent })""")
    await page.click('[data-f="P"]'); await page.wait_for_timeout(200)
    rp = await page.evaluate("() => document.querySelectorAll('#rsList .prow3').length")
    await page.click('[data-f="C"]'); await page.wait_for_timeout(200)
    rc = await page.evaluate("() => document.querySelectorAll('#rsList .prow3').length")
    await page.click('[data-f="all"]'); await page.wait_for_timeout(150)
    before = await page.evaluate("() => __G.club")
    out_name = before["lineupNames"][2]
    await page.locator("#rsList .prow3", has_text=out_name).first.click()
    await page.wait_for_timeout(150)
    foot = await page.evaluate("() => document.getElementById('rsFoot').innerText")
    await page.click("#rsTab2"); await page.wait_for_timeout(200)
    await page.locator("#rsList .prow3").first.click()
    await page.wait_for_timeout(350)
    after = await page.evaluate("() => __G.club")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_roster.png"))
    print(f"[main] roster rows={r['rows']} tabs={r['tabs']} meta={r['meta']} P={rp} C={rc}", flush=True)
    print(f"[main] swap '{out_name}' → {after['lineupNames'][2]} counts=({after['r1b']},{after['r1p']},{after['r2b']},{after['r2p']}) foot='{foot}'", flush=True)
    fnt = await page.evaluate(FONT_PROBE)
    print(f"[main] roster fonts name={fnt['rosterName']} head={fnt['scHead']}", flush=True)
    ok["rosterfont"] = fnt["rosterName"] >= 12.5
    ok["roster"] = (r["rows"] == 28 and rp == 10 and rc == 2
                    and out_name not in after["lineupNames"] and after["lineupNames"][2]
                    and (after["r1b"], after["r1p"], after["r2b"], after["r2p"]) == (18, 10, 20, 17)
                    and sorted(after["lineup"]) == sorted(["C", "1B", "2B", "3B", "SS", "LF", "CF", "RF", "DH"]))
    await page.click('[data-act="closeRoster"]')
    await page.wait_for_timeout(250)

    # ── 5. 라인업 (타순 교체 · ▲ 이동 · 선발 투수)
    await page.click('[data-act="lineup"]')
    await page.wait_for_timeout(300)
    l0 = await page.evaluate("() => __G.club.lineupNames")
    await page.click('[data-pick="2"]')
    await page.wait_for_timeout(250)
    picker = await page.evaluate("() => document.querySelectorAll('#pickList .prow3').length")
    target = page.locator("#pickList .prow3").nth(2)
    picked_name = (await target.inner_text()).split("\n")[0].split("#")[0].strip()
    await target.click()
    await page.wait_for_timeout(300)
    await page.click('[data-mv="0:1"]')
    await page.wait_for_timeout(200)
    arm_before = await page.evaluate("() => __G.club.starter")
    armCell = page.locator(".armCell").nth(3)
    arm_pick = (await armCell.inner_text()).split("\n")[0].strip()
    await armCell.click()
    await page.wait_for_timeout(250)
    l1 = await page.evaluate("() => ({names:__G.club.lineupNames, starter:__G.club.starter})")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_lineup.png"))
    print(f"[main] lineup pick rows={picker} '{picked_name}' → 3번 · move up · starter {arm_before} → {l1['starter']}", flush=True)
    print(f"[main] lineup names {l1['names']}", flush=True)
    fnt = await page.evaluate(FONT_PROBE)
    print(f"[main] lineup fonts name={fnt['lineupName']}", flush=True)
    ok["lineupfont"] = fnt["lineupName"] >= 12.5
    ok["lineup"] = (picker == 18 and l1["names"][2] == picked_name and l1["names"][1] == l0[0]
                    and l1["starter"] != arm_before and l1["starter"] == arm_pick)
    await page.click('[data-act="closeLineup"]')
    await page.wait_for_timeout(250)

    # ── 6. 새로고침 → 저장된 구단 이어하기
    await page.reload(wait_until="networkidle")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=20000)
    await page.wait_for_timeout(700)
    scr = await page.evaluate(SCREEN_PROBE)
    cl2 = await page.evaluate("() => __G.club")
    print(f"[main] reload screens={scr['screens']} name={cl2['name']} logo={cl2['logo']} lineup={cl2['lineupNames'][:3]} starter={cl2['starter']}", flush=True)
    ok["persist"] = (scr["screens"] == ["lobby"] and cl2["name"] == "한강 청룡"
                     and cl2["logo"] == "logos/logo_12" and cl2["lineupNames"] == l1["names"]
                     and cl2["starter"] == l1["starter"] and cl2["total"] == 65)

    # ── 7. 상대 선택 → 플레이 볼
    await page.click('[data-act="play"]')
    await page.wait_for_timeout(350)
    selinfo = await page.evaluate("""() => ({cards: document.querySelectorAll('.tcard').length,
      mine: document.getElementById('badgeMine').innerText, play: !document.getElementById('btnPlay').disabled})""")
    await page.click('.tcard[data-k="dae"]')
    await page.wait_for_timeout(200)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_select.png"))
    print(f"[main] select {json.dumps(selinfo, ensure_ascii=False)}", flush=True)
    await page.click("#btnPlay")
    await page.wait_for_timeout(800)
    started = await page.evaluate("() => ({my:__G.state.my, home:__G.state.home, away:__G.state.away, started:__G.state.started})")
    ok["select"] = (selinfo["cards"] == 10 and "한강 청룡" in selinfo["mine"] and selinfo["play"]
                    and started["my"] == "me" and started["home"] == "me" and started["away"] == "dae"
                    and started["started"])

    # ── 8. 경기 — 카메라 · 1군 벤치/불펜 · 리플레이 · 음소거 · 순위
    cam = await page.evaluate("""() => {
      __G.pause(false);
      for (let i = 0; i < 400 && __G.phase !== 'idle'; i++) __G.sim(.05);
      __G.pitch('fast');
      let best = __G.camGoal();
      for (let i = 0; i < 20; i++) { __G.sim(.05); const c = __G.camGoal(); if (c.z > best.z) best = c; }
      __G.pause(true); return best; }""")
    await page.wait_for_timeout(250)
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
    print(f"[main] camera z={cam['z']} sub={json.dumps(sub, ensure_ascii=False)} bullpen rows={arm_rows} {a0}→{a1} bench rows={bench_rows} {b0}→{b1}", flush=True)

    await page.click("#btnStandings")
    await page.wait_for_timeout(400)
    stand = await page.evaluate("""() => ({rows: document.querySelectorAll('#mBody .stand tbody tr').length,
      me: !!document.querySelector('#mBody .stand tr.me'), sub: document.getElementById('mSub').textContent})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_standings.png"))
    await page.evaluate("() => __G.closeModal()")
    print(f"[main] standings {json.dumps(stand, ensure_ascii=False)}", flush=True)

    await page.evaluate("() => __G.forceReplay('test', '주요 장면')")
    await page.wait_for_timeout(700)
    rp = await page.evaluate("""() => ({on: __G.replay.on, n: __G.replay.n,
      badge: document.querySelector('.rpBadge').textContent.trim(), skip: document.getElementById('rpSkip').textContent})""")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_replay.png"))
    await page.click("#rpSkip"); await page.wait_for_timeout(200)
    am0 = await page.evaluate("() => __G.audio.muted")
    await page.click("#btnMute"); await page.wait_for_timeout(150)
    am1 = await page.evaluate("() => __G.audio.muted")
    await page.click("#btnMute"); await page.wait_for_timeout(150)
    print(f"[main] replay {json.dumps(rp, ensure_ascii=False)} mute {am0}→{am1}", flush=True)

    run = await page.evaluate("""() => { __G.pause(false); __G.auto(true); let r=0;
      for (let i=0;i<16 && !__G.state.over;i++) { const x=__G.sim(400); r+=x.replays; } return r; }""")
    await page.wait_for_timeout(600)
    end = await page.evaluate(LIVE_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_end.png"))
    print(f"[main] game {json.dumps(end['game'], ensure_ascii=False)}", flush=True)
    print(f"[main] overlay {end['ovTitle']} / {end['ovScore']} / {end['ovText']} inside={end['ovInside']}", flush=True)
    print(f"[main] page {json.dumps({k: end[k] for k in ('title','scrollW','scrollH','innerW','innerH','overflow','imgs','broken','hanja','scoreSides','logoImgs','capC','capA')}, ensure_ascii=False)} replays={run}", flush=True)

    g = end["game"]
    await page.evaluate("() => __G.closeModal()")
    fnt = await page.evaluate(FONT_PROBE)
    print(f"[main] live fonts {json.dumps(fnt, ensure_ascii=False)}", flush=True)
    ffail = font_fail(fnt)
    ok["readable"] = not ffail
    if ffail:
        print(f"[main] FONT FAIL {json.dumps(ffail)}", flush=True)
    ok["fill"] = (abs(end["appW"] - VW) <= 1 and abs(end["gapL"]) <= 1 and abs(end["gapR"]) <= 1)
    print(f"[main] fill appW={end['appW']} gapL={end['gapL']} gapR={end['gapR']} innerW={end['innerW']}", flush=True)
    ok["play"] = (arm_rows == 9 and bench_rows == 9 and a0 != a1 and b0 != b1
                  and sub["p"].endswith("9명") and sub["h"].endswith("9명")
                  and cam["z"] > 1.02 and rp["on"] and "REPLAY" in rp["badge"] and "건너뛰기" in rp["skip"]
                  and am0 is False and am1 is True
                  and stand["rows"] == 11 and stand["me"])
    ok["end"] = (g["over"] and g["inning"] >= 9 and end["ovInside"]
                 and end["hanja"] == 0 and not end["broken"] and not end["overflow"]
                 and end["scrollW"] <= VW and end["scrollH"] <= VH
                 and all(end["logoImgs"][i][1] > 0 for i in range(len(end["logoImgs"])))
                 and end["scoreSides"] == ["대구 불새", "한강 청룡"]
                 and TAG in end["title"])
    await ctx.close()
    return ok


async def phone_pass(browser, target, errs, failed, bad_resp):
    """390×680 — 실제 폰 세로. 창단 → 로비 → 로스터·라인업 → 플레이 볼 → 9이닝까지 잘림 0."""
    ctx, page = await new_page(browser, target, PHONE_W, PHONE_H, errs, failed, bad_resp)
    scr = await page.evaluate(SCREEN_PROBE)
    wiz = await page.evaluate(WIZ_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_create.png"))
    print(f"[phone] create scale={scr['scale']} app={scr['appRect']} inside={scr['appInside']} "
          f"logos={wiz['logoCells']}/{wiz['logoLoaded']} nextInView={wiz['nextInView']} scroll={scr['scrollW']}x{scr['scrollH']}", flush=True)

    await page.click('[data-act="rname"]'); await page.wait_for_timeout(150)
    await page.click('[data-act="next"]'); await page.wait_for_timeout(250)
    dr = await draw_all(page)
    await page.click('[data-act="make"]'); await page.wait_for_timeout(500)
    club = await page.evaluate("() => __G.club")
    scr2 = await page.evaluate(SCREEN_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_lobby.png"))
    print(f"[phone] club total={club['total']} bench={club['bench']} bullpen={club['bullpen']} screens={scr2['screens']} overflow={scr2['overflow']}", flush=True)

    await page.click('[data-act="roster"]'); await page.wait_for_timeout(300)
    rows = await page.evaluate("() => document.querySelectorAll('#rsList .prow3').length")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_roster.png"))
    await page.click('[data-act="closeRoster"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="lineup"]'); await page.wait_for_timeout(300)
    lnrows = await page.evaluate("() => document.querySelectorAll('.lnRow').length")
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_lineup.png"))
    await page.click('[data-act="closeLineup"]'); await page.wait_for_timeout(200)
    await page.click('[data-act="play"]'); await page.wait_for_timeout(300)
    await page.click('.tcard[data-k="goc"]'); await page.wait_for_timeout(150)
    await page.click("#btnPlay"); await page.wait_for_timeout(800)
    await page.evaluate("() => { __G.pause(false); __G.sim(26); for(let i=0;i<400 && __G.phase!=='idle';i++) __G.sim(.1); __G.pause(true); }")
    await page.wait_for_timeout(300)
    live = await page.evaluate(LIVE_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_live.png"))
    print(f"[phone] roster rows={rows} lineup rows={lnrows} live field={live['field']} cards={live['cards']} "
          f"booth={live['booth']} actions={live['actions']} overflow={live['overflow']}", flush=True)

    await page.evaluate("() => { __G.pause(false); __G.auto(true); for (let i=0;i<16 && !__G.state.over;i++) __G.sim(400); }")
    await page.wait_for_timeout(500)
    end = await page.evaluate(LIVE_PROBE)
    await page.screenshot(path=os.path.join(OUT, f"{TAG}_phone_end.png"))
    print(f"[phone] game {json.dumps(end['game'], ensure_ascii=False)} overlay={end['ovTitle']} inside={end['ovInside']} hanja={end['hanja']}", flush=True)

    ok = (scr["appInside"] and wiz["logoCells"] == 20 and wiz["logoLoaded"] == 20 and wiz["nextInView"]
          and scr["hanja"] == 0 and not scr["overflow"]
          and abs(scr["appW"] - PHONE_W) <= 1 and abs(scr["gapL"]) <= 1 and abs(scr["gapR"]) <= 1
          and club["total"] == 65 and dr["nr2"] == 37 and scr2["screens"] == ["lobby"] and not scr2["overflow"]
          and rows == 28 and lnrows == 9
          and live["field"]["inside"] and live["cards"]["inside"] and live["booth"]["inside"] and live["actions"]["inside"]
          and live["field"]["h"] > 300 and live["field"]["w"] >= PHONE_W - 14 and not live["overflow"]
          and abs(live["appW"] - PHONE_W) <= 1
          and end["game"]["over"] and end["game"]["inning"] >= 9 and end["ovInside"]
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
        target = f"http://127.0.0.1:{PORT}/index.html?v=5b"
    # 소스에 한자가 없는지 (캔버스/문서 포함)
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
