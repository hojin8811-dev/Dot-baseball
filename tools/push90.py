#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v90 — GitHub REST API 푸시(저장소가 커서 git push 413 회피).
blobs → tree(base_tree=main) → commit → ref update
사용: python3 tools/push90.py [feat|docs]
"""
import base64, json, os, subprocess, sys, tempfile

REPO = 'hojin8811-dev/Dot-baseball'
ROOT = '/workspace/work-kbb-v90'

TOOLS = ['tools/check_v90.py', 'tools/sim_v90.py', 'tools/push90.py', 'tools/run90.sh', 'tools/runsim90.sh',
         'tools/patch_skip90.py', 'tools/patch_coach90.py', 'tools/patch_coachui90.py', 'tools/patch_admit90.py',
         'tools/patch_friend90.py', 'tools/patch_bal90.py', 'tools/patch_stove90.py', 'tools/patch_handoff90.py']
EVI = ['evidence/%s' % n for n in sorted(os.listdir(ROOT + '/evidence'))
       if n.startswith(('check_v90', 'sim_v90', 'oldsave_v89')) and n.endswith('.json')]
SHOTS = ['shots/%s' % n for n in sorted(os.listdir(ROOT + '/shots'))
         if n.startswith('v90-') and n.endswith('.png')]

FEAT = ['index.html', 'sw.js', 'manifest.json', 'HANDOFF.md'] + TOOLS + EVI + SHOTS
DOCS = ['HANDOFF.md'] + ['shots/%s' % n for n in sorted(os.listdir(ROOT + '/shots'))
                         if n.startswith('v90live-') and n.endswith('.png')]

MSG_FEAT = ('feat(v90): 스킵 엔진·코치 150명·가독성·신규 편의 3종·밸런스 4종\n\n'
            '① 스킵 엔진 정상화 — 하프이닝을 **타석(PA) 단위**로 시뮬: 투수 OVR·구위·제구 vs 타선 OVR 로 삼진/볼넷/안타/범타,\n'
            '   단타·2루타·3루타·홈런 주루 계산, 타석마다 타자 박스에 ab · 아웃/타자대면은 그 순간 투수에게.\n'
            '   스킵 타율 .839 → .275~.346 · 선발 야수 체력 정상 차감(벤치 회복 누수 0) · 자동 불펜 선발 80구/중계 20구 · 선발 4~6이닝\n'
            '   · quickGame 도 오늘 선발·라인업 OVR 반영\n'
            '② 코치 초빙 센터 — 인재 풀 150명(감독 50·투코 50·타코 50, 각 S8/A12/B15/C15 · 기존 id·가격 유지)\n'
            '   · 보직별 탭(감독/투수코치/타격코치) · 시즌마다 3명만 리스트업(시드 고정) · 보직마다 한 시즌 1명 계약 → 그 보직 마감\n'
            '③ 가독성·버그 — 감독실 코치/스카우터 칩 다크 잔재(특이도 충돌) · 선수 상세 보유 구종 박스 · 주간 미션 훈련 1회\n'
            '   · 창단 안내 전신 390 우측 잘림 0px · 준비도 +0 → 준비도 0 · 계약 중 → 교체 불가 표기\n'
            '④ 신규 편의 — 입부 테스트 교체 대상 미리보기 + [교체 대상 변경](기본=비주전 최저 OVR) · 팀 총 전력 비교(홈·마운드)\n'
            '   · 전국대회 조기 탈락 후 평가전 1~2경기(경험치+후원금 12만원)\n'
            '⑤ 밸런스 — 각성 요구치 ×1.9(시즌1 2단계 각성 22명→3명) · 대회 상금·명성 −38% · 경기 명성 5/2→3/1 등 −35~41%\n'
            '   · 성장 −30%(GROW90 .70 · PACE_LINE 1·2학년 −2 · 초과 페널티 .18) · 패배 수지 3→5만원 · 관중 수입 바닥 .62→.72\n'
            '⑥ 실플레이 제보 — 비시즌 진입 알림(토스트+홈 배너+운영 탭 점) · 졸업 예정 프로 지명자 진로(대학 진학 오표기 수정)\n'
            '· 검수 tools/check_v90.py PART=a~g — 390×844 a9 b14 c11 d10 e8 f11 g6 · 360×800 a9 b14 c11 d10 e8 f11\n'
            '· 시뮬 tools/sim_v90.py(경기 경험치+주간 훈련 포함) v89↔v90: 라인업 72.3→67.7(S1) · 75.2→70.2(S5) · 명성 285→169(S1)\n'
            '· 콘솔 0 · HTTP≥400 0 · 넘침 0 · v89 세이브 호환 6/6')
MSG_DOCS = 'docs(v90): HANDOFF — 라이브 ?v=90 검증 결과'


def gh(args, payload=None):
    cmd = ['gh'] + args
    inp = None
    if payload is not None:
        f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8')
        json.dump(payload, f, ensure_ascii=False)
        f.close()
        cmd += ['--input', f.name]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if payload is not None:
        os.unlink(f.name)
    if r.returncode != 0:
        print('FAIL', ' '.join(args), r.stderr[:800])
        sys.exit(1)
    out = r.stdout.strip()
    return json.loads(out) if out.startswith('{') or out.startswith('[') else out


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'feat'
    files = FEAT if mode == 'feat' else DOCS
    msg = MSG_FEAT if mode == 'feat' else MSG_DOCS
    head = gh(['api', 'repos/%s/git/ref/heads/main' % REPO])
    base_sha = head['object']['sha']
    commit = gh(['api', 'repos/%s/git/commits/%s' % (REPO, base_sha)])
    base_tree = commit['tree']['sha']
    print('base', base_sha[:8], base_tree[:8])
    tree = []
    for rel in files:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            print('MISSING', rel)
            continue
        data = open(path, 'rb').read()
        blob = gh(['api', 'repos/%s/git/blobs' % REPO],
                  {'encoding': 'base64', 'content': base64.b64encode(data).decode()})
        tree.append({'path': rel, 'mode': '100755' if rel.endswith('.sh') else '100644',
                     'type': 'blob', 'sha': blob['sha']})
        print('blob', rel, len(data))
    new_tree = gh(['api', 'repos/%s/git/trees' % REPO], {'base_tree': base_tree, 'tree': tree})
    new_commit = gh(['api', 'repos/%s/git/commits' % REPO],
                    {'message': msg, 'tree': new_tree['sha'], 'parents': [base_sha]})
    print('commit', new_commit['sha'])
    upd = gh(['api', '-X', 'PATCH', 'repos/%s/git/refs/heads/main' % REPO],
             {'sha': new_commit['sha'], 'force': False})
    print('ref', upd.get('object', {}).get('sha', '')[:8])


if __name__ == '__main__':
    main()
