#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v90 — 교내 입부 테스트: 교체 대상 미리보기 + 직접 선택([교체 대상 변경])."""
import io

P = '/workspace/work-kbb-v90/index.html'
s = io.open(P, encoding='utf-8').read()

# ① 도우미 — 추천 교체 대상 / 현재 선택 / 선택 반영
ANCHOR = "function openAdmit() {"
assert ANCHOR in s
HELP = r'''/* ══ v90 — 입부 테스트: **교체 대상 미리보기 + 직접 선택** (호진 님 지시) ═══════════
   정원이 찼을 때 [입부 신청]을 누르고 나서야 명단이 떠서 누구를 내보내는지 알 수 없었다.
   이제 카드 아래에 `교체 예정: 이름 (학년 · 포지션 · OVR)` 을 **미리** 보여 주고(기본 = 최저 OVR 자동 추천),
   [교체 대상 변경]으로 다른 부원을 직접 골라 바꿀 수 있다. 선택은 window.__ADMIT_SEL(pid). */
function admitOutArr(p) { return (p && p.role) ? CLUB.pit : CLUB.bat; }
function admitCutSuggest(p) {
  const arr = admitOutArr(p);
  if (!arr.length) return null;
  const start = {};
  (CLUB.lineup || []).forEach(e => { if (e && e.pid) start[e.pid] = 1; });
  if (CLUB.starter) start[CLUB.starter] = 1;
  const list = arr.filter(x => !start[x.pid]);
  const pool = list.length ? list : arr.slice();
  return pool.slice().sort((a, b) => (a.ovr | 0) - (b.ovr | 0))[0] || null;
}
function admitCutSelected(p) {
  const arr = admitOutArr(p);
  const pid = window.__ADMIT_SEL;
  if (pid != null) {
    const f = arr.find(x => String(x.pid) === String(pid));
    if (f) return f;
  }
  return admitCutSuggest(p);
}
function admitCutPreviewHtml(p) {
  if (roomFor(!!p.role) > 0) return '';
  const out = admitCutSelected(p);
  if (!out) return `<div class="admPick"><b>교체 예정</b><span>내보낼 부원이 없습니다 — 자리를 만들 수 없어요</span></div>`;
  return `<div class="admPick"><b>교체 예정</b>
    <span class="who">${out.name}</span>
    <span class="mt">${gradeNum(out)}학년 · ${out.role ? pitRoleLabel(out.role) : posName(out)} · OVR <b>${out.ovr}</b> · 잠재 ${out.pot}</span>
    <button class="chg" data-admcutpick="1">교체 대상 변경</button></div>`;
}
'''
s = s.replace(ANCHOR, HELP + ANCHOR, 1)

# ② openAdmit — 미리보기 삽입 + 선택 초기화
old = """  const p = admitApplicant(admitUsed());
  window.__ADMIT = [p];"""
new = """  const p = admitApplicant(admitUsed());
  window.__ADMIT = [p];
  window.__ADMIT_SEL = null;   /* v90 — 지원자마다 교체 대상 선택 초기화(기본 = 최저 OVR 추천) */"""
assert old in s
s = s.replace(old, new, 1)

old = """        ${noRoom
          ? `· 지금은 정원이 가득 찼습니다(<b>${capTxt()}</b>). 합격을 누르면 <b>학업·진로 문제로 그만두는 부원 1명을 지목</b>해 자리를 만들고 즉시 입부합니다.`
          : `· 지금은 자리가 있어 지목 없이 바로 입부합니다.`}"""
new = """        ${noRoom
          ? `· 지금은 정원이 가득 찼습니다(<b>${capTxt()}</b>). 합격하면 <b>아래 교체 예정 부원</b>이 학업·진로로 퇴부하고 자리를 내줍니다(기본 = 최저 OVR 추천).`
          : `· 지금은 자리가 있어 지목 없이 바로 입부합니다.`}"""
assert old in s
s = s.replace(old, new, 1)

old = """      <button class="admGo" data-admit="0">입부 신청 · ${money(p.fee)}</button>"""
new = """      ${admitCutPreviewHtml(p)}
      <button class="admGo" data-admit="0">입부 신청 · ${money(p.fee)}</button>"""
assert old in s
s = s.replace(old, new, 1)

# ③ admitCutAsk — pickOnly 모드(선택만 하고 입부 카드로 돌아온다)
old = """/* 정원이 차 있을 때 — 내보낼 부원 1명을 지목한다 */
function admitCutAsk(p) {"""
new = """/* 정원이 차 있을 때 — 내보낼 부원 1명을 지목한다
   v90 — pickOnly=true 면 **선택만** 하고 입부 카드로 돌아온다([교체 대상 변경]). */
function admitCutAsk(p, pickOnly) {"""
assert old in s
s = s.replace(old, new, 1)

old = """  const rows = arr.map((x, i) => ({ x: x, i: i })).sort((a, b) => (a.x.ovr - b.x.ovr)).map(r => {
    const x = r.x;
    const isStart = CLUB.starter === x.pid || (CLUB.lineup || []).some(e => e.pid === x.pid);
    return `<div class="admRow">
      <span class="nm"><b>${x.name}</b>${isStart ? '<em>주전</em>' : ''}</span>
      <span class="mt">${gradeNum(x)}학년 · ${x.role ? pitRoleLabel(x.role) : posName(x)} · OVR <b>${x.ovr}</b> · 잠재 ${x.pot}</span>
      <button class="admCut" data-admcut="${r.i}">지목</button>
    </div>`;
  }).join('');"""
new = """  const selNow = admitCutSelected(p);
  const rows = arr.map((x, i) => ({ x: x, i: i })).sort((a, b) => (a.x.ovr - b.x.ovr)).map(r => {
    const x = r.x;
    const isStart = CLUB.starter === x.pid || (CLUB.lineup || []).some(e => e.pid === x.pid);
    const on = !!(selNow && String(selNow.pid) === String(x.pid));
    return `<div class="admRow${on ? ' on' : ''}">
      <span class="nm"><b>${x.name}</b>${isStart ? '<em>주전</em>' : ''}${on ? '<em class="pick">선택</em>' : ''}</span>
      <span class="mt">${gradeNum(x)}학년 · ${x.role ? pitRoleLabel(x.role) : posName(x)} · OVR <b>${x.ovr}</b> · 잠재 ${x.pot}</span>
      <button class="admCut" ${pickOnly ? `data-admcutsel="${x.pid}"` : `data-admcut="${r.i}"`}>${pickOnly ? (on ? '선택됨' : '이 선수로') : '지목'}</button>
    </div>`;
  }).join('');"""
assert old in s
s = s.replace(old, new, 1)

# 지목 모달의 안내문/버튼 — pickOnly 에서는 '이 선수로 교체' / '돌아가기'
old = """  openModal('정원이 가득 찼습니다', `${p.name} 입부 — 기존 부원 1명을 지목하세요 · ${capTxt()}`,"""
new = """  if (pickOnly) {
    openModal('교체 대상 변경', `${p.name} 입부 — 자리를 내줄 부원을 고르세요 · ${capTxt()}`,
      `<div class="admWrap">
        <div class="admTop">합격하면 고른 부원이 <b>학업·진로</b> 사유로 퇴부하고 <b>${josaIGa(p.name)}</b> 즉시 1학년으로 합류합니다.</div>
        ${admitCardHtml(p)}
        <div class="admListH">${isPit ? '투수' : '타자'} 명단 ${arr.length}명 — 약한 선수부터</div>
        ${rows}
        <div class="admNote">· 기본값은 최저 OVR 자동 추천입니다 · 주전·에이스도 고를 수 있습니다.</div>
      </div>`);
    openModalFoot(`<button class="admAlt" data-admback="1">돌아가기</button>`);
    return true;
  }
  openModal('정원이 가득 찼습니다', `${p.name} 입부 — 기존 부원 1명을 지목하세요 · ${capTxt()}`,"""
assert old in s
s = s.replace(old, new, 1)

# ④ admitJoin — 가득 차 있으면 미리 고른(추천) 부원을 자동 교체
old = """  if (CLUB.funds < p.fee) { toast(`운영비가 부족합니다 — ${money(p.fee)} 필요`); return { ok: false, why: 'funds' }; }
  if (roomFor(!!p.role) <= 0) { admitCutAsk(p); return { ok: false, why: 'cut' }; }
  return admitPlace(p, null);"""
new = """  if (CLUB.funds < p.fee) { toast(`운영비가 부족합니다 — ${money(p.fee)} 필요`); return { ok: false, why: 'funds' }; }
  if (roomFor(!!p.role) <= 0) {
    /* v90 — 카드의 '교체 예정'대로 바로 진행한다(예고 = 실제). 지목이 없으면 최저 OVR 추천. */
    const out = admitCutSelected(p);
    if (!out) { admitCutAsk(p, true); return { ok: false, why: 'cut' }; }
    const arr = admitOutArr(p);
    const idx = arr.indexOf(out);
    if (idx < 0) { admitCutAsk(p, true); return { ok: false, why: 'cut' }; }
    arr.splice(idx, 1);
    if (roomFor(!!p.role) <= 0) { arr.splice(idx, 0, out); admitCutAsk(p, true); return { ok: false, why: 'noroom' }; }
    const r = admitPlace(p, out);
    if (!r.ok) arr.splice(idx, 0, out);
    return r;
  }
  return admitPlace(p, null);"""
assert old in s
s = s.replace(old, new, 1)

# ⑤ 클릭 위임 — data-admcutpick / data-admcutsel / data-admback
old = "[data-admit],[data-admitskip],[data-admcut]"
assert old in s
s = s.replace(old, "[data-admit],[data-admitskip],[data-admcut],[data-admcutpick],[data-admcutsel],[data-admback]", 1)

old = """  if (d.admcut != null) { if (!tapOnce('admcut:' + d.admcut, 650)) return; admitCutDo(Number(d.admcut)); return; }"""
new = """  if (d.admcut != null) { if (!tapOnce('admcut:' + d.admcut, 650)) return; admitCutDo(Number(d.admcut)); return; }
  /* v90 — 입부 카드: 교체 대상 변경(고르기) / 선택 반영 / 돌아가기 */
  if (d.admcutpick) { const p0 = (window.__ADMIT || [])[0]; if (p0) admitCutAsk(p0, true); return; }
  if (d.admcutsel != null) {
    window.__ADMIT_SEL = String(d.admcutsel);
    const p0 = (window.__ADMIT || [])[0];
    closeModal();
    if (p0) { window.__ADMIT = [p0]; openAdmit(); }
    return;
  }
  if (d.admback) { const p0 = (window.__ADMIT || [])[0]; closeModal(); if (p0) { window.__ADMIT = [p0]; openAdmit(); } return; }"""
assert old in s
s = s.replace(old, new, 1)

# ⑥ CSS — 교체 예정 박스
anchor_css = ".admNote{"
i = s.find(anchor_css)
assert i > 0
CSS = """/* v90 — 입부 카드 '교체 예정' 미리보기 */
.admPick{display:flex;flex-wrap:wrap;align-items:center;gap:4px 6px;margin:5px 0 4px;padding:6px 8px;border-radius:7px;
  background:#fff8ec;border:1px solid #e8c48c}
.admPick>b{font:900 9.5px var(--sans);color:var(--goldInk)}
.admPick .who{font:900 12px var(--sans);color:var(--ink)}
.admPick .mt{font:700 9.5px var(--sans);color:var(--mute2)}
.admPick .chg{margin-left:auto;height:26px;padding:0 9px;border-radius:5px;border:1px solid #cfc7b6;background:#fff;
  color:var(--ink2);font:800 9.5px var(--sans)}
.admRow.on{background:#fff8ec;border-color:#e8c48c}
.admRow .nm em.pick{background:var(--amber);color:#fff;border-color:var(--amber)}
"""
s = s[:i] + CSS + s[i:]

io.open(P, 'w', encoding='utf-8').write(s)
print('admit preview patched')
