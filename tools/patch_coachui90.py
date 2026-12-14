#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v90 — 코치 초빙 센터 UI: 보직별 탭(감독·투수코치·타격코치) + 시즌당 3명 리스트업 안내."""
import io

P = '/workspace/work-kbb-v90/index.html'
s = io.open(P, encoding='utf-8').read()

a = s.find("function openCoachCenter(role) {")
b = s.find("/* v28 — 입부·스카우트 센터: 중학교 유망주 / 교내 입부 테스트")
assert a > 0 and b > a

NEW = r'''function openCoachCenter(role) {
  if (!hasClub()) return;
  if (role && ['mgr', 'pit', 'bat'].indexOf(role) >= 0) COACHUI.role = role;
  const sel = COACHUI.role || 'mgr';
  const s = seasonNo(), market = coachMarketOpen();
  const tierF = COACHUI.tier || 'all';
  const html = COACHES.filter(c => c.k === sel).map(c => {
    const hired = coachHired(c.k);
    const seat = coachSeat(c.k);          /* v87 — 만료된 좌석도 이름·등급을 보여 준다 */
    const lock = coachLocked(c.k);
    const ct = coachContractOf(c.k);
    const gone = !!(seat && ct && ct.expired);   /* 계약 만료 = 빈자리 */
    const cur = (hired || seat) ? { name: (hired || seat).name, tag: ((hired || seat).tag || ''), tier: (hired || seat).tier || '기본', ef: (hired || seat).ef || '' }
      : { name: coachInfo(c.group).person.name, tag: coachInfo(c.group).style.n, tier: '기본', ef: coachInfo(c.group).style.txt };
    /* v90 — 이번 시즌 후보 3명(+ 재계약할 수 있는 현역 코치) */
    const cands = coachMarketList(c.k);
    const signed = coachSignedThisSeason(c.k);
    const list = cands.filter(x => tierF === 'all' || x.tier === tierF);
    if (seat && !list.some(x => x.id === seat.id)) list.unshift(seat);
    const rows = list.map(x => {
      const on = (CLUB.coach[c.k] || {}).id === x.id;
      /* v44 — 특기 문구를 ' · '로 끊어 칩으로 그린다(각성 +10% 처럼 숫자만 다음 줄로 떨어지던 문제) */
      const eff = String(x.ef || '').split(' · ').filter(Boolean).map(s2 => `<span>${s2}</span>`).join('');
      const sig = x.sig ? `<span class="ccSig"><span>${x.sig} 훈련 +${x.sigPct}%</span></span>` : '';
      const blocked = !on && !!lock;
      /* v87 — 이미 이번 시즌 계약이 살아 있으면(선임·재계약 완료) 재계약 버튼은 비활성 */
      const done = on && !!ct && ct.covered;
      const renewNow = on && !!ct && ct.expired && market;
      /* v90 — 보직마다 한 시즌 1명 계약: 이미 계약했으면 다른 후보 버튼은 잠긴다 */
      const closed = !on && signed;
      const dis = (on && (done || !market)) || blocked || closed;
      const label = on
        ? (renewNow ? '재계약 ' + money(coachCostOf(x, true))
          : done ? (market ? '계약 완료' : '재임 중')
          : (market ? '재계약 ' + money(coachCostOf(x, true)) : '재임 중'))
        : closed ? '이번 시즌 계약 완료'
        : blocked ? '계약 중 · 교체 불가' : money(coachCostOf(x, false)) + (x.fame ? ` + 명성 ${x.fame}` : '');
      return `<div class="ccRow${on ? ' on' : ''}" style="border:1px solid ${on ? 'rgba(255,209,102,.85)' : 'rgba(160,190,230,.22)'};background:${on ? 'linear-gradient(160deg,#3a2a13,#171006)' : 'rgba(10,16,28,.72)'}">
        <span class="tier" style="background:${x.tier === 'S' ? '#ffd166' : x.tier === 'A' ? '#c9d6ea' : '#d3a679'}">${x.tier}</span>
        <span class="w"><b class="nm">${x.name} · ${x.tag}<i class="tend">${x.tend || c.role}</i></b><span class="ef">${eff}${sig}</span></span>
        <button class="hire" data-hire="${c.k}:${x.id}" ${dis ? 'disabled' : ''} style="border:1px solid ${on ? 'rgba(255,209,102,.5)' : 'rgba(255,209,102,.9)'};background:${dis ? 'rgba(255,209,102,.12)' : 'linear-gradient(#f6d98a,#c9992f)'};color:${dis ? '#ffd166' : '#231703'}">${label}</button>
      </div>`;
    }).join('');
    const ctLine = ct
      ? `<div class="ofLock"${ct.expired ? ' style="color:#ff9c7a"' : ''}>${ct.expired
        ? `계약 만료 — ${ct.until} 시즌까지였음 · 재계약 전까지 <b>빈자리</b>`
        : `계약 1년 · ${ct.until} 시즌 말까지`}${ct.locked ? ' · 교체는 시즌 종료 후' : ' · 시장 열림'}${signed ? ' · <b>이번 시즌 계약 완료</b>' : ''}</div>`
      : `<div class="ofLock soon">계약 없음 — 빈 자리는 언제든 선임할 수 있어요${signed ? ' · 이번 시즌 계약 완료' : ''}</div>`;
    return `<div class="ccGroup"><div class="ccHead">
        <b class="gn" style="color:${c.color}">${c.name}</b>
        <span class="cur">현재 · ${cur.name} <i class="ofTier t${cur.tier}">${cur.tier}</i> <em>${cur.tag || (gone ? '계약 만료' : '')}</em></span>
        <i class="ccN">${list.length} / ${cands.length}명</i></div>
      ${ctLine}
      <div class="ccCurEf">${cur.ef || ''}</div>${rows}</div>`;
  }).join('');
  const cntOf = (t) => coachMarketList(sel).filter(x => t === 'all' || x.tier === t).length;
  const tierBar = `<div class="ccTier">` + ['all', 'S', 'A', 'B', 'C'].map(t =>
    `<button data-cctier="${t}" class="${tierF === t ? 'on' : ''}">${t === 'all' ? '전체' : t} <em style="font-style:normal;opacity:.75">${cntOf(t)}</em></button>`).join('')
    + `<em>${sel === 'mgr' ? '감독' : sel === 'pit' ? '투수 코치' : '타격 코치'} 50명 풀 · 이번 시즌 3명</em></div>`;
  /* v90 — 보직별 탭 */
  const roleTabs = `<div class="ccTab">${COACHES.map(c => {
    const hired = coachHired(c.k), seat = coachSeat(c.k);
    const sq = (hired || seat || {}).tier || '';
    return `<button data-cctab="${c.k}" class="${sel === c.k ? 'on' : ''}">${c.name}<em>${hired ? (sq ? sq + '급' : '계약') : seat ? '만료' : '빈자리'}</em></button>`;
  }).join('')}</div>`;
  const note = market
    ? `<div class="ccLock">코치 시장 열림 — ${s} 시즌 · 재계약하거나 새 코치를 영입하세요. [시장 닫기]를 누르면 시즌 중에는 바꿀 수 없습니다.</div>`
    : `<div class="ccLock off">시즌 ${s} 진행 중 — 계약한 코치는 시즌 말까지 유지됩니다. 시즌 종료 후(새 시즌 시작) 코치 시장이 열립니다.</div>`;
  openModal('코치 초빙 센터', `운영비 ${money(CLUB.funds)} · 명성 ${CLUB.fame} · 계약 1년 · 훈련 성장·각성·컨디션에 반영됩니다`,
    `<div class="ccWrap">
      ${note}
      ${roleTabs}
      <div class="ccMk"><b>보직별 인재 풀 45~50명 · 시즌마다 3명만 리스트업 · 그중 1명 계약</b>
        등급이 높을수록 잘 뜨지 않고, 계약하면 그 보직 시장은 이번 시즌 마감됩니다. C·B 위주로 뜨고 A는 가끔, S는 아주 드물게 나옵니다.</div>
      ${tierBar}
      <details class="ccGuideWrap"><summary>등급·몸값 안내</summary>
      <div class="ccGuide">
        <b class="gh">기본 훈련 성장률 — 세 코치 모두 같은 계단</b>
        <div class="lv">S <b style="color:#ffd166">+6%</b> · A +4.5% · B +3% · C +1.5%</div>
        <div class="bs">전용 보너스 — <span>감독 팀 전체 멘탈·준비도</span> / <span>투코 구위·제구·변화</span> / <span>타코 컨택·파워·선구</span></div>
        <div class="bs">개인별 훈련 가산점 — 코치마다 지정 능력치가 <b>+4~8%</b> 더 빨리 큽니다(훈련 결과에 반영)</div>
        <div class="bs">몸값 — C 200~280 · B 380~520 · A 1,100~1,400 · <b>S 2,800~3,400만원</b> (S는 명성 43~55 필요)</div>
        <div class="bs">계약 — 보직마다 <b>한 시즌 1명</b>. 계약하면 다음 시즌까지 바꿀 수 없고, 새 시즌에 새 후보 3명이 리스트업됩니다.</div>
      </div></details>${html}
      ${market ? `<button class="mkGo alt" data-ccclose="1" style="margin-top:4px">시장 닫기</button>` : ''}</div>`);
}
'''
s = s[:a] + NEW + s[b:]

# 탭 클릭 핸들러
old_h = """  /* v89 — 코치 초빙 센터 등급 필터(전체/S/A/B/C) */
  if (d.cctier) { COACHUI.tier = d.cctier; openCoachCenter('mgr'); return; }"""
new_h = """  /* v89 — 코치 초빙 센터 등급 필터(전체/S/A/B/C) */
  if (d.cctier) { COACHUI.tier = d.cctier; openCoachCenter(); return; }
  /* v90 — 보직별 탭(감독 · 투수코치 · 타격코치) */
  if (d.cctab) { COACHUI.role = d.cctab; COACHUI.tier = 'all'; openCoachCenter(d.cctab); return; }"""
assert old_h in s
s = s.replace(old_h, new_h, 1)

# 클릭 위임 목록에 data-cctab 추가
old_d = "[data-ccclose],[data-cctier]"
assert old_d in s
s = s.replace(old_d, "[data-ccclose],[data-cctier],[data-cctab]", 1)

# CSS — 보직 탭
old_css = ".ccTier{"
i = s.find(old_css)
assert i > 0
CSS = """/* v90 — 보직별 탭(감독 · 투수 코치 · 타격 코치) */
.ccTab{display:flex;gap:4px;margin:0 0 6px}
.ccTab button{flex:1 1 0;min-width:0;height:34px;border-radius:6px;border:1px solid var(--ln2);
  background:#fff;color:var(--ink2);font:800 11px var(--sans);display:flex;flex-direction:column;
  align-items:center;justify-content:center;gap:1px;line-height:1.1;cursor:pointer}
.ccTab button em{font-style:normal;font-size:8.5px;font-weight:700;color:var(--mute)}
.ccTab button.on{background:var(--navy);border-color:var(--navy);color:#fff}
.ccTab button.on em{color:#ffe3a8}
"""
s = s[:i] + CSS + s[i:]

io.open(P, 'w', encoding='utf-8').write(s)
print('coach UI patched')
