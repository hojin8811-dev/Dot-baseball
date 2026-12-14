#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v86 — GitHub REST API 푸시(저장소 1.5GB · git push 413 회피).
blobs → tree(base_tree=main) → commit → ref update
사용: python3 tools/push86.py [feat|docs]
"""
import base64, json, os, subprocess, sys, tempfile

REPO = 'hojin8811-dev/Dot-baseball'
ROOT = '/workspace/work-kbb-v86'

FEAT = ['index.html', 'sw.js', 'manifest.json', 'HANDOFF.md',
        'tools/check_v86.py', 'tools/run86.sh', 'tools/push86.py',
        'evidence/check_v86a_390x844.json', 'evidence/check_v86a_360x800.json',
        'evidence/check_v86b_390x844.json', 'evidence/check_v86b_360x800.json',
        'evidence/check_v86c_390x844.json', 'evidence/check_v86c_360x800.json']
FEAT += ['shots/%s' % n for n in sorted(os.listdir(ROOT + '/shots'))
         if n.startswith(('v86a-', 'v86b-', 'v86c-'))]

DOCS = ['HANDOFF.md'] + ['evidence/%s_live.json' % k for k in
                         ('check_v86a_390x844', 'check_v86a_360x800', 'check_v86b_390x844',
                          'check_v86b_360x800', 'check_v86c_390x844', 'check_v86c_360x800')]

MSG_FEAT = ('feat(v86): 관리자 상점 가격표 정리 — 스페셜 매니저 단품 · 동문회 팩 상향 · 감독 패스 30일\n\n'
            '① 스페셜 매니저 영입(`sp_mgr`) — 1명 단품 1,900원으로 단일화\n'
            '  · `신규·특별 10종 2,500원` 옵션 삭제(1명 1,900원과의 가격 역전 해소)\n'
            '  · 살 때마다 CLUB.mgrSp 에 다음 미해금 매니저 1명(1→10단계) · 카드 `해금 N/10명` · 10/10 이면 구매 완료(비활성)\n'
            '② 동문회 특별 후원 팩(`alumni`) — 운영비 +150 → **+400만원** (1,200원 500만원보다 적어 보이던 역전 해소)\n'
            '  · 실내 연습장 · 합숙소 ★+1 / 용품 +2회 그대로 · perks·desc·원장 숫자 일치\n'
            '③ 「감독 패스 30일」(`director_pass` 3,900원 · 기간제) — conv · ad_remove · 합본을 하나로 통합\n'
            '  · `CLUB.pass.directorUntil` = Math.max(now, until) + 30일 → 활성 중 재구매는 남은 기간 뒤로 30일 누적\n'
            '  · 카드 `활성 중 · D-30` · 버튼 `30일 연장 · D-30 → D-60` · 만료 일시 표시\n'
            '  · 혜택: 경기 4배속·연습경기 일괄 시뮬·라인업 프리셋 / 광고 제거 / **훈련 효율 +5%**(runTraining 성장 확률에 1.05 직접 곱 · TRN_RESULT.passMul·passN · 결과 헤더 칩)\n'
            '  · 옛 세이브(conv/ad 영구 플래그만) → `활성 중 · 무기한` 하위 호환\n'
            '· 상점 8 → 7종 · 관리자 모드(5연타) 전용 유지 · 세이브 c.v 38 · 그림 추가 0\n'
            '· 검수 tools/check_v86.py PART=a/b/c 26항목 × 390×844 · 360×800 전부 PASS(콘솔·HTTP·넘침 0)')
MSG_DOCS = 'docs(v86): HANDOFF — 라이브 ?v=86 검증 결과'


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
