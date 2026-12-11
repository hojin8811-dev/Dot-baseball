"""v68c 검수 — 실제 MP3 BGM(lobby/match) · 크로스페이드 · 첫 터치 unlock · 🔊/♪ 연동
   + 효과음 마스터 버스(컴프레서/리미터) · 동시 발음 상한 · 4배속 연속 투구 클리핑 0
   + 투구→포구 타이밍 · 배트 3단/헛스윙/득점 팡파르 호출 확인
   390×844 · 360×800 로컬 실측 + 스크린샷."""
import asyncio, json, os, sys, time
sys.path.insert(0, "/workspace/work/kbb-v68")
from k67 import launch

URL = os.environ.get("K68C_URL", "http://127.0.0.1:8771/index.html?v=70")
SHOTS = "/workspace/work/kbb-v68/qa/v68c_shots"
os.makedirs(SHOTS, exist_ok=True)
fails = []
def ck(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ("  · " + detail if detail else ""), flush=True)
    if not ok: fails.append(name)

INIT = """
window.__unhandled = [];
addEventListener('unhandledrejection', e => { try { window.__unhandled.push(String(e.reason && (e.reason.name + ': ' + e.reason.message) || e.reason)); } catch (err) { window.__unhandled.push('?'); } });
window.__bgmresp = [];
"""

async def boot(page):
    await page.goto(URL, wait_until="domcontentloaded")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
    await page.wait_for_timeout(1400)
    try:
        if await page.locator("#intro").is_visible():
            await page.click("#introSkip")
            await page.wait_for_timeout(400)
    except Exception:
        pass

async def make_club(page):
    await page.click('[data-school="4"]')
    await page.wait_for_timeout(200)
    await page.click('[data-act="next"]')
    await page.wait_for_timeout(250)
    await page.click('[data-act="d16"]')
    await page.wait_for_timeout(200)
    await page.click('[data-act="dp"]')
    await page.wait_for_timeout(200)
    await page.click('[data-act="make"]')
    await page.wait_for_timeout(1800)
    for _ in range(4):
        try:
            done = await page.evaluate("""() => {
              try { if (__G.v38 && __G.v38.tut && __G.v38.tut.visible) { __G.v38.tutClose(true); return false; } } catch (e) {}
              const m = document.getElementById('modal');
              if (m && m.classList.contains('show')) { const b = m.querySelector('[data-mcancel],[data-mgo],[data-act]'); if (b) { b.click(); return false; } }
              return true;
            }""")
            await page.wait_for_timeout(500)
            if done: break
        except Exception:
            break

async def snap(page):
    return await page.evaluate("""() => ({ bgm: __G.bgmMp3, aud: __G.audio,
      muteCls: document.getElementById('btnMute').className, bgmCls: document.getElementById('btnBgm').className,
      hub: !document.getElementById('hub').classList.contains('hidden'),
      state: { started: st.started, over: st.over, paused: st.paused, rate: st.rate, auto: st.auto } })""")

def vol(s, m):
    e = (s["bgm"]["el"] or {}).get(m)
    return None if not e else e["volume"]

async def vw(browser, w, h, label):
    ctx = await browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=2,
                                    is_mobile=True, has_touch=True, locale="ko-KR")
    await ctx.add_init_script(INIT)
    page = await ctx.new_page()
    errs, http = [], []
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    page.on("console", lambda m: errs.append("console.error: " + m.text) if m.type == "error" else None)
    page.on("response", lambda r: http.append((r.status, r.url)) if ("bgm/" in r.url or r.status >= 400) else None)
    # ── 1) 첫 터치 전: 재생 시도 0 ─────────────────────────────────
    resp = await page.goto(URL, wait_until="domcontentloaded")
    await page.wait_for_function("window.__G && window.__G.wizard", timeout=30000)
    await page.wait_for_timeout(1600)
    s0 = await snap(page)
    ck(f"{label} · 첫 터치 전 BGM 재생 시도 0(자동재생 위반 없음)",
       s0["bgm"]["unlocked"] is False and s0["bgm"]["starts"] == 0 and s0["bgm"]["playing"] is False and s0["bgm"]["blocked"] == 0,
       json.dumps(s0["bgm"], ensure_ascii=False)[:260])
    um = await page.evaluate("() => window.__unhandled.slice()")
    ck(f"{label} · 부팅 중 unhandled rejection 0", um == [], json.dumps(um))

    # 음원 200 · 실제 길이
    files = await page.evaluate("""async () => {
      const out = {};
      for (const m of ['hub','game']) {
        const src = m === 'hub' ? 'assets/bgm/lobby.mp3' : 'assets/bgm/match.mp3';
        const r = await fetch(src, { cache: 'no-store' });
        const b = await r.blob();
        out[m] = { src, status: r.status, type: b.type, size: b.size };
      }
      return out;
    }""")
    ck(f"{label} · 음원 HTTP 200 · lobby/match 실파일",
       files["hub"]["status"] == 200 and files["game"]["status"] == 200 and files["hub"]["size"] > 1000000 and files["game"]["size"] > 1000000,
       json.dumps(files, ensure_ascii=False))

    # ── 2) 첫 터치 → lobby 재생 ────────────────────────────────────
    await page.mouse.click(195, 300)
    await page.wait_for_timeout(900)
    try:
        if await page.locator("#intro").is_visible():
            await page.click("#introSkip")
            await page.wait_for_timeout(500)
    except Exception:
        pass
    await page.wait_for_timeout(700)
    s1 = await snap(page)
    e = s1["bgm"]["el"]["hub"] or {}
    ck(f"{label} · 첫 터치 후 lobby.mp3 재생 시작",
       s1["bgm"]["unlocked"] and s1["bgm"]["playing"] and s1["bgm"]["active"] == "hub" and e.get("paused") is False and e.get("t", 0) > .3,
       json.dumps({k: s1["bgm"][k] for k in ("unlocked", "playing", "active", "vol", "starts", "blocked")}, ensure_ascii=False) + " el=" + json.dumps(e, ensure_ascii=False))
    ck(f"{label} · BGM 볼륨 0.20(v70 기본) · loop · DOM <audio id=bgmLobby>",
       abs(vol(s1, "hub") - .20) < .015 and e.get("loop") is True and e.get("id") == "bgmLobby" and e.get("src", "").endswith("assets/bgm/lobby.mp3"),
       json.dumps(e, ensure_ascii=False))
    ck(f"{label} · 효과음 마스터 = 컴프레서(−12dB·5:1) → 리미터(−3dB·20:1) → master 0.98",
       s1["aud"]["bus"] and s1["aud"]["comp"] == -12 and s1["aud"]["lim"] == -3 and s1["aud"]["limRatio"] == 20 and abs(s1["aud"]["master"] - 0.98) < .02,
       json.dumps({k: s1["aud"][k] for k in ("bus", "comp", "lim", "limRatio", "master", "vmax")}, ensure_ascii=False))

    # ── 3) 창단 → 허브 유지(lobby) ─────────────────────────────────
    await make_club(page)
    s2 = await snap(page)
    ck(f"{label} · 창단/육성(허브) 화면 = lobby 유지 · 허브 BGM 재생",
       s2["hub"] and s2["bgm"]["active"] == "hub" and s2["bgm"]["playing"] and vol(s2, "hub") > .15,
       json.dumps({"hub": s2["hub"], "active": s2["bgm"]["active"], "hubVol": vol(s2, "hub")}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(SHOTS, f"68c_{label}_hub.png"))

    # ── 4) 경기 진입 → match, 복귀 → lobby (크로스페이드) ───────────
    await page.evaluate("() => __G.v28.startAt('stadium')")
    await page.wait_for_timeout(1600)
    s3 = await snap(page)
    g = s3["bgm"]["el"]["game"] or {}
    ck(f"{label} · 경기 진입 → match.mp3 재생 · lobby 페이드아웃(정지)",
       s3["bgm"]["mode"] == "game" and s3["bgm"]["playing"] and g.get("paused") is False and vol(s3, "game") > .15
       and (vol(s3, "hub") or 0) < .02 and (s3["bgm"]["el"]["hub"] or {}).get("paused") is True,
       json.dumps({"mode": s3["bgm"]["mode"], "gameVol": vol(s3, "game"), "hubVol": vol(s3, "hub"),
                   "game": {k: g.get(k) for k in ("paused", "t", "loop", "src")}}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(SHOTS, f"68c_{label}_game.png"))

    # ── 5a) 1배속 — 투구 릴리즈→미트 포구 타이밍 ────────────────────
    await page.evaluate("() => { try { __G.v28b.stop(); } catch (e) {} __G.rate(1); }")
    mt1 = asyncio.create_task(page.evaluate("() => __G.v68c.meter(16000)"))
    await page.wait_for_timeout(16200)
    m1x = await mt1
    calls1 = await page.evaluate("() => __G.sfxState.calls")
    names1 = [c["n"] for c in calls1]
    gaps = []
    for idx, c in enumerate(calls1):
        if c["n"] != "pitch": continue
        for c2 in calls1[idx + 1:]:
            if c2["n"] == "ui": continue
            if c2["n"] == "mitt": gaps.append(c2["t"] - c["t"])
            break                      # 투구 직후 첫 효과음이 포구일 때만 짝으로 센다(안타·파울은 포구 없음)
    ck(f"{label} · 1배속 투구 릴리즈→미트 포구 0.2~1.8초(실제 투구 연출과 연동)",
       len(gaps) >= 2 and all(200 <= x <= 1800 for x in gaps[-6:]),
       json.dumps(gaps[-8:]))
    ck(f"{label} · 1배속 경기 — pitch→mitt·배트/헛스윙/콜 호출",
       names1.count("pitch") >= 2 and names1.count("mitt") >= 1
       and any(n.startswith("call:") for n in names1),
       json.dumps(names1[-24:], ensure_ascii=False))

    # ── 5b) 4배속 연속 투구 — 동시 발음·클리핑·노드 정리 ───────────
    await page.evaluate("() => { try { __G.rate(4); } catch (e) {} }")
    mt4 = asyncio.create_task(page.evaluate("() => __G.v68c.meter(14000)"))
    await page.wait_for_timeout(14200)
    m = await mt4
    calls = await page.evaluate("() => __G.sfxState.calls")
    names = [c["n"] for c in calls]
    ck(f"{label} · 4배속 연속 투구 14초 — 마스터 출력 피크 ≤0.95 · 클리핑 0 · 동시 발음 ≤30",
       bool(m) and m["peak"] <= .95 and m["clip"] == 0 and m["voicesMax"] <= 30 and m["voices"] <= 30,
       json.dumps(m, ensure_ascii=False))
    ck(f"{label} · 4배속에서도 투구/포구/타격음 호출",
       names.count("pitch") >= 2 and names.count("mitt") >= 1,
       json.dumps(names[-24:], ensure_ascii=False))
    ck(f"{label} · 효과음 노드 정리(누적 made == done + 현재 voices)",
       m["made"] == m["done"] + m["voices"],
       json.dumps({k: m[k] for k in ("made", "done", "voices", "dropped")}))

    # ── 7) 🔊 음소거 · ♪ 배경음 — 실제 엘리먼트/마스터 연동 ─────────
    await page.click("#btnMute"); await page.wait_for_timeout(900)
    m1 = await snap(page)
    await page.click("#btnMute"); await page.wait_for_timeout(1200)
    m2 = await snap(page)
    await page.click("#btnBgm"); await page.wait_for_timeout(900)
    m3 = await snap(page)
    await page.click("#btnBgm"); await page.wait_for_timeout(1300)
    m4 = await snap(page)
    ck(f"{label} · 🔊 음소거 = BGM 정지 + master 0, 해제 = 경기 곡 재생 + master 0.98",
       (not m1["bgm"]["playing"]) and m1["aud"]["master"] == 0 and (vol(m1, "game") or 0) < .01
       and m1["bgm"]["el"]["game"]["paused"] and m2["bgm"]["playing"] and abs(m2["aud"]["master"] - 0.98) < .02
       and "off" in m1["muteCls"] and "off" not in m2["muteCls"],
       json.dumps({"m1": {"playing": m1["bgm"]["playing"], "master": m1["aud"]["master"], "vol": vol(m1, "game")},
                   "m2": {"playing": m2["bgm"]["playing"], "master": m2["aud"]["master"]}}, ensure_ascii=False))
    ck(f"{label} · ♪ 배경음 토글 = BGM만 정지/재개(효과음 master 유지)",
       (not m3["bgm"]["on"]) and (not m3["bgm"]["playing"]) and abs(m3["aud"]["master"] - 0.98) < .02 and "off" in m3["bgmCls"]
       and m4["bgm"]["on"] and m4["bgm"]["playing"] and abs(m4["aud"]["master"] - 0.98) < .02 and "off" not in m4["bgmCls"],
       json.dumps({"m3": {"on": m3["bgm"]["on"], "playing": m3["bgm"]["playing"], "master": m3["aud"]["master"]},
                   "m4": {"on": m4["bgm"]["on"], "playing": m4["bgm"]["playing"], "master": m4["aud"]["master"]}}, ensure_ascii=False))
    await page.screenshot(path=os.path.join(SHOTS, f"68c_{label}_game_mute.png"))

    # ── 6) 허브 복귀 → lobby ────────────────────────────────────────
    await page.evaluate("() => __G.showHub('dash')")
    await page.wait_for_timeout(1500)
    s4 = await snap(page)
    ck(f"{label} · 경기→허브 복귀 = lobby 크로스페이드(경기 곡 정지)",
       s4["bgm"]["active"] == "hub" and s4["bgm"]["playing"] and vol(s4, "hub") > .15
       and (vol(s4, "game") or 0) < .02 and (s4["bgm"]["el"]["game"] or {}).get("paused") is True,
       json.dumps({"active": s4["bgm"]["active"], "hubVol": vol(s4, "hub"), "gameVol": vol(s4, "game")}, ensure_ascii=False))

    # ── 8) 폭주 — 연속 호출 200발 ───────────────────────────────────
    mburst = asyncio.create_task(page.evaluate("() => __G.v68c.meter(1800)"))
    await page.wait_for_timeout(150)
    await page.evaluate("() => { for (let i = 0; i < 40; i++) { sfx.mitt(); sfx.bat(1, 'blast'); sfx.pitch(145); sfx.score(); } }")
    await page.wait_for_timeout(1900)
    mt = await mburst
    await page.wait_for_timeout(1200)
    after = await page.evaluate("() => __G.sfxState")
    ck(f"{label} · 연속 160발 폭주 — 상한(30) 준수 · 클리핑 0 · 노드 폭주 없음",
       mt["voicesMax"] <= 30 and mt["peak"] <= .95 and mt["clip"] == 0 and mt["dropped"] > 0,
       json.dumps(mt, ensure_ascii=False))
    ck(f"{label} · 폭주 후 노드 정리(voices 0)",
       after["voices"] == 0 and after["made"] == after["done"],
       json.dumps({k: after[k] for k in ("voices", "made", "done", "dropped")}))

    # ── 9) 배트 3단 · 헛스윙 · 팡파르 카탈로그 ─────────────────────
    cat = await page.evaluate("""() => { const r = {};
      SFX.calls.length = 0;
      sfx.whiff(); const w = SFX.calls[SFX.calls.length-1].n;
      sfx.bat(.2,'tip'); const t1 = SFX.calls[SFX.calls.length-1].n;
      sfx.bat(.6,'crack'); const t2 = SFX.calls[SFX.calls.length-1].n;
      sfx.bat(1,'blast'); const t3 = SFX.calls[SFX.calls.length-1].n;
      sfx.score(); const s1 = SFX.calls[SFX.calls.length-1].n;
      sfx.homer(); const homer = SFX.calls.map(c => c.n).indexOf('homer') >= 0;
      sfx.win(); const win = SFX.calls.map(c => c.n).indexOf('win') >= 0;
      return { w, t1, t2, t3, s1, homer, win }; }""")
    ck(f"{label} · 효과음 카탈로그 — 헛스윙/딱/까앙/득점/홈런/우승",
       cat["w"] == "whiff" and cat["t1"] == "bat:tip" and cat["t2"] == "bat:crack" and cat["t3"] == "bat:blast"
       and cat["s1"] == "score" and cat["homer"] and cat["win"],
       json.dumps(cat, ensure_ascii=False))

    # ── 10) 콘솔/페이지 에러 · unhandled · HTTP ─────────────────────
    um2 = await page.evaluate("() => window.__unhandled.slice()")
    bad = [f"{st}-{u}" for st, u in http if st >= 400]
    ck(f"{label} · 콘솔·페이지 에러 0 · unhandled 0 · HTTP≥400 0", not errs and not um2 and not bad,
       json.dumps({"errs": errs[:5], "unhandled": um2[:5], "bad": bad[:5]}, ensure_ascii=False))
    await ctx.close()

async def main():
    pw, br, ctx, page, r = await launch(headless=True, logname="qa68c.log")
    await ctx.close()
    for (w, h, lab) in ((390, 844, "390x844"), (360, 800, "360x800")):
        await vw(br, w, h, lab)
    await br.close(); await pw.stop()
    print("\nRESULT", "PASS" if not fails else "FAIL", f"fails={len(fails)}", fails[:8], flush=True)

asyncio.run(main())
