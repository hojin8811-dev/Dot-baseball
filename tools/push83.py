#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v83 — GitHub REST API 푸시(저장소 1.5GB · git push 413 회피).
blobs → tree(base_tree=main) → commit → ref update"""
import base64, json, os, subprocess, sys, tempfile

REPO = 'hojin8811-dev/Dot-baseball'
ROOT = '/workspace/work-kbb-v83'
FILES = ['HANDOFF.md',
         'evidence/check_v83_390x844_live.json', 'evidence/check_v83_360x800_live.json',
         'evidence/check_v83_mj_390x844_live.json', 'evidence/check_v83_mj_360x800_live.json',
         'evidence/check_v83_rot_390x844.json', 'evidence/check_v83_rot_360x800.json',
         'tools/check_v83_rot.py', 'tools/push83.py']
MSG = ('docs(v83): HANDOFF — 라이브 ?v=83 검증 결과(실클릭 16/16 ×2 · 중학부 14/14 ×2 · 로테이션 로컬 6/6 ×2)\n\n'
       '· 커밋 ad8da62d · Pages built · 라이브 index.html/sw.js/manifest.json 로컬 md5 일치\n'
       '· 5시즌 시뮬 수치(상위/중위/하위 × PLAY/PLAY+SPEND/무행동)와 출처별 집계 정리')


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
    head = gh(['api', 'repos/%s/git/ref/heads/main' % REPO])
    base_sha = head['object']['sha']
    commit = gh(['api', 'repos/%s/git/commits/%s' % (REPO, base_sha)])
    base_tree = commit['tree']['sha']
    print('base', base_sha[:8], base_tree[:8])
    tree = []
    for rel in FILES:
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
                    {'message': MSG, 'tree': new_tree['sha'], 'parents': [base_sha]})
    print('commit', new_commit['sha'])
    upd = gh(['api', '-X', 'PATCH', 'repos/%s/git/refs/heads/main' % REPO],
             {'sha': new_commit['sha'], 'force': False})
    print('ref', upd['object']['sha'])


main()
