#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v90 — 코치 초빙 센터 대개편: 투코/타코 50명씩(총 150) · 보직별 탭 · 시즌당 3명 리스트업 + 1명 계약."""
import io

P = '/workspace/work-kbb-v90/index.html'
s = io.open(P, encoding='utf-8').read()

# ── ① 60명 추가(투코 30 · 타코 30) ───────────────────────────────────────────
ANCHOR = "Object.keys(CC89).forEach(k => CC89[k].forEach(r => COACH_POOL[k].push(ccNew(r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7]))));"
assert ANCHOR in s
NEW_POOL = r'''
/* ══ v90 — 투수 코치 50 · 타격 코치 50 (호진 님 지시) ══════════════════════════════════
   v89 의 감독 50 · 투코 20 · 타코 20 에서 **투코·타코를 30명씩 더** 붙여 150명 풀로 만든다.
   등급 구성은 감독과 같은 계단(S8 · A12 · B15 · C15). 기존 m1~m50 · p1~p20 · b1~b20 의
   id·능력치·가격은 **한 글자도 바꾸지 않는다**(고용 중인 옛 세이브 100% 호환). */
const CC90 = {
  pit: [
    /* ── S 5 ─────────────────────────────────────────────────────── */
    ['p21', '도재현', '강속구의 정점', 'S', 1, 3380, 55, { sig: '구속', sigPct: 8, awk: .12, tend: '구속형' }],
    ['p22', '마성훈', '제구 예술가', 'S', 2, 3260, 51, { sig: '제구', sigPct: 8, ready: 2, tend: '제구형' }],
    ['p23', '편지훈', '변화구 설계자', 'S', 0, 3320, 53, { sig: '변화', sigPct: 8, awk: .10, tend: '변화구형' }],
    ['p24', '국승민', '이닝을 먹는 사나이', 'S', 1, 3180, 48, { sig: '체력', sigPct: 8, heal: 6, tend: '체력형' }],
    ['p25', '채우진', '불펜의 지휘자', 'S', 2, 3220, 50, { sig: '구위', sigPct: 7, ready: 2, awk: .14, tend: '불펜형' }],
    /* ── A 7 ─────────────────────────────────────────────────────── */
    ['p26', '탁현우', '릴리스 하나', 'A', 1, 1380, 30, { sig: '구속', sigPct: 6, tend: '구속형' }],
    ['p27', '명재일', '낮은 공의 미학', 'A', 0, 1290, 27, { sig: '제구', sigPct: 7, tend: '제구형' }],
    ['p28', '은태규', '슬라이더 연구가', 'A', 2, 1340, 28, { sig: '변화', sigPct: 6, awk: .12, tend: '변화구형' }],
    ['p29', '경민호', '투구 수 관리자', 'A', 1, 1260, 26, { sig: '체력', sigPct: 7, heal: 4, tend: '체력형' }],
    ['p30', '반도현', '불펜 대기조 조련사', 'A', 2, 1320, 28, { sig: '구위', sigPct: 6, ready: 1, tend: '불펜형' }],
    ['p31', '성지환', '폼 교정 전문', 'A', 0, 1240, 25, { sig: '제구', sigPct: 6, awk: .10, tend: '제구형' }],
    ['p32', '제갈훈', '스피드 광신도', 'A', 1, 1360, 29, { sig: '구속', sigPct: 7, heal: 3, tend: '구속형' }],
    /* ── B 9 ─────────────────────────────────────────────────────── */
    ['p33', '남궁현', '동네 리틀야구 출신', 'B', 0, 470, 10, { sig: '제구', sigPct: 5, tend: '제구형' }],
    ['p34', '위성재', '공에 힘을 싣는다', 'B', 1, 500, 9, { sig: '구속', sigPct: 6, tend: '구속형' }],
    ['p35', '표정훈', '커터 한 구 더', 'B', 2, 430, 8, { sig: '변화', sigPct: 5, tend: '변화구형' }],
    ['p36', '진교원', '묵묵한 불펜 코치', 'B', 0, 480, 9, { sig: '구위', sigPct: 6, ready: 1, tend: '불펜형' }],
    ['p37', '금동석', '오래 던지는 법', 'B', 1, 450, 8, { sig: '체력', sigPct: 6, heal: 3, tend: '체력형' }],
    ['p38', '마재경', '릴리스 타이밍', 'B', 2, 460, 8, { sig: '제구', sigPct: 6, awk: .08, tend: '제구형' }],
    ['p39', '변승주', '직구 하나로', 'B', 0, 410, 7, { sig: '구속', sigPct: 5, tend: '구속형' }],
    ['p40', '소현우', '공을 감싸 쥐기', 'B', 1, 440, 8, { sig: '변화', sigPct: 6, heal: 2, tend: '변화구형' }],
    ['p41', '엄태식', '구원 등판 계산', 'B', 2, 480, 9, { sig: '구위', sigPct: 5, ready: 1, tend: '불펜형' }],
    /* ── C 9 ─────────────────────────────────────────────────────── */
    ['p42', '피영수', '야구부 막내 지도자', 'C', 0, 250, 2, { sig: '제구', sigPct: 4, tend: '제구형' }],
    ['p43', '국지훈', '캐치볼 파트너', 'C', 1, 240, 1, { sig: '구속', sigPct: 4, tend: '구속형' }],
    ['p44', '여상엽', '공은 즐겁게', 'C', 2, 230, 1, { sig: '체력', sigPct: 4, heal: 2, tend: '체력형' }],
    ['p45', '단우성', '주말리그 출신 코치', 'C', 0, 260, 3, { sig: '변화', sigPct: 4, tend: '변화구형' }],
    ['p46', '음정호', '기록하는 코치', 'C', 1, 220, 0, { sig: '구위', sigPct: 4, ready: 1, tend: '불펜형' }],
    ['p47', '빈재혁', '기본 투구 폼', 'C', 2, 240, 2, { sig: '제구', sigPct: 5, tend: '제구형' }],
    ['p48', '순대현', '조용한 조언자', 'C', 0, 210, 0, { sig: '구속', sigPct: 4, heal: 2, tend: '구속형' }],
    ['p49', '갈민서', '볼 배합 노트', 'C', 1, 250, 2, { sig: '변화', sigPct: 4, awk: .06, tend: '변화구형' }],
    ['p50', '맹태윤', '오늘도 캐치볼', 'C', 2, 230, 1, { sig: '체력', sigPct: 4, tend: '체력형' }]
  ],
  bat: [
    /* ── S 5 ─────────────────────────────────────────────────────── */
    ['b21', '설우진', '교타의 끝', 'S', 1, 3300, 52, { sig: '컨택', sigPct: 8, ready: 1, tend: '컨택형' }],
    ['b22', '공태윤', '4번 타자 제조기', 'S', 0, 3360, 54, { sig: '파워', sigPct: 8, awk: .12, tend: '장타형' }],
    ['b23', '추민혁', '볼을 보는 눈', 'S', 2, 3180, 49, { sig: '선구', sigPct: 8, ready: 2, tend: '선구안형' }],
    ['b24', '형도경', '발로 이기는 타격', 'S', 1, 3120, 47, { sig: '주력', sigPct: 8, awk: .10, tend: '주루형' }],
    ['b25', '왕재현', '수비형 타격의 교과서', 'S', 0, 3200, 50, { sig: '수비', sigPct: 7, ready: 2, tend: '수비형' }],
    /* ── A 7 ─────────────────────────────────────────────────────── */
    ['b26', '계상우', '배트 컨트롤', 'A', 0, 1340, 28, { sig: '컨택', sigPct: 6, tend: '컨택형' }],
    ['b27', '표도현', '한 방이면 된다', 'A', 1, 1390, 30, { sig: '파워', sigPct: 7, tend: '장타형' }],
    ['b28', '감윤성', '초구부터 승부', 'A', 2, 1270, 26, { sig: '선구', sigPct: 6, tend: '선구안형' }],
    ['b29', '맹주혁', '누상 공략법', 'A', 0, 1250, 25, { sig: '주력', sigPct: 7, heal: 2, tend: '주루형' }],
    ['b30', '음지훈', '수비 위치 선정', 'A', 1, 1300, 27, { sig: '수비', sigPct: 6, ready: 1, tend: '수비형' }],
    ['b31', '어태경', '정확한 스윙', 'A', 2, 1320, 28, { sig: '컨택', sigPct: 7, awk: .10, tend: '컨택형' }],
    ['b32', '범서준', '장타의 기본기', 'A', 0, 1280, 26, { sig: '파워', sigPct: 6, ready: 1, tend: '장타형' }],
    /* ── B 9 ─────────────────────────────────────────────────────── */
    ['b33', '도경환', '배팅 케이지 단골', 'B', 0, 470, 9, { sig: '컨택', sigPct: 5, tend: '컨택형' }],
    ['b34', '형석민', '힘을 키우자', 'B', 1, 500, 10, { sig: '파워', sigPct: 6, tend: '장타형' }],
    ['b35', '모재원', '공을 오래 본다', 'B', 2, 440, 8, { sig: '선구', sigPct: 6, tend: '선구안형' }],
    ['b36', '장우혁', '스타트의 기술', 'B', 0, 460, 8, { sig: '주력', sigPct: 6, heal: 2, tend: '주루형' }],
    ['b37', '풍성재', '송구 정확도', 'B', 1, 480, 9, { sig: '수비', sigPct: 6, ready: 1, tend: '수비형' }],
    ['b38', '탄지호', '짧은 스윙', 'B', 2, 420, 7, { sig: '컨택', sigPct: 6, tend: '컨택형' }],
    ['b39', '걸민혁', '봉중간의 힘', 'B', 0, 450, 8, { sig: '파워', sigPct: 5, awk: .08, tend: '장타형' }],
    ['b40', '은태호', '기다리는 야구', 'B', 1, 430, 8, { sig: '선구', sigPct: 5, tend: '선구안형' }],
    ['b41', '뇌현우', '수비 사령관', 'B', 2, 490, 10, { sig: '수비', sigPct: 6, ready: 1, tend: '수비형' }],
    /* ── C 9 ─────────────────────────────────────────────────────── */
    ['b42', '초정민', '타격 입문 코치', 'C', 0, 250, 2, { sig: '컨택', sigPct: 4, tend: '컨택형' }],
    ['b43', '애성현', '배트를 휘둘러라', 'C', 1, 240, 1, { sig: '파워', sigPct: 4, tend: '장타형' }],
    ['b44', '남궁훈', '볼을 보는 연습', 'C', 2, 230, 1, { sig: '선구', sigPct: 4, tend: '선구안형' }],
    ['b45', '빈태식', '달리는 재미', 'C', 0, 260, 3, { sig: '주력', sigPct: 4, heal: 2, tend: '주루형' }],
    ['b46', '순경호', '기록 담당 코치', 'C', 1, 220, 0, { sig: '수비', sigPct: 4, ready: 1, tend: '수비형' }],
    ['b47', '국현우', '타격 자세 교정', 'C', 2, 240, 2, { sig: '컨택', sigPct: 5, tend: '컨택형' }],
    ['b48', '편도현', '힘을 빼는 스윙', 'C', 0, 210, 0, { sig: '파워', sigPct: 4, heal: 2, tend: '장타형' }],
    ['b49', '기재석', '한 발 빠르게', 'C', 1, 250, 2, { sig: '주력', sigPct: 4, awk: .06, tend: '주루형' }],
    ['b50', '유하준', '뜬공 잡는 법', 'C', 2, 230, 1, { sig: '수비', sigPct: 4, tend: '수비형' }]
  ]
};
Object.keys(CC90).forEach(k => CC90[k].forEach(r => COACH_POOL[k].push(ccNew(r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7]))));
'''
s = s.replace(ANCHOR, ANCHOR + NEW_POOL, 1)

# ── ② 등급 목표표 ─────────────────────────────────────────────────────────────
old_need = "const COACH_TIER_NEED = { mgr: { S: 8, A: 12, B: 15, C: 15 }, pit: { S: 3, A: 5, B: 6, C: 6 }, bat: { S: 3, A: 5, B: 6, C: 6 } };"
new_need = "const COACH_TIER_NEED = { mgr: { S: 8, A: 12, B: 15, C: 15 }, pit: { S: 8, A: 12, B: 15, C: 15 }, bat: { S: 8, A: 12, B: 15, C: 15 } };   /* v90 — 150명 통일 */\nconst COACH_POOL_SIZE = 50;   /* v90 — 보직별 인재 풀 50명 */"
assert old_need in s
s = s.replace(old_need, new_need, 1)

# ── ③ 등급 가중치(S 를 조금 올려 '매우 희귀' 유지) ─────────────────────────────
old_w = """  const W = { S: 0.5 + Math.min(0.9, f * .015), A: 1.6 + Math.min(0.8, f * .012),
    B: 8, C: 7 - Math.min(2, f * .02) };"""
new_w = """  /* v90 — 풀이 50명으로 커져 S 확률이 1/10 로 희석되던 것을 보정. 시즌 3명 중 S 가 나올 확률 약 11~14% */
  const W = { S: 1.2 + Math.min(1.1, f * .016), A: 1.7 + Math.min(0.9, f * .012),
    B: 8, C: 7 - Math.min(2, f * .02) };"""
assert old_w in s
s = s.replace(old_w, new_w, 1)

# ── ④ 시장 목록 = 시즌당 3명(+ 재계약 대상) · 보직별 1명 계약 ───────────────────
old_list = """function coachMarketList(role) {
  if (!CLUB) return [];
  const rank = { S: 0, A: 1, B: 2, C: 3 };
  return (COACH_POOL[role] || []).slice()
    .sort((a, b) => (rank[a.tier] - rank[b.tier]) || (b.cost - a.cost) || String(a.name).localeCompare(String(b.name)));
}"""
new_list = """/* v90 — **시즌당 3명만 리스트업**(호진 님 지시: "돈만 있으면 다 데리고 오는 게 아니라 연에 3명씩만
   리스트 업, 그중 한 명 계약, 당연히 등급이 높을수록 잘 안 뜸").
   · 후보는 (시즌·시드·명성)이 같으면 항상 같은 3명 — 새로고침으로 다시 굴릴 수 없다.
   · 지금 계약 중인 코치는 재계약할 수 있게 목록에 남긴다(이미 3명에 있으면 중복 없이).
   · 계약(선임·재계약)은 **보직마다 한 시즌에 1명** — 계약하면 그 보직 시장은 그 시즌 마감된다. */
function coachSeasonPool(role) {
  if (!CLUB) return [];
  const s = seasonNo();
  const seed = coachSeedEnsure();
  return coachMarketDraw(role, s, seed, CLUB.fame || 0, CLUB.school || 0);
}
function coachSignOf(role) {
  const m = (CLUB && CLUB.coachSign) || {};
  return (m[role] | 0) || 0;
}
function coachSignedThisSeason(role) { return coachSignOf(role) === seasonNo(); }
function coachSignSet(role) {
  if (!CLUB) return 0;
  if (!CLUB.coachSign || typeof CLUB.coachSign !== 'object') CLUB.coachSign = {};
  CLUB.coachSign[role] = seasonNo();
  return CLUB.coachSign[role];
}
function coachMarketList(role) {
  if (!CLUB) return [];
  const rank = { S: 0, A: 1, B: 2, C: 3 };
  let list = coachSeasonPool(role).slice();
  const seat = coachSeat(role);
  if (seat) {
    const full = (COACH_POOL[role] || []).find(x => x.id === seat.id) || seat;
    if (!list.some(x => x.id === full.id)) list = [full].concat(list);
  }
  return list.sort((a, b) => (rank[a.tier] - rank[b.tier]) || (b.cost - a.cost) || String(a.name).localeCompare(String(b.name)));
}"""
assert old_list in s
s = s.replace(old_list, new_list, 1)

# ── ⑤ 계약하면 그 보직 시장 마감 ───────────────────────────────────────────────
old_h1 = """    CLUB.ledger = (CLUB.ledger || []).concat([{ t: '코치 재계약', v: -fee, wk: 0, season: seasonNo(), at: Date.now() }]).slice(-40);
    saveClub(); renderHub();"""
new_h1 = """    CLUB.ledger = (CLUB.ledger || []).concat([{ t: '코치 재계약', v: -fee, wk: 0, season: seasonNo(), at: Date.now() }]).slice(-40);
    coachSignSet(role);   /* v90 — 보직별 시즌 1계약 */
    saveClub(); renderHub();"""
assert old_h1 in s
s = s.replace(old_h1, new_h1, 1)
old_h2 = """  CLUB.ledger = (CLUB.ledger || []).concat([{ t: '코치 선임', v: -hireFee, wk: 0, season: seasonNo(), at: Date.now() }]).slice(-40);
  saveClub(); renderHub();"""
new_h2 = """  CLUB.ledger = (CLUB.ledger || []).concat([{ t: '코치 선임', v: -hireFee, wk: 0, season: seasonNo(), at: Date.now() }]).slice(-40);
  coachSignSet(role);   /* v90 — 보직별 시즌 1계약(계약하면 그 보직 시장 마감) */
  saveClub(); renderHub();"""
assert old_h2 in s
s = s.replace(old_h2, new_h2, 1)

# 고용 진입 가드 — 보직별 시즌 1명
old_g = """  const renewal = !!(seat && seat.id === cand.id);
  /* v49 — 1년 계약: 계약 중에는 시장이 열렸을 때만 교체(재계약)할 수 있다 */"""
new_g = """  const renewal = !!(seat && seat.id === cand.id);
  /* v90 — 보직마다 한 시즌에 1명만 계약한다(이미 계약했으면 다른 후보는 이번 시즌 마감) */
  if (!renewal && coachSignedThisSeason(role)) {
    toast('이번 시즌 이 보직은 이미 계약을 마쳤습니다 — 다음 시즌에 새 후보 3명이 리스트업됩니다');
    return null;
  }
  /* v49 — 1년 계약: 계약 중에는 시장이 열렸을 때만 교체(재계약)할 수 있다 */"""
assert old_g in s
s = s.replace(old_g, new_g, 1)

io.open(P, 'w', encoding='utf-8').write(s)
print('coach pool patched')
