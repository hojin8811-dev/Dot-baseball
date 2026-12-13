#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v83b — GitHub REST API 푸시(저장소 1.5GB · git push 413 회피).
blobs → tree(base_tree=main) → commit → ref update
사용: python3 tools/push83b.py [feat|docs]
"""
import base64, json, os, subprocess, sys, tempfile

REPO = 'hojin8811-dev/Dot-baseball'
ROOT = '/workspace/work-kbb-v83b'

FEAT = ['index.html', 'sw.js', 'manifest.json', 'HANDOFF.md',
        'tools/check_v83b.py', 'tools/sample_v83b.py', 'tools/run83b.sh', 'tools/push83b.py',
        'tools/probe_v83b_rng.py',
        'evidence/check_v83b_390x844.json', 'evidence/check_v83b_360x800.json',
        'evidence/sample_v83b_390x844.json', 'evidence/sample_v83b_360x800.json']
FEAT += ['shots/v83b-%s-%s.png' % (n, tag)
         for tag in ('390x844', '360x800')
         for n in ('001-title', '002-admit-card-1', '004-admit-done-strip',
                   '007-report-admit-el', '010-report-admit-batter-el')]

DOCS = ['HANDOFF.md'] + ['evidence/check_v83b_%s_live.json' % t for t in ('390x844', '360x800')]

MSG_FEAT = ('feat(v83b): 입부 테스트 투수 비율·보직 다양화 · 포지션 한국어 표기 · 매니저 보고 [입부] 빈도\n\n'
            '· admitRng — makeRng(hashStr) 첫 난수가 이웃 키(순번·경기 번호 ±1)에서 거의 같은 값(실측 0.6312·0.6316·0.6320)\n'
            '  이라 한 시즌 입부가 전부 투수/전부 야수였다 → 씨앗 믹싱 + 3회 버림\n'
            '· admitPool 3명 중 최소 1명 투수·1명 야수 + 세 번째 45%(기대 48%), 보직 선발·중간·마무리 균등\n'
            '· admitApplicant 투수 32% → 48%, 보직 균등\n'
            '· SLOT_KO IF/OF/P + POS_FULL_KO · PIT_ROLE_FULL · posFullLabel — 보고 [입부] meta·rs, 교내 입부 카드, 운영실 합격 컷\n'
            '· 투수 카드 주력(멘탈) → 구속 km/h\n'
            '· repProspectGate — [입부] 보고 쿨다운 8경기 · 시즌 3회(CLUB.repProspectAt / Season / N, 옛 세이브 안전)\n'
            '· 검수: 실클릭 25/25 ×2(390·360) · 샘플 22/22 ×2')
MSG_DOCS = ('docs(v83b): HANDOFF — 라이브 ?v=83b 검증 결과')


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
    print('ref', upd['object']['sha'])


main()
