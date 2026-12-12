#!/usr/bin/env python3
"""v72 — GitHub REST API 푸시(저장소 1.5GB · git push 413 회피).
blobs → tree(base_tree=main) → commit → ref update
"""
import base64, json, os, subprocess, sys, tempfile

REPO = 'hojin8811-dev/Dot-baseball'
ROOT = '/workspace/work-kbb-v72'
NAMES = ['seoyeon', 'chaerin'] + ['sp_%02d' % i for i in range(1, 11)]
TOOLS = ['tools/cutout2.py', 'tools/qc_alpha.py', 'tools/gen_poses.py',
         'tools/test_v72.py', 'tools/test_v72_extra.py', 'tools/live_check.py', 'tools/push72.py']
FILES = (['index.html', 'sw.js', 'manifest.json', 'HANDOFF.md', 'preview/v72_poses_sheet.png']
         + ['assets/managers/%s_full.webp' % n for n in NAMES]
         + ['assets/managers/%s_p2.webp' % n for n in NAMES]
         + ['assets/managers/%s_p3.webp' % n for n in NAMES]
         + TOOLS)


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
        print('FAIL', ' '.join(args), r.stderr[:500])
        sys.exit(1)
    out = r.stdout.strip()
    return json.loads(out) if out.startswith('{') or out.startswith('[') else out


def main():
    head = gh(['api', 'repos/%s/git/ref/heads/main' % REPO])
    base_sha = head['object']['sha']
    commit = gh(['api', 'repos/%s/git/commits/%s' % (REPO, base_sha)])
    base_tree = commit['tree']['sha']
    print('base', base_sha[:8], base_tree[:8], commit['message'].split('\n')[0][:70])
    tree = []
    for rel in FILES:
        p = os.path.join(ROOT, rel)
        data = open(p, 'rb').read()
        blob = gh(['api', 'repos/%s/git/blobs' % REPO], {
            'content': base64.b64encode(data).decode('ascii'), 'encoding': 'base64'})
        tree.append({'path': rel, 'mode': '100644', 'type': 'blob', 'sha': blob['sha']})
        print('blob', rel, len(data), blob['sha'][:8])
    nt = gh(['api', 'repos/%s/git/trees' % REPO], {'base_tree': base_tree, 'tree': tree})
    msg = ('feat(v72): 매니저 12명 × 동작 3종(36장) + 머리카락·팔 사이 흰 공백 0 누끼\n\n'
           '· 동작 3종: _full(기본·안내) / _p2(응원·환호·도약) / _p3(분석·작전·진지) — 12명 전원\n'
           '· 누끼: 같은 그림을 크로마키 배경으로 한 번 더 그려(images --edit) 배경·닫힌 홀을 모두 키 색으로 만들고\n'
           '  tools/cutout2.py 가 키 색 초과량으로 알파 + 경계 unmix(키 색 번짐 제거). 이전 플러드필은 머리카락 사이\n'
           '  흰 홀을 남겼다(알파 경계 중 흰색 sp_10 15.9% -> v72 최대1.6%, 평균 0.22%)\n'
           '· 무대: 대사마다 p 를 들고 다니며 mgrStagePaint 가 src 를 바꾸고 .swp 애니메이션(경기보고 승2/그외3·\n'
           '  전력·작전 3·첫인사 1·응원 한마디 [2,2,3,1] 순환). 무대 열 때 나머지 동작 프리로드\n'
           '· 무대 밖: 홈 쪽지·브리핑 모달 3 / 경기 후 보고 승2·패3 / 경기 중 제보 작전2·위기3 · 36장 loading=lazy\n'
           '· tools: cutout2.py(mode orig|self) · qc_alpha.py · gen_poses.py · test_v72.py · test_v72_extra.py\n'
           '· 검수: tools/test_v72.py(로컬·라이브 390×844/360×800) · test_v72_extra.py(홈 인사 카드·전환 스샷) ·\n'
           '  live_check.py ⑭ 묶음을 v72 로 교체(36장 로드·무대 3동작·경로 규칙)\n'
           '· ASSET_V 72 · sw dot-baseball-v72-20261212 · manifest ?v=72 · HANDOFF.md v72')
    c = gh(['api', 'repos/%s/git/commits' % REPO], {
        'message': msg, 'tree': nt['sha'], 'parents': [base_sha]})
    print('commit', c['sha'][:8])
    gh(['api', '-X', 'PATCH', 'repos/%s/git/refs/heads/main' % REPO], {'sha': c['sha'], 'force': False})
    print('ref updated ->', c['sha'])


main()
