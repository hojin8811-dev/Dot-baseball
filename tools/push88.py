#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v88 — GitHub REST API 푸시(저장소가 커서 git push 413 회피).
blobs → tree(base_tree=main) → commit → ref update
사용: python3 tools/push88.py [feat|docs]
"""
import base64, json, os, subprocess, sys, tempfile

REPO = 'hojin8811-dev/Dot-baseball'
ROOT = '/workspace/work-kbb-v88'

FEAT = ['index.html', 'sw.js', 'manifest.json', 'HANDOFF.md',
        'tools/check_v88.py', 'tools/run88.sh', 'tools/push88.py', 'tools/shot88_before_after.py']
for part in ('a', 'b', 'c'):
    for tag in ('390x844', '360x800'):
        FEAT.append('evidence/check_v88%s_%s.json' % (part, tag))
FEAT.append('evidence/check_v88b_390x680.json')
FEAT += ['shots/%s' % n for n in sorted(os.listdir(ROOT + '/shots'))
         if n.startswith('v88-') and n.endswith('.png')]
FEAT += ['shots/ba/%s' % n for n in sorted(os.listdir(ROOT + '/shots/ba')) if n.endswith('.png')]

DOCS = ['HANDOFF.md']
DOCS += ['evidence/%s.json' % k for k in ('check_v88live_a_390x844', 'check_v88live_b_360x800')]
DOCS += ['shots/%s' % n for n in sorted(os.listdir(ROOT + '/shots')) if n.startswith('v88live-') and n.endswith('.png')]

MSG_FEAT = ('feat(v88): GA4 태그 · 초반 텍스트 다이어트\n\n'
            '① GA4 — index.html <head> 바로 다음에 측정 ID G-CCP05WMMWC 스니펫 정확히 1회(전체 GTM 아님)\n'
            '② 첫 매니저 안내 MGR_TUT_CUTS 4단계 본문 335자 → 165자(49%, 말풍선 216px · 2~3줄)\n'
            '③ 경기장 상단 — 주자 다이아몬드 여백(#board .bases margin-top 7px · sb-center gap 2px)\n'
            '  · 이닝 배지 위 10px(핍 8.3) · 모드 줄 아래 8px · 겹침 0 (390×844 · 360×800 · 390×680)\n'
            '  · LIVE 배지가 구속 배지 뒤에 깔리던 것을 오른쪽 배지 줄로 이동 · 관리자 모드 구장 배지 늘어짐/스킵 FAB 분리\n'
            '④ 창단 직후 터치 즉시 스킵 — 오프닝 4컷(그림·대사 카드 톡 = 다음 컷) · 학교 설명 카드 톡 = STEP 2 · 창단 안내 카드 톡 = 다음 단계\n'
            '· 게임 로직·밸런스 무변경 · 그림 추가 0(ASSET_V 73) · 세이브 c.v 38 유지\n'
            '· 검수 tools/check_v88.py PART=a/b/c — 390×844 29/29 · 360×800 29/29 · 390×680 B 10/10 (콘솔·HTTP·넘침 0, 9이닝 완주)')
MSG_DOCS = 'docs(v88): HANDOFF — 라이브 ?v=88 검증 결과'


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
