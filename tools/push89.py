#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v89 — GitHub REST API 푸시(저장소가 커서 git push 413 회피).
blobs → tree(base_tree=main) → commit → ref update
사용: python3 tools/push89.py [feat|docs]
"""
import base64, json, os, subprocess, sys, tempfile

REPO = 'hojin8811-dev/Dot-baseball'
ROOT = '/workspace/work-kbb-v89'

TOOLS = ['tools/check_v89.py', 'tools/sim_v89.py', 'tools/gen_male.py', 'tools/despill.py',
         'tools/run89.sh', 'tools/runsim89.sh', 'tools/push89.py']
ASSETS = ['assets/managers/junho_full.webp', 'assets/managers/junho_p2.webp', 'assets/managers/junho_p3.webp']
EVI = ['evidence/%s' % n for n in sorted(os.listdir(ROOT + '/evidence'))
       if n.startswith('sim_v89') and n.endswith('.json')]
SHOTS = ['shots/%s' % n for n in sorted(os.listdir(ROOT + '/shots'))
         if n.startswith('v89-') and n.endswith('.png')]

FEAT = ['index.html', 'sw.js', 'manifest.json', 'HANDOFF.md'] + TOOLS + ASSETS + EVI + SHOTS
DOCS = ['HANDOFF.md'] + ['evidence/%s' % n for n in sorted(os.listdir(ROOT + '/evidence'))
                         if n.startswith('check_v89') and n.endswith('.json')]
DOCS += ['shots/%s' % n for n in sorted(os.listdir(ROOT + '/shots'))
         if n.startswith('v89live-') and n.endswith('.png')]

MSG_FEAT = ('feat(v89): 축구 동기화 · 감독 50명 · 우편함 · 경제 보완 + 실플레이 제보 4건 + UI 3건\n\n'
            '① 처음 시작 매니저 = 남자 강준호(3동작 junho_full/p2/p3 · 투명 누끼 흰 공백 0) · 창단 안내도 현재 매니저\n'
            '② 감독 50(S8·A12·B15·C15) · 투수 코치 20 · 타격 코치 20 + 등급 필터(전체 90 · sticky) · 성향 표시\n'
            '③ 우편함·공지 탭(헤더 배지 · 새 구단 환영 우편 운영비 +100만원·명성 +3 · v89 패치 노트)\n'
            '④ 스페셜 매니저 단품 2,200원 · 10명 번들 19,900원 · 첫 구매 입문 팩 900원(계정당 1회) · 매니저 2줄 스탯(공통 경기 수입 +5% 실제 반영)\n'
            '⑤ 경제 — OB 드림팀 +20만원·명성+2·주 1회·시즌 5회(최대 +100만원) / 주간 미션 5~12만원\n'
            '⑥ 제보 4건 — 결과서 위 각성 배너 예약 표시 · 비시즌 예고=실제 지명·입학(지명자·인원 100% 일치) ·\n'
            '   천재 중학생 오탈자(밖에)·조사(이/가) · 팀 토크 칩 ↔ CLUTCH 배지/직접 타격 겹침 0\n'
            '⑦ 집중 육성 빈 칸 → 후보 선택 모달(투수/야수 탭 · OVR·학년·잠재 순 · 원터치 지정/교체)\n'
            '⑧ UI 3건 — 웹툰 컷 화면 전체 터치+힌트 동기 · 시즌 캘린더 위계(●·예정 0.48) · 운영비 카드 "약 N경기분 버팀"\n'
            '· 검수 tools/check_v89.py PART=a~h — 390×844 a18 b20 c3 d6/7 e13 f9 g11 h11 · 360×800 a18 b20 e13 f9 g11 h11\n'
            '· 5시즌 시뮬 tools/sim_v89.py (상위 465→8,445만원 / 하위 465→89만원) · 콘솔 0 · HTTP≥400 0 · 넘침 0')
MSG_DOCS = 'docs(v89): HANDOFF — 라이브 ?v=89 검증 결과'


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
