#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v87 — GitHub REST API 푸시(저장소가 커서 git push 413 회피).
blobs → tree(base_tree=main) → commit → ref update
사용: python3 tools/push87.py [feat|docs]
"""
import base64, json, os, subprocess, sys, tempfile

REPO = 'hojin8811-dev/Dot-baseball'
ROOT = '/workspace/work-kbb-v87'

FEAT = ['index.html', 'sw.js', 'manifest.json', 'HANDOFF.md',
        'tools/check_v87.py', 'tools/run87.sh', 'tools/push87.py']
for part in ('a', 'b', 'c', 'd'):
    for tag in ('390x844', '360x800'):
        FEAT.append('evidence/check_v87%s_%s.json' % (part, tag))
FEAT += ['shots/%s' % n for n in sorted(os.listdir(ROOT + '/shots'))
         if n.startswith('v87-')]

DOCS = ['HANDOFF.md']

MSG_FEAT = ('feat(v87): 출시 전 최종 품질 패치 — 코치 계약 · 경제 가드레일 · 수치 정합 · 경기 템포\n\n'
            '① 코치 계약 — 재계약 중복 차감 0(covered·renewS 가드) · 고액(1,000만원+/명성 20+) 선임 확인 시트\n'
            '  · 자동 연장/자동 차감 폐지 → 계약 만료는 빈자리(coachHired null) · 재계약 25%로 복귀\n'
            '  · 현재 코치 카드에 등급(S/A/B/C) 상시 표시\n'
            '② 경제 — fameIncMax 0.28→0.40 · clubUpkeep 15+★×1.9(30★ 72) · gateStar 0.26→0.32 · 승리 최소 흑자(6만원, 승리 후원 보정)\n'
            '  · 긴급 운영비 지원(운영비 150 미만 · 시즌 1회 · +90만원 · 명성 -2)\n'
            '③ 수치 — 의무실 케어 컨디션 100이면 미차감 · admitPlan() 단일 집계(홈/비시즌/졸업식) · boxSanitize(홈런≤안타≤타수 · 팀 안타=타자 합 · 투수 피안타=상대 안타)\n'
            '  · 매니저 보고 안타=박스 합 · 이닝 3아웃 진법(ipText) · 관리자 스킵 안타를 타자 박스에 분배\n'
            '④ 템포 — 하이라이트 우리 공격 찬스 진입+좌우 균형(liveMine/liveOpp) · 스킵 자동 로테이션(체력 40 미만 주전 ↔ 60+ 벤치, rot87 기록)\n'
            '  · 직접타격 스윙 순간 공·바늘·판정 링 고정 + 고스트 링 · 판정 dur 통일(표시↔결과 어긋남 수정)\n'
            '⑤ 졸업식 진로 1줄(프로/대학/실업/OB 코치)\n'
            '· 세이브 c.v 38 · 50경기 구조 · 관리자 5연타 · v86 상점 가격표 유지 · 그림 추가 0\n'
            '· 검수 tools/check_v87.py PART=a/b/c/d — 390×844 58/58 · 360×800 58/58 (콘솔·HTTP·넘침 0)')
MSG_DOCS = 'docs(v87): HANDOFF — 라이브 ?v=87 검증 결과'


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
        print('FAIL', ' '.join(args), r.stderr[:600])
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
    new_tree = gh(['api', 'repos/%s/git/trees' % REPO],
                  {'base_tree': base_tree, 'tree': tree})
    new_commit = gh(['api', 'repos/%s/git/commits' % REPO],
                    {'message': msg, 'tree': new_tree['sha'], 'parents': [base_sha]})
    print('commit', new_commit['sha'])
    upd = gh(['api', '-X', 'PATCH', 'repos/%s/git/refs/heads/main' % REPO],
             {'sha': new_commit['sha'], 'force': False})
    print('ref', upd.get('object', {}).get('sha', '')[:8])


if __name__ == '__main__':
    main()
