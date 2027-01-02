/* 꼬마베이스볼 v156 — v1.2 숨은 재능 로직 (talent_v12.js)
 * 정본: q_spec/talents_20.json, newspaper_one_liners_20.md, bui_implementation_one_page.md
 * 원칙: 재능은 판정식 일시 보정 전용. ovrOf()·retune()·p.stats·p.pot·스카우트 별에 쓰지 않는다.
 * 1인 1재능: p.hiddenTalentV12 = {id, state:'hidden|revealed|evolved', assignedSeason, revealedAt, progress, originId?}
 */
var TalentV12 = (function () {
  function pidOf(p) { return (p && p.pid != null && p.pid !== '') ? p.pid : (p && p.id); }
  'use strict';
  var SCHEMA = 1;
  var WEIGHT_BASIS = 1200;
  var NONE_W = 480;
  var EVOLVE_GATE = 0.4270914797; // 약점형 진화 목표 비율 (튜닝 가능: 문턱)
  var EVENT_RATE_SCALE = 1;        // 이벤트 발동률 배율 (튜닝 가능)

  // 20종 테이블 (talents_20.json 그대로). w = weight, tier, pos, evolveTo
  var TALENTS = [
    { id: 'rare_fastball_seed', tier: 'rare', w: 15, pos: ['P'], rate: 0.6, delta: 5, kind: 'pitch_quality', uiTag: '강속구 원석' },
    { id: 'rare_autumn_man', tier: 'rare', w: 15, pos: ['B', 'P'], rate: 0.6, delta: 5, kind: 'player_action', uiTag: '가을의 승부사' },
    { id: 'rare_position_awaken', tier: 'rare', w: 15, pos: ['B', 'P'], rate: 0.6, delta: 5, kind: 'secondary_position', uiTag: '새 자리의 감각' },
    { id: 'rare_late_bloom', tier: 'rare', w: 15, pos: ['B', 'P'], rate: 0.6, delta: 5, kind: 'player_action', uiTag: '늦게 핀 재능' },
    { id: 'conditional_first_pitch_hitter', tier: 'conditional', w: 40, pos: ['B'], rate: 0.25, delta: 1.5, kind: 'batting_action', uiTag: '초구 승부' },
    { id: 'conditional_on_base_machine', tier: 'conditional', w: 40, pos: ['B'], rate: 0.25, delta: 1.5, kind: 'reach_base', uiTag: '끈질긴 출루' },
    { id: 'conditional_clutch_control', tier: 'conditional', w: 40, pos: ['P'], rate: 0.25, delta: 1.5, kind: 'pitch_quality', uiTag: '위기 봉쇄' },
    { id: 'conditional_iron_arm', tier: 'conditional', w: 40, pos: ['P'], rate: 0.25, delta: 1.5, kind: 'pitch_quality', uiTag: '끝까지 던진다' },
    { id: 'conditional_team_mood', tier: 'conditional', w: 40, pos: ['B', 'P'], rate: 0.25, delta: 1.5, kind: 'team_momentum', team: true, uiTag: '더그아웃의 불씨' },
    { id: 'conditional_revenge_drive', tier: 'conditional', w: 40, pos: ['B', 'P'], rate: 0.25, delta: 1.5, kind: 'player_action', uiTag: '다시 만난 승부' },
    { id: 'double_glass_mental_genius', tier: 'double_edge', w: 40, pos: ['B', 'P'], rate: 0.5, delta: 2.5, delta2: -2.5, kind: 'player_action', uiTag: '빛과 흔들림' },
    { id: 'double_lone_wolf', tier: 'double_edge', w: 40, pos: ['B', 'P'], rate: 0.5, delta: 2.5, delta2: -2.5, kind: 'player_action', uiTag: '혼자서 밀어붙임' },
    { id: 'double_big_game', tier: 'double_edge', w: 40, pos: ['B', 'P'], rate: 0.5, delta: 2.5, delta2: -2.5, kind: 'player_action', uiTag: '큰 무대의 얼굴' },
    { id: 'double_slow_starter', tier: 'double_edge', w: 40, pos: ['B', 'P'], rate: 0.5, delta: -2.5, delta2: 2.5, kind: 'player_action', uiTag: '후반에 깨어남' },
    { id: 'double_injury_concern_genius', tier: 'double_edge', w: 40, pos: ['B', 'P'], rate: 0.5, delta: 2.5, delta2: -2.5, kind: 'player_action', uiTag: '재능과 체력' },
    { id: 'double_one_swing', tier: 'double_edge', w: 40, pos: ['B'], rate: 0.5, delta: 2.5, delta2: -2.5, kind: 'batting_outcome', uiTag: '한 번에 뒤집기' },
    { id: 'overcome_yips', tier: 'overcome', w: 45, pos: ['P'], rate: 1, delta: -3, evolveTo: 'evolved_clutch_control', evolvedDelta: 1.5, kind: 'pitch_control', uiTag: '흔들림을 넘다' },
    { id: 'overcome_practice_avoidance', tier: 'overcome', w: 45, pos: ['B', 'P'], rate: 1, delta: -3, evolveTo: 'evolved_sudden_growth', evolvedDelta: 1.5, kind: 'training_gain', uiTag: '다시 잡은 루틴' },
    { id: 'overcome_mental_collapse', tier: 'overcome', w: 45, pos: ['B', 'P'], rate: 1, delta: -3, evolveTo: 'evolved_iron_heart', evolvedDelta: 1.5, kind: 'recovery_error', uiTag: '다시 선 마음' },
    { id: 'overcome_fragile_body', tier: 'overcome', w: 45, pos: ['B', 'P'], rate: 1, delta: -3, evolveTo: 'evolved_stability', evolvedDelta: 1.5, kind: 'condition_recovery', uiTag: '꾸준히 버티다' }
  ];
  var BY_ID = {};
  TALENTS.forEach(function (t) { BY_ID[t.id] = t; });
  // 진화형 ID 는 효과 테이블에 별도 등록 (원 ID 와 동시에 활성화되지 않음)
  var EVOLVED = {
    evolved_clutch_control: { id: 'evolved_clutch_control', name: '위기관리', delta: 1.5, kind: 'pitch_control', originId: 'overcome_yips' },
    evolved_sudden_growth: { id: 'evolved_sudden_growth', name: '벼락성장', delta: 1.5, kind: 'training_gain', originId: 'overcome_practice_avoidance' },
    evolved_iron_heart: { id: 'evolved_iron_heart', name: '강심장', delta: 1.5, kind: 'recovery_error', originId: 'overcome_mental_collapse' },
    evolved_stability: { id: 'evolved_stability', name: '안정감', delta: 1.5, kind: 'condition_recovery', originId: 'overcome_fragile_body' }
  };

  // 신문 한 줄 20종 (newspaper_one_liners_20.md)
  var NEWS = {
    rare_fastball_seed: '두 스트라이크에도 포수의 미트가 움직이지 않았다, 묵직한 직구가 승부를 끝냈다.',
    rare_autumn_man: '마지막 한 경기를 앞두고, 가을의 타석은 오히려 더 단단해졌다.',
    rare_position_awaken: '낯선 자리에서 세 번의 수비를 마친 뒤, 벤치가 먼저 이름을 불렀다.',
    rare_late_bloom: '3학년 마지막 고비, 늦게 핀 방망이가 한 점 차 승부를 뒤집었다.',
    conditional_first_pitch_hitter: '초구부터 방망이가 나갔다, 상대 선발의 계산이 첫 공에 깨졌다.',
    conditional_on_base_machine: '끝까지 공을 골라낸 타석, 끈질긴 출루가 다음 득점의 문을 열었다.',
    conditional_clutch_control: '점수권 주자를 남겨 둔 채 이닝을 닫았다, 위기에서 더 또렷해진 제구였다.',
    conditional_iron_arm: '일흔다섯 번째 공을 넘긴 뒤에도 구위는 꺾이지 않았다.',
    conditional_team_mood: '더그아웃의 한마디가 먼저 불을 붙였다, 타선이 그 기세를 이어받았다.',
    conditional_revenge_drive: '지난 패배의 상대를 다시 만난 날, 마지막 승부는 먼저 웃지 않았다.',
    double_glass_mental_genius: '앞서갈 땐 천재였지만 실책 뒤엔 표정이 먼저 흔들렸다, 재능과 숙제가 함께 드러났다.',
    double_lone_wolf: '혼자 밀어붙인 타석은 날카로웠다, 작전 사인 앞에선 호흡이 숙제로 남았다.',
    double_big_game: '큰 무대에선 첫 공부터 몰아쳤다, 평소 경기의 리듬은 아직 다듬는 중이다.',
    double_slow_starter: '초반엔 공이 멀어 보였지만, 후반부터 타이밍이 살아났다.',
    double_injury_concern_genius: '쉬고 돌아온 날의 구위는 빛났다, 무리한 등판 뒤엔 몸이 먼저 신호를 보냈다.',
    double_one_swing: '담장을 노린 한 번은 넘어갔다, 다음 승부에선 정확한 맞히기가 과제로 남았다.',
    overcome_yips: '손끝이 흔들리던 투수, 면담 뒤 다시 오른 마운드에서 스트라이크를 꽂았다.',
    overcome_practice_avoidance: '훈련장을 비우던 신입생이 먼저 배트를 들었다, 세 번의 반복 끝에 타구가 달라졌다.',
    overcome_mental_collapse: '실점 뒤 고개를 떨구던 선수가 다시 섰다, 이번엔 끝내 삼진으로 이닝을 지켰다.',
    overcome_fragile_body: '자주 지쳤던 1학년이 회복 계획을 지켜냈다, 시즌 마지막까지 자리를 지켰다.'
  };

  // ---- 안정 해시·PRNG (저장된 시드 기반, 재로드 시 동일 결과) ----
  function hash32(str) {
    var h = 0x811c9dc5;
    for (var i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
    return h >>> 0;
  }
  function rngFrom(seedStr) {
    var a = hash32(String(seedStr));
    return function () {
      a = (a + 0x6D2B79F5) >>> 0;
      var t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function clubSeed(clubKey, season, storedSeed) {
    return storedSeed != null ? String(storedSeed) : 'v12|' + clubKey + '|' + season;
  }

  function pickRoll(r) { // r in [0,1200)
    if (r < NONE_W) return null;
    var acc = NONE_W;
    for (var i = 0; i < TALENTS.length; i++) {
      acc += TALENTS[i].w * 1; // weights sum to 720 across 20 talents (see weight check)
      if (r < acc) return TALENTS[i];
    }
    return null;
  }

  // 한 팀·한 시즌 배치 롤. players: 배열(안정 정렬: 호출자가 id 순서 고정 권장)
  // 희귀 후보는 모두 모은 뒤 균등 하나만 남기고 나머지는 재능 없음. 후보 미선택 시 상한 미소비.
  // 반환: {assigned: [{playerId, talentId|null}], rareKept, seedUsed}
  function rollTalentV12(players, clubKey, season, storedSeed) {
    var seed = clubSeed(clubKey, season, storedSeed);
    var rnd = rngFrom(seed);
    var rows = players.map(function (p) {
      var r = Math.floor(rnd() * WEIGHT_BASIS);
      var t = pickRoll(r);
      return { playerId: pidOf(p), talent: t };
    });
    var rareIdx = [];
    rows.forEach(function (row, i) { if (row.talent && row.talent.tier === 'rare') rareIdx.push(i); });
    var rareKept = null;
    if (rareIdx.length > 1) {
      var pick = rareIdx[Math.floor(rnd() * rareIdx.length)];
      rareIdx.forEach(function (i) { if (i !== pick) rows[i].talent = null; });
      rareKept = rows[pick].playerId;
    } else if (rareIdx.length === 1) rareKept = rows[rareIdx[0]].playerId;
    return {
      assigned: rows.map(function (row) { return { playerId: row.playerId, talentId: row.talent ? row.talent.id : null }; }),
      rareKept: rareKept,
      seedUsed: seed
    };
  }

  // 부여: p.hiddenTalentV12 한 칸. 이미 있으면 건드리지 않는다(재롤 금지).
  function assignTalentV12(p, talentId, season) {
    if (p.hiddenTalentV12) return p.hiddenTalentV12;
    if (!talentId) return null;
    p.hiddenTalentV12 = { id: talentId, state: 'hidden', assignedSeason: season, revealedAt: null, progress: 0 };
    return p.hiddenTalentV12;
  }

  // 공개: 실제 revealTrigger 발생(ctx.triggerMet)일 때 한 번만 기록
  function revealTalentV12(p, ctx) {
    var h = p.hiddenTalentV12;
    if (!h || h.state !== 'hidden' || !ctx || !ctx.triggerMet) return null;
    h.state = 'revealed';
    h.revealedAt = ctx.when || null;
    return { playerId: pidOf(p), season: ctx.season, talentId: h.id, eventKey: ctx.eventKey || 'reveal' };
  }

  // 진화: 약점형만. 면담 2회 + 조건 충족 + 문턱(EVOLVE_GATE 기반 안정 해시) 통과 시 id 교체. 원 효과와 동시 적용 없음.
  function evolveTalentV12(p, coachLog, usageLog) {
    var h = p.hiddenTalentV12;
    if (!h || h.state !== 'revealed') return null;
    var t = BY_ID[h.id];
    if (!t || t.tier !== 'overcome' || !t.evolveTo) return null;
    var interviews = coachLog && coachLog.interviewCount ? coachLog.interviewCount : 0;
    if (interviews < 2 || !(usageLog && usageLog.conditionMet)) return null;
    var draw = hash32('evo|' + pidOf(p) + '|' + h.id) / 4294967296;
    if (draw >= EVOLVE_GATE) return null;
    h.originId = h.id;
    h.id = t.evolveTo;
    h.state = 'evolved';
    return { playerId: pidOf(p), from: h.originId, to: h.id };
  }

  // 판정식 일시 보정 전용 delta 반환 (쓰기 없음). 발동은 eventKey 해시로 결정적.
  function applyTalentEventV12(p, ctx) {
    var h = p.hiddenTalentV12;
    if (!h || !ctx) return 0;
    var t = BY_ID[h.id] || EVOLVED[h.id];
    if (!t) return 0;
    if (t.pos && ctx.pos && t.pos.indexOf(ctx.pos) < 0) return 0;
    if (!ctx.eventKey || !ctx.triggerMet) return 0;
    var rate = Math.min(1, (t.rate || 0) * EVENT_RATE_SCALE);
    var u = hash32('ev|' + pidOf(p) + '|' + h.id + '|' + ctx.eventKey) / 4294967296;
    if (u >= rate) return 0;
    if (EVOLVED[h.id]) return EVOLVED[h.id].delta;
    if (t.tier === 'overcome') return t.delta;
    if (t.tier === 'double_edge') return ctx.negativeSide ? t.delta2 : t.delta;
    return t.delta;
  }

  // 팀 버프: 분위기메이커 최댓값 1명만, 동률은 안정 ID 순. 반환 {playerId, delta} 또는 null
  function teamTalentBuffV12(team, ctx) {
    if (!ctx || !ctx.rally || !(ctx.scoreDiff <= 0)) return null;
    var best = null;
    (team || []).forEach(function (p) {
      var h = p.hiddenTalentV12;
      if (!h || h.id !== 'conditional_team_mood') return;
      var u = hash32('mood|' + pidOf(p) + '|' + ctx.eventKey) / 4294967296;
      if (u >= 0.25 * EVENT_RATE_SCALE) return;
      if (!best || 1.5 > best.delta || (1.5 === best.delta && String(pidOf(p)) < String(best.playerId))) {
        best = { playerId: pidOf(p), delta: 1.5 };
      }
    });
    return best;
  }

  // 신문 한 줄: playerId+season+talentId+eventKey 중복 차단. seenSet 은 배열 또는 객체로 보관.
  function talentMomentV12(p, season, talentId, eventKey, seenList) {
    var key = [pidOf(p), season, talentId, eventKey].join('|');
    if (seenList.indexOf(key) >= 0) return null;
    seenList.push(key);
    return { key: key, text: NEWS[talentId] || null, talentId: talentId };
  }

  // 25인 ★5 상한 (성장·각성·비시즌 경로 공통 호출). starOf(p)/setStar(p,v) 는 호출자 제공.
  function capFiveStarsV12(roster, starOf, setStar, max) {
    var cap = max == null ? 5 : max;
    var fives = roster.filter(function (p) { return starOf(p) >= 5; });
    if (fives.length <= cap) return 0;
    // 안정 정렬: 해시 순으로 남길 선수를 정함
    fives.sort(function (a, b) { return hash32('star|' + a.id) - hash32('star|' + b.id); });
    var demoted = fives.slice(cap);
    demoted.forEach(function (p) { setStar(p, 4); });
    return demoted.length;
  }

  var api = {
    SCHEMA: SCHEMA, TALENTS: TALENTS, BY_ID: BY_ID, EVOLVED: EVOLVED, NEWS: NEWS,
    NONE_W: NONE_W, WEIGHT_BASIS: WEIGHT_BASIS, EVOLVE_GATE: EVOLVE_GATE,
    rollTalentV12: rollTalentV12, assignTalentV12: assignTalentV12,
    revealTalentV12: revealTalentV12, evolveTalentV12: evolveTalentV12,
    applyTalentEventV12: applyTalentEventV12, teamTalentBuffV12: teamTalentBuffV12,
    talentMomentV12: talentMomentV12, capFiveStarsV12: capFiveStarsV12,
    hash32: hash32, rngFrom: rngFrom
  };
  api.BY_ID = BY_ID; api.EVOLVED = EVOLVED;
  return api;
})();
if (typeof module !== 'undefined' && module.exports) module.exports = TalentV12;

/* ---- v156 append: 저장 정규화 · ★5 상한 · 첫 부임 화면 (talent_v12.js) ---- */
(function (T) {
  function hasKey(p) { return !!p && Object.prototype.hasOwnProperty.call(p, 'hiddenTalentV12'); }
  function roster(c) { return (c.bat || []).concat(c.pit || []).filter(Boolean); }
  T.ensureClubKeysV12 = function (c) {
    if (!c || typeof c !== 'object') return c;
    if (!c.playerManagerV12) c.playerManagerV12 = { schema: 1, eyeState: 'dormant', eyeRevealAt: null };
    if (c.talentSchemaV12 == null) c.talentSchemaV12 = 1;
    return c;
  };
  // 25인 ★5 상한: scoutStars 를 쓰되 ★5 초과분은 p.starCapV12 플래그로 ★4 표시(ovr·pot·stats 불변)
  T.capFiveStarsRosterV12 = function (c, max) {
    if (typeof scoutStars !== 'function') return 0;
    var cap = max == null ? 5 : max, list = roster(c);
    list.forEach(function (p) { p.starCapV12 = 0; });
    var fives = list.filter(function (p) { return scoutStars(p) >= 5; });
    if (fives.length <= cap) return 0;
    fives.sort(function (a, b) {
      var d = (typeof scoutScoreOf === 'function' ? scoutScoreOf(b) - scoutScoreOf(a) : 0);
      return d !== 0 ? d : (String(a.id) < String(b.id) ? -1 : 1);
    });
    fives.slice(cap).forEach(function (p) { p.starCapV12 = 1; });
    return fives.length - cap;
  };
  // 저장 직전·불러온 직후 정규화. 옛 저장(talentSchemaV12 없음)은 기본값만, 재롤 금지.
  // 신규 선수(키 없음)만 저장된 시드로 한 번 롤하고 결과를 바로 저장 상태에 남긴다.
  T.normalizeClubV12 = function (c) {
    if (!c || typeof c !== 'object') return c;
    var firstMigration = c.talentSchemaV12 == null;
    T.ensureClubKeysV12(c);
    var list = roster(c);
    list.forEach(function (p) {
      if (Array.isArray(p.talents) && p.talents.length === 0) delete p.talents; // 1단계 빈 배열 통일
    });
    if (firstMigration) {
      list.forEach(function (p) { if (!hasKey(p)) p.hiddenTalentV12 = null; });
    } else {
      var fresh = list.filter(function (p) { return !hasKey(p); });
      if (fresh.length) {
        if (!c.talentSeedV12) c.talentSeedV12 = Math.random().toString(36).slice(2, 12);
        var season = c.season || c.seasonNo || 1;
        var res = T.rollTalentV12(fresh, String(c.school || c.schoolId || 'club'), season, c.talentSeedV12);
        res.assigned.forEach(function (a, i) {
          var p = fresh[i];
          if (a.talentId) T.assignTalentV12(p, a.talentId, season); else p.hiddenTalentV12 = null;
        });
      }
    }
    /* v156f — 강등 없음 */ 0;
    return c;
  };
})(TalentV12);

/* ---- v156 UI: 첫 부임 화면 (mobile_ui_flow_390x844 그대로) ---- */
(function (T) {
  var CSS = ''
  + '.v12-root{position:fixed;inset:0;z-index:9000;background:#fdf6e3;color:#1b2a4a;font-family:inherit;display:flex;flex-direction:column;box-sizing:border-box;}'
  + '.v12-head{height:56px;display:flex;align-items:center;gap:8px;padding:0 8px 0 16px;border-bottom:2px solid #1b2a4a;background:#fff9ec;box-sizing:border-box;}'
  + '.v12-title{flex:1;font-size:20px;font-weight:700;line-height:1.25;white-space:normal;word-break:keep-all;}'
  + '.v12-btn-ico{min-width:44px;min-height:44px;border:2px solid #1b2a4a;background:#fff;color:#1b2a4a;border-radius:10px;font-size:18px;font-weight:700;cursor:pointer;}'
  + '.v12-body{flex:1;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:12px 16px 12px;box-sizing:border-box;}'
  + '.v12-card{width:100%;box-sizing:border-box;background:#fffaf0;border:2px solid #1b2a4a;border-radius:14px;padding:14px;margin:0 0 12px;}'
  + '.v12-badge{display:inline-block;background:#cfe8ff;color:#1b2a4a;border:1.5px solid #1b2a4a;border-radius:999px;padding:4px 10px;font-size:13px;font-weight:700;line-height:1.3;margin-bottom:8px;white-space:normal;}'
  + '.v12-badge.o{background:#b83e00;color:#fff;border-color:#b83e00;}'
  + '.v12-text{font-size:15px;line-height:1.55;margin:0;word-break:keep-all;}'
  + '.v12-facts{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 0;padding:0;list-style:none;}'
  + '.v12-facts li{font-size:13px;line-height:1.4;background:#fff;border:1.5px solid #1b2a4a;border-radius:8px;padding:6px 8px;font-variant-numeric:tabular-nums;}'
  + '.v12-coach{display:flex;gap:12px;align-items:flex-start;}'
  + '.v12-portrait{width:56px;height:56px;min-width:56px;border-radius:12px;border:2px solid #1b2a4a;background:#cfe8ff;display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:700;}'
  + '.v12-labels{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px;}'
  + '.v12-labels span{font-size:13px;background:#fff;border:1.5px solid #1b2a4a;border-radius:999px;padding:4px 10px;line-height:1.3;}'
  + '.v12-eye-state{font-size:34px;font-weight:700;letter-spacing:2px;font-variant-numeric:tabular-nums;margin:4px 0;min-height:44px;}'
  + '.v12-bloom{animation:v12bloom 100ms ease-out 1;}'
  + '@keyframes v12bloom{from{opacity:.3;transform:scale(.96);}to{opacity:1;transform:scale(1);}}'
  + '.v12-row{display:flex;flex-direction:column;gap:8px;margin-top:10px;}'
  + '.v12-sbtn{min-height:44px;border:2px solid #1b2a4a;background:#fff;color:#1b2a4a;border-radius:10px;font-size:15px;font-weight:700;padding:8px 10px;cursor:pointer;line-height:1.3;}'
  + '.v12-cta-wrap{position:sticky;bottom:0;background:#fdf6e3;border-top:2px solid #1b2a4a;padding:10px 16px calc(10px + env(safe-area-inset-bottom,0px));box-sizing:border-box;}'
  + '.v12-cta{width:100%;min-height:56px;border:2px solid #1b2a4a;border-radius:14px;background:#b83e00;color:#fff;font-size:18px;font-weight:700;cursor:pointer;transition:transform 120ms ease-out;}'
  + '.v12-cta:active{transform:scale(.96);}'
  + '.v12-cta:focus-visible,.v12-sbtn:focus-visible,.v12-btn-ico:focus-visible{outline:3px solid #1b2a4a;outline-offset:2px;}'
  + '@media (prefers-reduced-motion: reduce){.v12-bloom{animation:none;}.v12-cta{transition:none;}.v12-cta:active{transform:none;}}';
  var styled = false;
  function ensureStyle() {
    if (styled || typeof document === 'undefined') return;
    var s = document.createElement('style'); s.id = 'v12-style'; s.textContent = CSS;
    document.head.appendChild(s); styled = true;
  }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (ch) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]; }); }
  // 감독의 눈 상태: dormant → ??? , bloomed → 번쩍 개화 (선택 결과를 자동 적용하지 않음)
  T.eyeStateTextV12 = function (eyeState) { return eyeState === 'bloomed' ? '개화' : '???'; };
  // opts: {schoolName, coachName, eyeState, onClose, onLineup, onAnalysis, onPrepare}
  T.renderFirstDayV12 = function (parent, opts) {
    ensureStyle();
    var o = opts || {};
    var root = document.createElement('div');
    root.className = 'v12-root'; root.id = 'v12-firstday'; root.setAttribute('role', 'dialog'); root.setAttribute('aria-label', '모교의 새 감독');
    var eye = o.eyeState === 'bloomed';
    root.innerHTML =
      '<header class="v12-head"><h1 class="v12-title">모교의 새 감독' + (o.schoolName ? ' · ' + esc(o.schoolName) : '') + '</h1>'
      + '<button type="button" class="v12-btn-ico" id="v12-close" aria-label="닫기">✕</button></header>'
      + '<main class="v12-body">'
      + '<section class="v12-card"><span class="v12-badge o">프로 무대에 선 첫 졸업생</span>'
      + '<p class="v12-text">이 학교에서 프로가 된 첫 졸업생. 은퇴한 지금, 꼴찌에 멈춘 모교를 다시 일으키러 돌아왔습니다.</p>'
      + '<ul class="v12-facts"><li>출신: 이 학교 졸업생</li><li>현재 역할: 감독</li><li>목표: 꼴찌 탈출</li></ul></section>'
      + '<section class="v12-card"><div class="v12-coach"><div class="v12-portrait" aria-hidden="true">' + esc((o.coachName || '코').slice(0, 1)) + '</div>'
      + '<div><span class="v12-badge">수석코치</span><p class="v12-text">훈련 계획과 상대 전력은 내가 챙길게. 면담도 맡지. 타순과 작전은 감독님이 정해.</p></div></div>'
      + '<div class="v12-labels"><span>훈련</span><span>상대 분석</span><span>면담 조언</span></div></section>'
      + '<section class="v12-card"><p class="v12-text" style="font-weight:700">감독의 눈</p>'
      + '<div class="v12-eye-state' + (eye ? ' v12-bloom' : '') + '" id="v12-eye">' + T.eyeStateTextV12(o.eyeState) + '</div>'
      + '<p class="v12-text">상대의 습관을 읽으면 깨어납니다.</p>'
      + '<div class="v12-row"><button type="button" class="v12-sbtn" id="v12-lineup">라인업 보기</button>'
      + '<button type="button" class="v12-sbtn" id="v12-analysis">상대 분석 듣기</button></div></section>'
      + '<section class="v12-card"><p class="v12-text">상대 선발은 초구에 승부를 자주 걸어요.</p>'
      + '<p class="v12-text">첫 타석부터 기다릴지, 먼저 노릴지는 감독님이 정하세요.</p></section>'
      + '</main>'
      + '<div class="v12-cta-wrap"><button type="button" class="v12-cta" id="v12-prepare">첫 경기 준비</button></div>';
    parent.appendChild(root);
    function on(id, fn) { var el = root.querySelector('#' + id); if (el && fn) el.addEventListener('click', fn); }
    on('v12-close', o.onClose); on('v12-lineup', o.onLineup); on('v12-analysis', o.onAnalysis); on('v12-prepare', o.onPrepare);
    return root;
  };
})(TalentV12);

/* ---- v156 append 2: 첫 부임 진입 · 입단 시 1회 부여 ---- */
(function (T) {
  T.onNewClubV12 = function (c) {
    if (!c) return;
    T.ensureClubKeysV12(c);
    if (c.playerManagerV12.introShown) return;
    T.renderFirstDayV12(document.body, {
      schoolName: c.name || c.nick || '', coachName: '', eyeState: 'dormant',
      onClose: function () { T.closeFirstDayV12(c); },
      onPrepare: function () { T.closeFirstDayV12(c); }
    });
  };
  T.closeFirstDayV12 = function (c) {
    var r = document.getElementById('v12-firstday'); if (r) r.remove();
    if (c && c.playerManagerV12) c.playerManagerV12.introShown = true;
    if (typeof saveClub === 'function') { try { saveClub(); } catch (e) {} }
  };
  // 입단 확정 시점 1회 부여. 희귀 상한은 시즌당 신규 최대 1명(부여된 건만 소비).
  T.assignOnJoinV12 = function (p, c) {
    if (!p || !c || Object.prototype.hasOwnProperty.call(p, 'hiddenTalentV12')) return null;
    T.ensureClubKeysV12(c);
    if (!c.talentSeedV12) c.talentSeedV12 = Math.random().toString(36).slice(2, 12);
    var season = c.season || c.seasonNo || 1;
    var st = c.playerManagerV12.rareSeasonV12 || {};
    if (st.season !== season) { st = { season: season, used: 0 }; c.playerManagerV12.rareSeasonV12 = st; }
    var key = String(c.school || c.schoolId || 'club');
    var res = T.rollTalentV12([p], key + '|join|' + (p.pid || p.name || ''), season, c.talentSeedV12);
    var tid = res.assigned[0].talentId;
    var t = tid ? T.BY_ID[tid] : null;
    if (t && t.tier === 'rare') { if (st.used >= 1) tid = null; else st.used += 1; }
    if (tid) T.assignTalentV12(p, tid, season); else p.hiddenTalentV12 = null;
    return p.hiddenTalentV12;
  };
})(TalentV12);

/* ---- v156 append 3: 경기 보고서 재능 공개(프록시) · 신문 한 줄 ---- */
(function (T) {
  // 주의: 실제 revealTrigger 이벤트 로그는 현 엔진에 없어, 출전 선수에 rate 확률로 공개하는 프록시다.
  T.reportMomentV12 = function (st, rep, c) {
    if (!c || !rep) return null;
    T.ensureClubKeysV12(c);
    if (!c.talentNewsKeysV12) c.talentNewsKeysV12 = [];
    var play = (st && st.xp && st.xp.play) || [];
    var inPlay = {};
    play.forEach(function (x) { var id = x && (x.pid != null ? x.pid : x); if (id != null) inPlay[String(id)] = true; });
    var season = c.season || c.seasonNo || 1;
    var roster = (c.bat || []).concat(c.pit || []);
    var out = null;
    roster.forEach(function (p) {
      if (out || !p || !p.hiddenTalentV12 || p.hiddenTalentV12.state !== 'hidden') return;
      if (!inPlay[String(p.pid)]) return;
      var t = T.BY_ID[p.hiddenTalentV12.id];
      if (!t) return;
      var key = String(rep.at || 0) + '|' + p.pid;
      var u = T.hash32('reveal|' + p.pid + '|' + key) / 4294967296;
      if (u >= t.rate) return;
      T.revealTalentV12(p, { triggerMet: true, when: rep.at, season: season, eventKey: 'reveal' });
      var m = T.talentMomentV12(p, season, t.id, 'reveal', c.talentNewsKeysV12);
      if (m) out = { playerId: p.pid, name: p.name, talentId: t.id, uiTag: t.uiTag, text: m.text };
    });
    if (out) rep.talentMoment = out;
    return out;
  };
})(TalentV12);

/* ---- v156b: 1회 부여(옛 저장 포함) · AI 128교 부여 · 옛 저장 1회 안내 ---- */
(function (T) {
  function keyOf(p) { return p ? p.hiddenTalentV12 : undefined; }
  function roster(c) { return (c.bat || []).concat(c.pit || []).filter(Boolean); }
  T.normalizeClubV12 = function (c) {
    if (!c || typeof c !== 'object') return c;
    var firstTime = c.talentSchemaV12 == null;
    T.ensureClubKeysV12(c);
    var list = roster(c);
    list.forEach(function (p) { if (p && Array.isArray(p.talents) && p.talents.length === 0) delete p.talents; });
    if (!c.talentSeedV12) c.talentSeedV12 = Math.random().toString(36).slice(2, 12);
    var season = c.season || c.seasonNo || 1;
    var key = String(c.school || c.schoolId || 'club');
    if (!c.talentGrantV12) {
      // 1회 부여: 키가 없거나 null 인 선수 전원을 저장 시드로 한 번 롤. 이후 재롤 0.
      var targets = list.filter(function (p) { return p && keyOf(p) == null; });
      if (targets.length) {
        var res = T.rollTalentV12(targets, key + '|grant', season, c.talentSeedV12);
        res.assigned.forEach(function (a, i) {
          var p = targets[i];
          if (a.talentId) T.assignTalentV12(p, a.talentId, season); else p.hiddenTalentV12 = null;
        });
      }
      c.talentGrantV12 = 1;
      if (firstTime && !(c.playerManagerV12 && c.playerManagerV12.introShown)) {
        c.playerManagerV12.introPending = true;
        if (typeof document !== 'undefined' && !window.__v12Intro) {
          window.__v12Intro = 1;
          setTimeout(function () { T.showIntroOnceV12(c); }, 800);
        }
      }
    } else {
      // 이후 경로: 키가 아예 없는 선수만 1회 부여(null 은 이미 확정이라 건드리지 않음)
      list.forEach(function (p) { if (p && keyOf(p) === undefined) T.assignOnJoinV12(p, c); });
    }
    /* v156f — 강등 없음 */ 0;
    return c;
  };
  T.showIntroOnceV12 = function (c) {
    if (!c || !c.playerManagerV12 || c.playerManagerV12.introShown) return;
    if (document.getElementById('v12-firstday')) return;
    T.renderFirstDayV12(document.body, {
      schoolName: c.name || c.nick || '', coachName: '', eyeState: 'dormant',
      onClose: function () { T.closeFirstDayV12(c); }, onPrepare: function () { T.closeFirstDayV12(c); }
    });
  };
  // AI 학교 팀: 생성 때 안정 시드(학교 번호)로 팀 단위 1회 롤. 능력치는 건드리지 않는다.
  T.grantAiTeamV12 = function (team) {
    if (!team) return null;
    var players = (team.lineup || []).concat(team.bench || [], team.rotation || [], team.bullpen || []);
    var todo = players.filter(function (p) { return p && keyOf(p) === undefined; });
    if (!todo.length) return team;
    var res = T.rollTalentV12(todo, 'ai|' + team.school, 1, 'ai-' + team.school);
    res.assigned.forEach(function (a, i) {
      if (a.talentId) T.assignTalentV12(todo[i], a.talentId, 1); else todo[i].hiddenTalentV12 = null;
    });
    return team;
  };
})(TalentV12);

/* ---- v156c: 판정 연결(빠른 시뮬 타석) · 실제 발동 기록 · 트리거는 실제 경기 상태에서 ---- */
(function (T) {
  T.events = [];                          // 이번 경기에서 실제 발동한 재능 이벤트(보고서에서 소비)
  function trig(t, ctx) {               // returns {on, neg}
    var id = t.id, none = { on: false, neg: false };
    switch (id) {
      case 'rare_autumn_man': return { on: !!(ctx.post && ctx.lev), neg: false };
      case 'rare_late_bloom': return { on: !!(ctx.grade === 3 && ctx.lev), neg: false };
      case 'conditional_clutch_control': return { on: !!(ctx.risp && ctx.lev), neg: false };
      case 'conditional_iron_arm': return { on: !!(ctx.pitches >= 75), neg: false };
      case 'conditional_revenge_drive': return { on: !!(ctx.rematch && ctx.lev), neg: false };
      case 'double_glass_mental_genius': return { on: true, neg: !ctx.leading };
      case 'double_big_game': return { on: true, neg: !(ctx.post || ctx.lev) };
      case 'double_slow_starter': return { on: true, neg: ctx.inning >= 5 };
      case 'double_injury_concern_genius': return { on: ctx.cond >= 80 || ctx.cond < 60, neg: ctx.cond < 60 };
      case 'overcome_yips': return { on: !!ctx.lev, neg: false };
      case 'overcome_fragile_body': return { on: !!(ctx.cond < 60), neg: false };
      default: return none;
    }
  }
  T.trigV12 = trig;
  // 한 타석에서 선수 한 명의 재능 delta(0 이면 미발동). 실제 발동은 T.events 에 남긴다.
  T.paDeltaV12 = function (p, pos, ctx, key) {
    var h = p && p.hiddenTalentV12;
    if (!h || !ctx) return 0;
    var t = T.BY_ID[h.id] || T.EVOLVED[h.id];
    if (!t) return 0;
    var g = trig(t, ctx);
    if (!g.on) return 0;
    var d = T.applyTalentEventV12(p, { triggerMet: true, eventKey: key, pos: pos, negativeSide: g.neg });
    if (d) {
      if (h.state === 'hidden') { T.revealTalentV12(p, { triggerMet: true, when: ctx.at || 0, season: ctx.season || 1, eventKey: key }); }
      T.events.push({ playerId: p.pid, name: p.name, talentId: h.id, eventKey: key, pos: pos, delta: d, season: ctx.season || 1, at: ctx.at || 0 });
      if (t.tier === 'overcome') h.progress = (h.progress || 0) + 1;
    }
    return d;
  };
})(TalentV12);

/* ---- v156c 재정의: 실제 발동 → 공개(reveal) 1회 신문 · 이벤트 소비 ---- */
(function (T) {
  T.paDeltaV12 = function (p, pos, ctx, key) {
    var h = p && p.hiddenTalentV12;
    if (!h || !ctx) return 0;
    var t = T.BY_ID[h.id] || T.EVOLVED[h.id];
    if (!t) return 0;
    var g = T.trigV12(t, ctx);
    if (!g.on) return 0;
    var shim = { id: p.pid || pidOf(p), hiddenTalentV12: h };
    var d = T.applyTalentEventV12(shim, { triggerMet: true, eventKey: key, pos: pos, negativeSide: g.neg });
    if (!d) return 0;
    var first = h.state === 'hidden';
    if (first) T.revealTalentV12(shim, { triggerMet: true, when: ctx.at || 0, season: ctx.season || 1, eventKey: key });
    if (t.tier === 'overcome') h.progress = (h.progress || 0) + 1;
    T.events.push({ playerId: p.pid, name: p.name, talentId: h.id, uiTag: t.uiTag, kind: first ? 'reveal' : 'act', delta: d, season: ctx.season || 1, at: ctx.at || 0 });
    return d;
  };
  // 경기 보고서 소비: 첫 공개(reveal)만 신문 한 줄. 같은 playerId+season+talentId+eventKey 는 한 번만.
  T.reportMomentV12 = function (st, rep, c) {
    if (!c || !rep) return null;
    T.ensureClubKeysV12(c);
    if (!c.talentNewsKeysV12) c.talentNewsKeysV12 = [];
    var ev = T.events.splice(0, T.events.length), out = null;
    ev.forEach(function (e) {
      if (out || e.kind !== 'reveal') return;
      var m = T.talentMomentV12({ id: e.playerId }, e.season, e.talentId, 'reveal', c.talentNewsKeysV12);
      if (m) out = { playerId: e.playerId, name: e.name, talentId: e.talentId, uiTag: e.uiTag, text: m.text };
    });
    if (out) rep.talentMoment = out;
    return out;
  };
})(TalentV12);

/* ---- v156d: 판정 보정(planPlay·clutchPlan) · 수석코치 면담 · 진화 조건 ---- */
(function (T) {
  T.PB = 0.15;                       // 재능 delta → 판정 확률 보정 계수(원 능력치 불변, 판정에만)
  T.OFF = false;                     // A/B 실측용 스위치(true 면 재능 보정 0)
  var _paDelta = T.paDeltaV12;
  T.paDeltaV12 = function (p, pos, ctx, key) {
    if (T.OFF) return 0;
    var d = _paDelta(p, pos, ctx, key);
    if (T.events.length > 200) T.events.splice(0, T.events.length - 200);
    return d;
  };
  // 한 투구(판정)마다 타자·투수 양쪽 재능을 평가. 반환 c/e/pw 는 타자 보정, p 는 투수 구위 보정.
  T.planBiasV12 = function (b, pit, ctx, side) {
    var out = { c: 0, e: 0, pw: 0, p: 0 };
    if (T.OFF || !ctx) return out;
    var key = 'pv|' + (ctx.season || 1) + '|' + Math.random().toString(36).slice(2, 10);
    var db = b ? T.paDeltaV12(b, 'B', ctx, key + 'b') : 0;
    var dp = pit ? T.paDeltaV12(pit, 'P', ctx, key + 'p') : 0;
    out.c = db * T.PB; out.e = db * T.PB * 0.5; out.pw = db * T.PB * 0.5; out.p = dp * T.PB;
    out.db = db; out.dp = dp;
    return out;
  };
  // 수석코치 면담 1회 기록(시즌당 선수 1회). 진화 조건: 면담 2회 + 재능이 실제로 3번 발동(progress>=3).
  T.interviewV12 = function (p, club) {
    var h = p && p.hiddenTalentV12;
    if (!h) return { ok: false, why: '재능 없음' };
    if (h.state === 'evolved') return { ok: false, why: '이미 진화' };
    var season = (typeof seasonNo === 'function') ? seasonNo() : 1;
    var pid = (p.pid != null && p.pid !== '') ? p.pid : p.id;
    club.talentCoachLogV12 = club.talentCoachLogV12 || [];
    var log = club.talentCoachLogV12;
    if (log.some(function (x) { return x.pid === pid && x.season === season; })) return { ok: false, why: '이번 시즌 면담 완료' };
    log.push({ pid: pid, season: season });
    var count = log.filter(function (x) { return x.pid === pid; }).length;
    var ev = T.evolveTalentV12(p, { interviewCount: count }, { conditionMet: (h.progress || 0) >= 3 });
    return { ok: true, count: count, progress: h.progress || 0, evolved: ev };
  };
  function mountInterview(pid, pObj) {
    var m = document.querySelector('#modal.show');
    if (!m || pObj || typeof CLUB === 'undefined' || !CLUB) return;
    var p = (typeof findAny === 'function') ? findAny(pid) : null;
    if (!p || !p.hiddenTalentV12 || m.querySelector('#v12-interview')) return;
    var btn = document.createElement('button');
    btn.id = 'v12-interview'; btn.type = 'button';
    btn.textContent = '수석코치 면담';
    btn.style.cssText = 'min-width:48px;min-height:48px;margin:8px 0;padding:0 14px;font-size:15px;';
    btn.onclick = function () {
      var r = T.interviewV12(p, CLUB);
      var msg = !r.ok ? r.why : ('면담 ' + r.count + '회 · 재능 발동 ' + r.progress + '회' + (r.evolved ? ' · 재능이 진화했습니다' : ''));
      if (typeof toast === 'function') toast(msg);
      btn.disabled = true; btn.textContent = r.ok ? '면담 완료' : r.why;
      try { if (typeof saveClub === 'function') saveClub(); } catch (e) {}
    };
    m.appendChild(btn);
  }
  window.addEventListener('load', function () {
    var orig = window.openDetail;
    if (typeof orig !== 'function') return;
    window.openDetail = function (pid, pObj, list) {
      var r = orig.apply(this, arguments);
      try { mountInterview(pid, pObj); } catch (e) {}
      return r;
    };
  });
})(TalentV12);

/* ---- v156f: ★5 상한(2명) — 유입 경로에서 컷. 성장 돌파는 강등하지 않음 ----
   · 창단(onNewClubV12): 상한 초과 ★5 는 생성 단계에서 재추첨 교체 (ovr/pot 사후 수정 없음)
   · 신입생(newFreshman 래퍼): 재학생 ★5 가 2명이면 새 ★5 후보 재추첨, 실패 시 후보 컷
   · 드래프트 지명(draftPick 래퍼): 재학생 ★5 2명이면 ★5 후보 입학 예약 거부
   · AI 128교 생성(grantAiTeamV12): 팀 ★5 가 2명 넘으면 생성 단계 재추첨 */
(function (T) {
  T.STAR5_CAP = 2; T.CAP_OFF = false; T.capStats = { reroll: 0, cut: 0, draftRej: 0, aiReroll: 0, clubReroll: 0 };
  function five(p) {
    /* v156f — 게임 초기화 중(CLUB 선언 전) AI 학교 생성에서 scoutStars 가 예외를 던지므로 false 처리 */
    if (!p || typeof scoutStars !== 'function') return false;
    try { return scoutStars(p) >= 5; } catch (e) { return false; }
  }
  function rosterOf(c) { return ((c && c.bat) || []).concat((c && c.pit) || []).filter(Boolean); }
  function fiveN(list) { return (list || []).filter(five).length; }
  T.isFiveV12 = five; T.fiveCountV12 = fiveN;
  function regenLike(old, str, nums) {
    return old.role ? mkPitcher(old.role, str, nums) : mkBatter(old.pos || 'C', str, nums);
  }
  // 여러 배열(타자·투수·벤치…)에 걸쳐 전체 ★5 를 세고, 상한 뒤의 ★5 만 생성 단계에서 재추첨
  function capArrays(arrs, str, nums) {
    var seen = 0;
    arrs.forEach(function (arr) {
      for (var i = 0; i < arr.length; i++) {
        var p = arr[i];
        if (!five(p)) continue;
        seen++;
        if (seen <= T.STAR5_CAP) continue;
        var np = null;
        for (var t = 0; t < 80 && (!np || five(np)); t++) np = regenLike(p, str, nums);
        if (np && !five(np)) { np.num = p.num; np.grade = p.grade; arr[i] = np; T.capStats.aiReroll++; }
      }
    });
  }
  var origGrant = T.grantAiTeamV12;
  T.grantAiTeamV12 = function (team) {
    var r = origGrant ? origGrant.apply(this, arguments) : team;
    if (T.CAP_OFF || !team) return r;
    var slots = [team.lineup || [], team.bench || [], team.rotation || [], team.bullpen || []];
    if (fiveN([].concat(slots[0], slots[1], slots[2], slots[3])) <= T.STAR5_CAP) return r;
    capArrays(slots, team.str || 0.5, new Set());
    return r;
  };
  T.onNewClubV12Cap = function (c) {
    if (T.CAP_OFF || !c) return;
    if (fiveN(rosterOf(c)) <= T.STAR5_CAP) return;
    capArrays([c.bat || [], c.pit || []], 0.5, new Set());
  };
  T.installStarCapV12 = function () {
    if (T.__capInstalled) return; T.__capInstalled = true;
    var origNF = window.newFreshman;
    if (typeof origNF === 'function') window.newFreshman = function (pos, role) {
      var out = origNF.apply(this, arguments), tries = 0;
      while (!T.CAP_OFF && five(out) && fiveN(rosterOf(CLUB)) >= T.STAR5_CAP && tries++ < 80) { out = origNF.apply(this, arguments); T.capStats.reroll++; }
      if (!T.CAP_OFF && five(out) && fiveN(rosterOf(CLUB)) >= T.STAR5_CAP) T.capStats.cut++;
      return out;
    };
    var origDP = window.draftPick;
    if (typeof origDP === 'function') window.draftPick = function (did) {
      var d = window.draftState ? window.draftState() : null;
      var p = d && d.pool ? d.pool.find(function (x) { return x.did === did; }) : null;
      if (!T.CAP_OFF && p && five(p) && fiveN(rosterOf(CLUB)) >= T.STAR5_CAP) {
        T.capStats.draftRej++;
        if (typeof toast === 'function') toast('★5 상한(2명): 이 선수는 입학 예약할 수 없습니다');
        return;
      }
      return origDP.apply(this, arguments);
    };
  };
  var origNew = T.onNewClubV12;
  T.onNewClubV12 = function (c) { T.onNewClubV12Cap(c); return origNew ? origNew.apply(this, arguments) : undefined; };
  window.addEventListener('load', function () { T.installStarCapV12(); });
})(TalentV12);

/* ---- v156h: 버전 단일 소스 + AI 학교 ★5 1~2명 배정(생성 단계, ovr/pot 사후 수정 없음) ---- */
(function (T) {
  T.VERSION = 'v156h';
  T.AI_FIVE_MIN = 1; T.AI_FIVE_MAX = 2; T.AI_ASSIGN_OFF = false;
  T.aiAssignStats = { teams: 0, assigned: 0, before: 0, after: 0 };
  function setVer() { document.querySelectorAll('[data-appver]').forEach(function (el) { el.textContent = T.VERSION; }); }
  function fiveCnt(t) { return [].concat(t.lineup || [], t.bench || [], t.rotation || [], t.bullpen || []).filter(function (p) { return p && scoutStars(p) >= 5; }).length; }
  function allP(t) { return [].concat(t.lineup || [], t.bench || [], t.rotation || [], t.bullpen || []).filter(Boolean); }
  var origGrant2 = T.grantAiTeamV12;
  /* v156h — 게임 초기화 중(CLUB 선언 전)에는 배정을 미루고, load 뒤에 한 번에 처리 (TDZ 로드 중단 수정) */
  var pending = [];
  function ready() { try { void CLUB; return true; } catch (e) { return false; } }
  function flushPending() { if (!ready()) return; var q = pending; pending = []; q.forEach(function (tm) { try { assignFive(tm); } catch (e) { console.warn('ai five', e); } }); }
  T.grantAiTeamV12 = function (team) {
    var r = origGrant2 ? origGrant2.apply(this, arguments) : team;
    if (T.AI_ASSIGN_OFF || !team) return r;
    if (!ready()) { pending.push(team); return r; }
    assignFive(team);
    return r;
  };
  function assignFive(team) {
    var before = fiveCnt(team);
    T.aiAssignStats.teams++; T.aiAssignStats.before += before;
    var seed = 0; var nm = String(team.name || team.school || ''); for (var i = 0; i < nm.length; i++) seed = (seed * 31 + nm.charCodeAt(i)) >>> 0;
    var target = T.AI_FIVE_MIN + ((seed % 2) === 1 && T.AI_FIVE_MAX > T.AI_FIVE_MIN ? 1 : 0);
    var cur = before;
    if (cur < target) {
      var slots = [team.lineup || [], team.rotation || []];
      var nums = new Set(); allP(team).forEach(function (p) { if (p.num != null) nums.add(p.num); });
      for (var k = 0; cur < target && k < 12; k++) {
        var arr = slots[k % 2]; if (!arr.length) continue;
        var idx = (k * 7 + seed) % arr.length; var old = arr[idx];
        if (!old || scoutStars(old) >= 5) continue;
        var np = null;
        for (var t2 = 0; t2 < 30 && (!np || scoutStars(np) < 5); t2++) np = old.role ? mkPitcher(old.role, 0.62, nums) : mkBatter(old.pos || 'C', 0.62, nums);
        if (np && scoutStars(np) >= 5) { np.num = old.num; np.grade = old.grade; arr[idx] = np; cur++; T.aiAssignStats.assigned++; }
      }
    }
    T.aiAssignStats.after += fiveCnt(team);
  }
  window.addEventListener('load', flushPending);
  window.addEventListener('load', setVer);
  setVer();
})(TalentV12);

/* v156h ③ 터치 히트영역 — 보이는 크기 유지, 탭 가능 영역만 40×40 이상으로 확대(::after) · 실기기 미측정 */
(function () {
  var s = document.createElement('style');
  s.id = 'v156h-touch';
  s.textContent = '.tbtn,#modeRow .mb,#modeRow button{position:relative}' +
    '.tbtn::after,#modeRow .mb::after,#modeRow button::after{content:"";position:absolute;left:50%;top:50%;width:max(100%,40px);height:max(100%,40px);transform:translate(-50%,-50%);min-width:40px;min-height:40px}';
  document.addEventListener('DOMContentLoaded', function () { document.head.appendChild(s); });
})();
