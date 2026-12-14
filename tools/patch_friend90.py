#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v90 — 전국대회(황금사자배·청룡대기) 조기 탈락 후 평가전 1~2경기 편성."""
import io

P = '/workspace/work-kbb-v90/index.html'
s = io.open(P, encoding='utf-8').read()

# ① 상대 선택 + 편성 개수 도우미 (tour8FriendlyOpp 옆)
ANCHOR = "/* 권역 주말리그 → 대회 시드 배정(기존 이름 호환) */"
assert ANCHOR in s
NEW = r'''/* ══ v90 — 전국대회 조기 탈락 후 **평가전** 1~2경기 (호진 님 지시) ═══════════════
   황금사자배·청룡대기에서 128강·64강에 지면 그 대회 블록(7경기)의 남은 자리가 통째로 사라져
   38~41경기에서 시즌이 뚝 끊겼다. 이제 탈락하면 남는 자리에 **평가전 1~2경기**를 편성한다
   (유망주 실전 경험치 + 소액 후원금). 50경기 상한은 건드리지 않는다(대회 7경기 중 최대 2경기). */
const TOUR_FRIEND_MAX = 2;
function tourFriendCnt(d, blkId) {
  return ((d || SEASON.d || {}).results || []).filter(r => r && r.type === 'pr' && r.item === blkId).length;
}
function tourFriendOpp(d, blkId, g) {
  const x = d || SEASON.d; if (!x) return null;
  const used = {};
  (x.results || []).forEach(r => { if (r && r.opp) used[r.opp] = 1; });
  const keys = seasonKeys().filter(k => k !== MY && TEAMS[k] && !used[k]);
  const all = seasonKeys().filter(k => k !== MY && TEAMS[k]);
  const arr = keys.length ? keys : all;
  if (!arr.length) return null;
  return arr[(hashStr('ev90|' + blkId + '|' + g + '|' + (x.created || 0)) >>> 0) % arr.length];
}
/* 권역 주말리그 → 대회 시드 배정(기존 이름 호환) */'''
s = s.replace(ANCHOR, NEW, 1)

# ② nextMatchup — 탈락 뒤 평가전
old = """    /* 대회 블록 */
    if (d.tour && d.tour.done) { seasonAdvanceBlock(d); continue; }"""
new = """    /* 대회 블록 */
    if (d.tour && d.tour.done) {
      /* v90 — 조기 탈락 → 남는 자리에 평가전 1~2경기 */
      const cnt = tourFriendCnt(d, b.id);
      if (cnt < TOUR_FRIEND_MAX) {
        const oppF = tourFriendOpp(d, b.id, cnt);
        if (oppF) return { type: 'pr', round: cnt, stage: null, opp: oppF, practice: true, block: b.id,
          label: b.name + ' 평가전 ' + (cnt + 1) + ' / ' + TOUR_FRIEND_MAX };
      }
      seasonAdvanceBlock(d); continue;
    }"""
assert old in s
s = s.replace(old, new, 1)

# ③ seasonCheckAdvance — 평가전을 다 치르기 전에는 블록을 넘기지 않는다
old = """  if (b.kind === 'tour' && d.tour && d.tour.done) return seasonAdvanceBlock(d);"""
new = """  if (b.kind === 'tour' && d.tour && d.tour.done) {
    /* v90 — 탈락 뒤 평가전 2경기를 다 치르면 다음 블록으로 */
    if (b.tidx !== TOUR8.idx && tourFriendCnt(d, b.id) < TOUR_FRIEND_MAX) return null;
    return seasonAdvanceBlock(d);
  }"""
assert old in s
s = s.replace(old, new, 1)

# ④ 평가전 결과에 소액 후원금 — 연습경기 결과 처리부
old = """    d.results.push({ r: '연습', opp, w: myWin, tie, sa: aw, sh: hm, type: 'pr', item: g.block,
      ms: (my === home ? hm : aw), os: (my === home ? aw : hm) });"""
new = """    /* v90 — 대회 탈락 뒤 평가전은 소액 후원금(+12만원 · 명성 +1)을 함께 준다 */
    const isEval = (g.block === 'tr1' || g.block === 'tr2');
    if (isEval && g.practice) {
      try {
        CLUB.funds = R2((CLUB.funds || 0) + 12);
        CLUB.fame = R2((CLUB.fame || 0) + 1);
        toast('평가전 후원금 +12만원 · 명성 +1 — 유망주 실전 경험');
      } catch (e) {}
    }
    d.results.push({ r: isEval && g.practice ? '평가전' : '연습', opp, w: myWin, tie, sa: aw, sh: hm, type: 'pr', item: g.block,
      ms: (my === home ? hm : aw), os: (my === home ? aw : hm) });"""
assert old in s
s = s.replace(old, new, 1)

# ⑤ 시즌 탭 단계 표기 — 탈락 뒤에는 '평가전'
old = """    return { a: b.name, b: TOUR_LABEL[d.tour ? d.tour.r : 0] };"""
new = """    if (d.tour && d.tour.done) {
      const cn = tourFriendCnt(d, b.id);
      return { a: b.name, b: cn < TOUR_FRIEND_MAX ? '탈락 · 평가전 ' + cn + '/' + TOUR_FRIEND_MAX : '탈락 · 평가전 완료' };
    }
    return { a: b.name, b: TOUR_LABEL[d.tour ? d.tour.r : 0] };"""
assert old in s
s = s.replace(old, new, 1)

io.open(P, 'w', encoding='utf-8').write(s)
print('tour friendly patched')
