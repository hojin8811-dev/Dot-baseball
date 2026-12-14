#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v90 — 비시즌(스토브리그) 진입 알림: 토스트 + 홈 배너 + 운영 탭 배지."""
import io

P = '/workspace/work-kbb-v90/index.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    assert old in s, old[:80]
    s = s.replace(old, new, n)


# ① 상태 도우미 — stoveOpen 근처
rep("""const STOVE_WHY = '모든 경기 종료 후(비시즌)에 열립니다';""",
    """const STOVE_WHY = '모든 경기 종료 후(비시즌)에 열립니다';
/* ══ v90 — 비시즌 진입 알림 (호진 님 지시) ═══════════════════════════════════
   "비시즌에 들어가면 운영 탭의 중학부 연계·스카우트가 열린 걸 놓치지 않게" —
   시즌 마지막 경기가 끝나는 순간 ① 토스트 ② 홈 배너(바로가기) ③ 운영 탭 빨간 점
   세 곳에서 알린다. 알림은 시즌마다 1회(CLUB.stoveNew = 시즌 번호)이고,
   운영 탭을 열면 점이 사라진다(배너는 비시즌 내내 남는다). */
function stoveNoticeOn() {
  try { return !!(stoveOpen() && CLUB && (CLUB.stoveNew | 0) === seasonNo()); } catch (e) { return false; }
}
function stoveNoticeSet() {
  if (!CLUB) return 0;
  CLUB.stoveNew = seasonNo();
  saveClub();
  return CLUB.stoveNew;
}
function stoveNoticeClear() {
  if (!CLUB || !CLUB.stoveNew) return 0;
  CLUB.stoveNew = 0;
  saveClub();
  return 1;
}""")

# ② 시즌 종료(마지막 경기) 순간 토스트 + 플래그
rep("""  x.phase = 'done';
  if (!x.champion) {""",
    """  x.phase = 'done';
  try {
    stoveNoticeSet();
    toast('비시즌 — 스카우트 · 중학부 연계가 열렸습니다 · 운영 탭에서 진행하세요');
  } catch (e) {}
  if (!x.champion) {""")

# ③ 홈 배너 — dash 상단
rep("""  return `
    ${adminHubBar()}
    ${shopBarHtml()}""",
    """  return `
    ${adminHubBar()}
    ${shopBarHtml()}
    ${stoveBannerHtml()}""")

# ④ 배너 HTML + 운영 탭 이동 액션
rep("""function hubDash() {""",
    """/* v90 — 홈 비시즌 배너: 알림(새로 열림)이면 강조, 그 뒤에는 담백한 바로가기 */
function stoveBannerHtml() {
  if (!stoveOpen()) return '';
  const fresh = stoveNoticeOn();
  let plan = { reserved: 0, mid: 0, scout: 0, grads: 0 };
  try { plan = admitPlan() || plan; } catch (e) {}
  return `<div class="stoveNt${fresh ? ' fresh' : ''}">
    <div class="h"><i>비시즌</i><b>스카우트 · 중학부 연계가 열렸습니다</b></div>
    <p>다음 시즌 1학년은 <b>졸업 ${plan.grads}명</b>만큼 1:1로 들어옵니다 — 지금 <b>신입생 스카우트</b>와 <b>중학부 진학 오퍼·교류전</b>으로 채우세요. 입학 예정 <b>${plan.reserved}명</b>.</p>
    <div class="btns">
      <button data-act="stoveops">운영 탭 열기</button>
      <button data-act="mjschool">중학부 연계</button>
      <button data-act="draft">신입생 스카우트</button>
    </div></div>`;
}
function hubDash() {""")

rep("""  else if (a === 'mjschool') { openMidSchool(); }""",
    """  else if (a === 'stoveops') { closeModal(); showHub('ops'); }
  else if (a === 'mjschool') { openMidSchool(); }""")

# ⑤ 운영 탭 빨간 점 + 운영 탭을 열면 알림 해제
rep("""    if (b.dataset.tab === 'office') {
      const need = !!seasonScoutPending(SEASON.d);
      const dot = b.querySelector('.dotOn');
      if (need && !dot) b.insertAdjacentHTML('beforeend', '<span class="dotOn"></span>');
      else if (!need && dot) dot.remove();
    }""",
    """    if (b.dataset.tab === 'office') {
      const need = !!seasonScoutPending(SEASON.d);
      const dot = b.querySelector('.dotOn');
      if (need && !dot) b.insertAdjacentHTML('beforeend', '<span class="dotOn"></span>');
      else if (!need && dot) dot.remove();
    }
    /* v90 — 비시즌 진입: 운영 탭(스카우트·중학부 연계)에 빨간 점 */
    if (b.dataset.tab === 'ops') {
      const needS = stoveNoticeOn();
      const dotS = b.querySelector('.dotOn');
      if (needS && !dotS) b.insertAdjacentHTML('beforeend', '<span class="dotOn"></span>');
      else if (!needS && dotS) dotS.remove();
    }""")

rep("""  if (tab) HUB.tab = tab;
  $('hub').classList.remove('hidden');""",
    """  if (tab) HUB.tab = tab;
  if (HUB.tab === 'ops') { try { stoveNoticeClear(); } catch (e) {} }
  $('hub').classList.remove('hidden');""")

# ⑥ CSS — 홈 배너
anchor = ".powerLn{"
i = s.find(anchor)
assert i > 0
CSS = """/* v90 — 홈 비시즌 알림 배너 */
.stoveNt{margin:0 0 6px;padding:8px 10px;border-radius:9px;background:#fff8ec;border:1px solid #e8c48c;
  box-shadow:0 2px 0 #efe3c8}
.stoveNt.fresh{background:linear-gradient(180deg,#fff4dc,#ffeccc);border-color:#d9822b;
  box-shadow:0 0 0 2px rgba(217,130,43,.16),0 2px 0 #efe3c8}
.stoveNt .h{display:flex;align-items:center;gap:6px;margin-bottom:2px}
.stoveNt .h i{font-style:normal;font-size:8.5px;font-weight:900;color:#fff;background:var(--amber);
  border-radius:3px;padding:1px 5px;letter-spacing:.04em}
.stoveNt .h b{font:900 12.5px var(--sans);color:var(--ink);letter-spacing:-.01em}
.stoveNt p{margin:0 0 5px;font:700 9.5px var(--sans);color:var(--ink2);line-height:1.5}
.stoveNt p b{color:var(--goldInk)}
.stoveNt .btns{display:flex;gap:4px;flex-wrap:wrap}
.stoveNt .btns button{flex:1 1 0;min-width:0;height:30px;border-radius:6px;border:1px solid var(--navy);
  background:var(--navy);color:#fff;font:800 10.5px var(--sans);white-space:nowrap}
.stoveNt .btns button:nth-child(2),.stoveNt .btns button:nth-child(3){background:#fff;color:var(--navy)}
"""
s = s[:i] + CSS + s[i:]

io.open(P, 'w', encoding='utf-8').write(s)
print('stove notice patched')
