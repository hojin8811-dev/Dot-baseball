#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v90 — adminSkipGame 스킵 엔진 교체(타석 단위 시뮬 · 투수 능력 반영 · 타율/체력 정상화)."""
import io, re, sys

P = '/workspace/work-kbb-v90/index.html'
src = io.open(P, encoding='utf-8').read()

START = "/* ══ v54 — 관리자 스킵도 **실제 투구 흐름**을 남긴다"
END = "/* 시즌 경기 스킵 — n경기 즉시 시뮬(공식전 포함) */"
i = src.find(START)
j = src.find(END)
assert i > 0 and j > i, (i, j)

NEW = r'''/* ══ v90 — 관리자 스킵 엔진 정상화(타석 단위 시뮬) ════════════════════════
   v89까지의 문제(호진 님 지시 · QA):
     ① 안타 친 타자만 ab/h 를 적어 **스킵 타율 .839** — 안타 못 친 선발은 pa=0 이라
        condGameConsume 이 그를 '벤치'로 보고 오히려 회복(+15~21)시켰다.
     ② addRuns 가 마운드 투수의 OVR·구위·제구를 무시하고 팀 평균 str 만으로 이닝당 .44 확률
        득점을 뿌려 **S/A급 투수도 방어율 5~8점대**가 됐다.
     ③ 이닝당 투구 수가 13~17구 고정이라 60구 기준 선발이 4이닝 남짓에서 내려갔다.
   이제 하프이닝을 **타석(PA) 단위**로 굴린다 — 등판 투수의 OVR·구위·제구·체력과 상대 타선 OVR
   차이로 삼진·볼넷·안타(단타/2루타/3루타/홈런)·범타를 정하고, 타석마다 그 타자 박스에 ab 를,
   안타마다 h 를 적는다. 투구 수도 타석 길이(2~5구)에서 나오므로 80구 선발이 5~6이닝을 소화한다.
   수비 팀은 자동 불펜 규칙(선발 80구 · 중계 20구 · 9회)을 그대로 태운다(v55 — 상대 팀 포함). */
function skipBattersOf(k) {
  const r2 = st.roster && st.roster[k];
  const pool = ((r2 && (r2.lineup || []).concat(r2.bench || [])) || []).filter(x => x && !x.role && x.name);
  if (pool.length) return pool.slice(0, 9);
  const t = TEAMS[k] || {};
  const ls = (t.lineup || []).filter(x => x && x.name);
  return ls.length ? ls.slice(0, 9) : [{ name: (t.abbr || k) + '타자', ovr: 60 }];
}
/* 그 타자의 '지금' 타격 실력 — OVR 이 있으면 그대로, 없으면 능력치 가중 평균 */
function skipBatStr(b) {
  if (!b) return 60;
  const o = Number(b.ovr);
  if (isFinite(o) && o > 0) return o;
  try { return ovrOf(b) || 60; } catch (e) { return 60; }
}
/* 마운드의 지금 투구 실력 — OVR(55%) + 구위(25%) + 제구(20%), 체력 저하는 pitchStuff 가 이미 반영 */
function skipPitStr(fldK) {
  const pit = st.pit && st.pit[fldK];
  const p = pit && pit.p;
  if (!p) return 60;
  let ps;
  try { ps = pitchStuff(fldK); } catch (e) { ps = { stuff: 65, ctrl: 65 }; }
  let o = Number(p.ovr) || 0;
  if (!o) { try { o = ovrOf(p) || 60; } catch (e) { o = 60; } }
  const stf = isFinite(ps.stuff) ? ps.stuff : 65, ctl = isFinite(ps.ctrl) ? ps.ctrl : 65;
  return clamp(o * .55 + stf * .25 + ctl * .20, 30, 99);
}
/* 한 타석 결과 — 리턴 { k, bb, hit, hr, xb, pit }  (hit 는 안타, hr/xb 는 그중 장타 종류) */
function skipPA(bStr, pStr) {
  const d = clamp((bStr - pStr) / 12, -2.2, 2.2);
  const pK = clamp(.205 - .036 * d, .06, .34);
  const pBB = clamp(.076 + .008 * d, .028, .135);
  const pH = clamp(.262 + .056 * d, .11, .41);
  const r = Math.random();
  const out = { k: 0, bb: 0, hit: 0, hr: 0, xb: 0, pit: 2 + ((Math.random() * 4) | 0) };
  if (r < pK) { out.k = 1; out.pit += (Math.random() < .45 ? 1 : 0); return out; }
  if (r < pK + pBB) { out.bb = 1; out.pit += 1; return out; }
  if (r < pK + pBB + pH) {
    out.hit = 1;                                  /* 단타/2루타/3루타/홈런 구분은 base 상황과 함께 하프 시뮬이 정한다 */
    out.pit += (Math.random() < .5 ? 1 : 0);
    return out;
  }
  /* 범타(땅볼·뜬공) — 병살·희생플라이까지는 굴리지 않는다(스킵은 결과만 남긴다) */
  out.pit += (Math.random() < .3 ? 1 : 0);
  return out;
}
/* 하프이닝 시뮬 — 득점·안타·삼진·볼넷·타석별 결과를 만들고, 투구 수·체력·자동 불펜을 태운다. */
function adminSkipHalf(fldK, inn, already) {
  const keep = { inn: st.inning, half: st.half, stage: st.stage };
  st.inning = inn;
  st.half = (fldK === st.home) ? 'top' : 'bottom';
  st.stage = 'idle';
  const batK = fldK === st.home ? st.away : st.home;
  const mine = fldK === st.my;
  const bats = skipBattersOf(batK);
  const nB = bats.length;
  let bi = ((Math.random() * nB) | 0);            /* 이닝 시작 타자(타순은 스킵에서 고정하지 않는다) */
  const needOut = Math.max(0, 3 - clamp(already | 0, 0, 3));
  const res = { runs: 0, hits: 0, k: 0, bb: 0, err: 0, pitches: 0, paN: 0, rows: [] };
  let outs = 0, guard = 0;
  const b3 = [0, 0, 0];                            /* 1루·2루·3루 주자 */
  while (outs < needOut && guard++ < 40) {
    /* 투구 전 — 수비 팀 자동 불펜 판단(선발 80구 · 중계 20구 · 9회) */
    try { penCheck(fldK); } catch (e) {}
    const pit = st.pit[fldK];
    if (!pit || !pit.p) break;
    const b = bats[bi % nB];
    bi++;
    const pa = skipPA(skipBatStr(b), skipPitStr(fldK));
    res.paN++;
    /* 그 타석의 투구 수를 한 구씩 쌓는다(체력·박스스코어·자동 불펜이 실제 투구와 같은 식) */
    const staminaStat = pit.p.stats && pit.p.stats[5] ? pit.p.stats[5][1] : 70;
    const aceCut = hasT(pit.p, 'ace') ? .82 : 1;
    for (let q = 0; q < pa.pit; q++) {
      const cur = st.pit[fldK];
      if (!cur || !cur.p) break;
      cur.pitches = (cur.pitches | 0) + 1;
      cur.bf = (cur.bf | 0) + 1;
      const cost = .0044 * aceCut * (1 + Math.max(0, (86 - staminaStat)) / 210) * (mine ? (1 - facLv('med') * .03) : 1);
      cur.stam = clamp(cur.stam - cost, 0, 1);
      try { pbPitch(fldK); } catch (e) {}
      res.pitches++;
    }
    const pbx = pBox(fldK);
    const row = { pid: b.pid, name: b.name, ab: 0, h: 0, hr: 0, rbi: 0, k: 0, bb: 0, r: 0 };
    if (pa.k) { outs++; res.k++; row.ab++; row.k++; if (pbx) pbx.k = (pbx.k | 0) + 1; }
    else if (pa.bb) {
      res.bb++; row.bb++;
      if (pbx) pbx.bb = (pbx.bb | 0) + 1;
      /* 밀어내기 */ if (b3[0] && b3[1] && b3[2]) { res.runs++; row.rbi++; b3[2] = 1; }
      else if (b3[0] && b3[1]) b3[2] = 1; else if (b3[0]) b3[1] = 1;
      b3[0] = 1;
    } else if (pa.hit) {
      res.hits++; row.ab++; row.h++;
      if (pbx) pbx.h = (pbx.h | 0) + 1;
      /* 장타 판정 — 타자의 파워로 홈런·2루타·3루타 비율 */
      let pow = 60;
      try { pow = Number(b.stats && b.stats[1] && b.stats[1][1]) || 60; } catch (e) {}
      const hrShare = clamp(.10 + (pow - 60) * .006, .03, .30);
      const xbShare = clamp(.26 + (pow - 60) * .004, .16, .40);
      const rr = Math.random();
      let gained = 0;
      if (rr < hrShare) {                                   /* 홈런 — 타자 포함 전원 득점 */
        gained = 1 + b3[0] + b3[1] + b3[2];
        b3[0] = 0; b3[1] = 0; b3[2] = 0;
        row.hr++; row.r++;
      } else if (rr < hrShare + xbShare * .8) {             /* 2루타 — 3루·2루 득점, 1루 주자는 3루(30%는 득점) */
        gained = b3[2] + b3[1];
        const oneScored = !!(b3[0] && Math.random() < .30);
        if (oneScored) gained++;
        b3[0] = 0; b3[1] = 1; b3[2] = oneScored ? 0 : 1;
      } else if (rr < hrShare + xbShare) {                  /* 3루타 — 전원 득점, 타자는 3루 */
        gained = b3[0] + b3[1] + b3[2];
        b3[0] = 0; b3[1] = 0; b3[2] = 1;
      } else {                                              /* 단타 — 3루 득점 · 2루 45% 득점 · 1루→2루 */
        gained = b3[2] ? 1 : 0;
        const secondScored = !!(b3[1] && Math.random() < .45);
        if (secondScored) gained++;
        const nb1 = 1, nb2 = (b3[0] ? 1 : 0), nb3 = (b3[1] && !secondScored) ? 1 : 0;
        b3[0] = nb1; b3[1] = nb2; b3[2] = nb3;
      }
      res.runs += gained; row.rbi += gained;
    } else {
      outs++; row.ab++;
    }
    res.rows.push(row);
  }
  /* 타자 박스 기록(팀별 bbox) — 타석마다 ab 를 적으므로 스킵 타율이 정상(2~3할대)이 된다 */
  const bb = (st.bbox && st.bbox[batK]) || null;
  if (bb) {
    res.rows.forEach(r => {
      const l = bBox(batK, r.name);
      if (!l) return;
      l.ab = (l.ab | 0) + r.ab;
      l.h = (l.h | 0) + r.h;
      l.hr = (l.hr | 0) + r.hr;
      l.rbi = (l.rbi | 0) + r.rbi;
      l.k = (l.k | 0) + r.k;
      l.bb = (l.bb | 0) + r.bb;
      l.r = (l.r | 0) + r.r;
    });
  }
  st.inning = keep.inn; st.half = keep.half; st.stage = keep.stage;
  return res;
}
/* 경기 중 스킵 — 남은 이닝/공수를 즉시 시뮬해 정상 종료(결과 모달 · 스탯 · 시즌 반영) */
function adminSkipGame() {
  if (!st.started || st.over) return null;
  /* v35 — 일시정지·승부처·리플레이 중에 눌러도 바로 끝난다 */
  st.paused = false; st.manual = null;
  if (typeof REP !== 'undefined' && REP.on) endReplay();
  const from = { inning: st.inning, half: st.half, away: st.score[st.away] || 0, home: st.score[st.home] || 0 };
  /* v38b — [B-08] 진행 중이던 step 의 onEnd 를 한 번만 확정 실행하고 비운다(득점·아웃 누락 방지) */
  try {
    if (st.step && typeof st.step.onEnd === 'function' && !st.step._skipped) {
      st.step._skipped = true;
      st.step.onEnd();
    }
  } catch (e) {}
  st.seq = []; st.step = null; st.pendingUI = null; st.auto = false;
  clutchAbort();
  HOLD.phase = null; HOLD.held = false; HOLD.t = 0;
  A.runners.length = 0; A.ball.on = false;
  /* 팀 점수·안타·이닝 스코어 반영 — 안타·삼진·볼넷·타점은 하프 시뮬이 이미 박스에 적었다 */
  const addHalf = (k, half2, inn) => {
    st.score[k] = (st.score[k] || 0) + half2.runs;
    st.hits[k] = (st.hits[k] || 0) + half2.hits;
    const fld = k === st.away ? st.home : st.away;
    const pb = pBox(fld);
    if (pb) { pb.r = (pb.r | 0) + half2.runs; pb.er = (pb.er | 0) + half2.runs; }
    if (Math.random() < .10) { const o = fld; st.errors[o] = (st.errors[o] | 0) + 1; }
    if (!st.line[k]) st.line[k] = [];
    while (st.line[k].length < inn) st.line[k].push(null);
    st.line[k][inn - 1] = (st.line[k][inn - 1] || 0) + half2.runs;
  };
  let inn = st.inning, half = st.half, guard = 0;
  while (guard++ < 40) {
    const batK = half === 'top' ? st.away : st.home;
    const fldK = half === 'top' ? st.home : st.away;
    /* v90 — 이 하프이닝을 **타석 단위**로 시뮬(투구·체력·자동 불펜 포함)한 뒤 점수를 붙인다 */
    const halfRes = adminSkipHalf(fldK, inn, guard === 1 ? (st.outs | 0) : 0);
    addHalf(batK, halfRes, inn);
    if (half === 'top') {
      if (inn >= 9 && (st.score[st.home] || 0) > (st.score[st.away] || 0)) break;   /* 9회말 생략 */
      half = 'bottom';
    } else {
      if (inn >= 9 && st.score[st.home] !== st.score[st.away]) break;
      if (inn >= 12) break;
      inn++; half = 'top';
    }
  }
  st.inning = Math.min(12, inn); st.half = half;
  st.outs = 0; st.ball = 0; st.strike = 0; st.bases = [null, null, null];
  finishGame('관리자 스킵');
  updateHud();
  return { from, to: { inning: st.inning, half: st.half, away: st.score[st.away] || 0, home: st.score[st.home] || 0 } };
}
'''

src = src[:i] + NEW + src[j:]
io.open(P, 'w', encoding='utf-8').write(src)
print('patched skip engine', i, j)
