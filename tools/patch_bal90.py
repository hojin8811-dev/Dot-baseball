#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v90 — 밸런스: 각성 요구치 상향 · 대회 상금/명성 하향 · 훈련·경기 성장 −22%."""
import io

P = '/workspace/work-kbb-v90/index.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    assert old in s, old[:70]
    s = s.replace(old, new, n)


# ① 각성 게이지 요구치 상향
rep("""function awakenNeed(p) {
  const base = 9 + Math.round((p.hiddenPot || 6) * .5);
  return Math.round(base * (1 + (p.awaken | 0) * .8) * 10) / 10;
}""",
    """function awakenNeed(p) {
  /* v90 — 호진 님 지시: 17~23경기 만에 주전 여럿이 2단계 만개까지 자동 도달해
     `야간 특훈(80%↑)`을 눌러 볼 새가 없었다. 요구치를 약 1.7배로 올려
     시즌 중·후반에 80% 구간에서 직접 터뜨리는 체감을 만든다. */
  const base = 15 + Math.round((p.hiddenPot || 6) * .8);
  return Math.round(base * (1 + (p.awaken | 0) * .8) * 10) / 10;
}""")

# ② 대회 상금·명성 하향(약 38%)
rep("""const TOUR_PRIZES = [
  { r: 3, name: '16강 진입', fund: 150, fame: 5 },
  { r: 4, name: '8강 진입',  fund: 220, fame: 8 },
  { r: 5, name: '4강 진입',  fund: 300, fame: 12 },
  { r: 6, name: '결승 진입', fund: 400, fame: 18 }
];   /* v83 — 16강부터 원정 체류비(120~180)를 건지는 포상으로: 150/220/300/400 */
const TOUR_CHAMP = { fund: 800, fame: 40 };   /* v83 — 1,200 → 800 (한 대회 우승 누적 1,870) */""",
    """const TOUR_PRIZES = [
  /* v90 — 상위권(승률 .70) 대회 상금 8,445만원 인플레 · 하위권과의 양극화 완화를 위해 약 38% 하향 */
  { r: 3, name: '16강 진입', fund: 95,  fame: 3 },
  { r: 4, name: '8강 진입',  fund: 135, fame: 5 },
  { r: 5, name: '4강 진입',  fund: 185, fame: 7 },
  { r: 6, name: '결승 진입', fund: 250, fame: 11 }
];
const TOUR_CHAMP = { fund: 500, fame: 25 };   /* v90 — 800 → 500 · 한 대회 우승 누적 1,165(이전 1,870) */""")

rep("""const TOUR8_PRIZES = [
  { r: 4, name: '4강 진입', fund: 120, fame: 6 },
  { r: 5, name: '결승 진입', fund: 200, fame: 12 },
  { r: 6, name: '준우승', fund: 300, fame: 20 },
  { r: 7, name: '우승', fund: 450, fame: 28, champ: true }
];""",
    """const TOUR8_PRIZES = [
  /* v90 — 봉황대기도 같은 비율(약 38%)로 낮춘다 */
  { r: 4, name: '4강 진입', fund: 75, fame: 4 },
  { r: 5, name: '결승 진입', fund: 125, fame: 7 },
  { r: 6, name: '준우승', fund: 185, fame: 12 },
  { r: 7, name: '우승', fund: 280, fame: 17, champ: true }
];""")

# ③ 명성 획득 축소(경기 · 명문 보너스 · 전지훈련 · 학교 과제)
rep("""  const fame = (won ? 5 : 2) + Math.floor(facLv('stad') / 2);""",
    """  /* v90 — 시즌1 6승 8패에 명성 267 → B급 코치 싹쓸이. 경기 명성 5/2 → 3/1, ★가산 ÷2 → ÷3 */
  const fame = (won ? 3 : 1) + Math.floor(facLv('stad') / 3);""")
rep("""const BOON = { fund: 200, fame: 15 };""",
    """const BOON = { fund: 200, fame: 9 };   /* v90 — 명성 15 → 9 */""")
rep("""  CLUB.fame = R2((CLUB.fame || 0) + (isW ? 8 : 6));""",
    """  CLUB.fame = R2((CLUB.fame || 0) + (isW ? 5 : 4));   /* v90 — 8/6 → 5/4 */""")
rep("""      CLUB.fame = R2((CLUB.fame || 0) + 10);""",
    """      CLUB.fame = R2((CLUB.fame || 0) + 7);   /* v90 — 학교 장기 과제 명성 10 → 7 */""")

# ④ 성장 −22% (훈련 · 경기 출장 · 2군 연습)
rep("""function runTraining() {
  if (!hasClub()) return null;""",
    """/* v90 — 성장 속도 상수. 시즌2 개막에 선발 1·2·3 이 전원 S(80~88)가 되고 야수진이 S/A 도배되던 것
   (호진 님 실플레이 제보)을 막는다. 일반 주전 B~A(65~78), 집중 육성·원석 에이스 1~2명만 S(80~85+). */
const GROW90 = .78;
function runTraining() {
  if (!hasClub()) return null;""")
rep("""    chance = clamp(chance, .12, .88);
    /* 이번 훈련에서 이 선수가 받는 몫""",
    """    chance = clamp(chance, .12, .88) * GROW90;   /* v90 — 훈련 성장 −22% */
    /* 이번 훈련에서 이 선수가 받는 몫""")
rep("""    const got = xpRoll(p, clamp((.22 + perf * .03) * bak, .22, .95) * paceMul(p), idx, bak > 1 ? '실전 백업' : '출장', res.play);""",
    """    const got = xpRoll(p, clamp((.22 + perf * .03) * bak, .22, .95) * paceMul(p) * GROW90, idx, bak > 1 ? '실전 백업' : '출장', res.play);""")
rep("""    const got = xpRoll(p, clamp((.18 + outs * .007 + k * .025) * bak, .18, .95) * paceMul(p), idx, bak > 1 ? '실전 백업' : '출장', res.play);""",
    """    const got = xpRoll(p, clamp((.18 + outs * .007 + k * .025) * bak, .18, .95) * paceMul(p) * GROW90, idx, bak > 1 ? '실전 백업' : '출장', res.play);""")
rep("""    xpRoll(p, (g === 1 ? .15 : .13) * paceMul(p), (Math.random() * 6) | 0, '2군 연습', res.bench);""",
    """    xpRoll(p, (g === 1 ? .15 : .13) * paceMul(p) * GROW90, (Math.random() * 6) | 0, '2군 연습', res.bench);""")

# ⑤ 경제 — 패배 수지 미세 완화(하위권 숨통)
rep("""  winBonus: 16, lossBonus: 3, bonusFameCap: 0.12,""",
    """  winBonus: 16, lossBonus: 5, bonusFameCap: 0.12,""")

io.open(P, 'w', encoding='utf-8').write(s)
print('balance patched')
