#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v85 — GitHub REST API 푸시(저장소 1.5GB · git push 413 회피).
blobs → tree(base_tree=main) → commit → ref update
사용: python3 tools/push85.py [feat|docs]
"""
import base64, json, os, subprocess, sys, tempfile

REPO = 'hojin8811-dev/Dot-baseball'
ROOT = '/workspace/work-kbb-v85'

FEAT = ['index.html', 'sw.js', 'manifest.json', 'HANDOFF.md',
        'tools/check_v85_a.py', 'tools/check_v85_b.py', 'tools/check_v85_oldsave.py',
        'tools/check_v85_reg.py', 'tools/check_v85_obret.py', 'tools/smoke_v85.py',
        'tools/run85.sh', 'tools/push85.py',
        'evidence/check_v85a_390x844.json', 'evidence/check_v85a_360x800.json',
        'evidence/check_v85b_390x844.json', 'evidence/check_v85b_360x800.json',
        'evidence/check_v85_oldsave.json', 'evidence/check_v85_reg.json', 'evidence/check_v85_obret.json']
FEAT += ['shots/%s' % n for n in sorted(os.listdir(ROOT + '/shots'))
         if n.startswith('v85-0') or n.startswith('v85-02')]

DOCS = ['HANDOFF.md'] + ['evidence/%s_live.json' % k for k in
                         ('check_v85a_390x844', 'check_v85a_360x800', 'check_v85b_390x844', 'check_v85b_360x800')]

MSG_FEAT = ('feat(v85): 장기 리텐션 3종 — OB 프로 활약 소식통 · 천재 중학생 입학 예고 · 학교 장기 과제 보드\n\n'
            '① OB 프로 활약 소식통 (`OBN85` · 보고 kind obnews/obret)\n'
            '  · CLUB.pros 선배가 프로 N년차에 맞는 기사로 등장 — 시즌 첫 소식은 8경기 이후 1회 확정, 이후 6경기 쿨다운 · 시즌 5회\n'
            '  · 보상 3종 중 1(모교 명성 +1~2 / OB 격려금 +15~30만원 / 재학생 각성 +5) · [모교 게시판] 명성 +1\n'
            '  · 명예의전당 OB 카드에 최근 활약 1줄(pro.news) · 카드 이름 대비(진한 남색→금색) 동시 수정\n'
            '  · 은퇴 연차가 쌓인 OB는 40% 확률로 [모교 특별 인스트럭터 방문] 변형\n'
            '② 천재 중학생 입학 예고 (`MJG85` · 보고 kind genius)\n'
            '  · 시즌 30경기 이후 1회 확정 — 중학부 풀에 초기 OVR 58~62 · 잠재 92~95(성장 기대 ★5) 원석 + [천재] 배지\n'
            '  · 홈 [소문] 띠(.g85Bar) + 유망주 상세 모달 · 비시즌 오퍼 → 교류전 → 다음 시즌 1학년 합류\n'
            '③ 학교 장기 과제 보드 (`Q85` · 명예의전당 안)\n'
            '  · 5분야 13목표(통산 50/100/200승 · 프로 5/10/20명 · 첫 우승/3회/2연패 · 명성 50/100/200 · 라이벌전 10승)\n'
            '  · 달성 시 토스트 + 1회 보상(명성·운영비·특훈권) · 옛 세이브는 처음 홈에서 누적값 자동 인정\n'
            '· 세이브 c.v 38 유지 — 새 필드(obn / mjGenius / q85 / pros[i].news)는 없으면 기본값\n'
            '· 검수: tools/check_v85_a.py 15/15 · check_v85_b.py 15/15 (390×844 · 360×800)\n'
            '  옛 세이브(v84 라이브 세이브) 4/4 · 회귀 5/5 · 은퇴 OB 분기 4/4 · 콘솔·HTTP·넘침 0')
MSG_DOCS = 'docs(v85): HANDOFF — 라이브 ?v=85 검증 결과'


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
