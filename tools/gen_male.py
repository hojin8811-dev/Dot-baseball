#!/usr/bin/env python3
"""gen_male.py — v89 남자 학생 매니저(기본) 3동작 생성.

v72 tools/gen_poses.py 와 같은 방식:
  이름·복장·화풍을 고정한 문장 + 크로마(#00FF00) 배경 → tools/cutout2.py --mode self
  (RGB·알파 모두 크로마 렌더에서, 스필은 unmix). p2·p3 는 _full 렌더를 참조 이미지로 준다.

usage: gen_male.py full|p2|p3
"""
import os
import subprocess
import sys

W = '/workspace/work-kbb-v89'
GEN = f'{W}/gen'
KEY = 'green'
COLOR = {'green': '#00FF00', 'magenta': '#FF00FF'}[KEY]

IDENT = (
    'a 17-year-old Korean high-school baseball team student manager boy, diligent and friendly, '
    'short neat black hair with a soft side part, straight dark eyebrows, warm brown eyes, a gentle open smile, '
    'a navy-and-white school tracksuit jacket with white sleeves and a small baseball patch on the chest over '
    'a white shirt with a loosely tied navy necktie, matching navy track pants, white sneakers, '
    'a lanyard with a silver whistle around his neck, a brown clipboard'
)

STYLE = (
    'Bright Korean high-school baseball webtoon illustration, clean thin dark-brown line art, soft cel shading, '
    'warm natural skin tones, detailed anime eyes, full body from the top of the head to the shoes, '
    'standing in three-quarter view toward the viewer, standing straight with both feet planted'
)

POSE = {
    'full': (
        'Pose 1, calm and helpful: he stands with the clipboard held in both hands at his waist, '
        'body turned slightly to his left, looking straight at the viewer with a friendly small smile, '
        'one hand lifted a little as if about to explain something'
    ),
    'p2': (
        'Pose 2, cheering: he throws his right fist high up in the air with a huge delighted open-mouthed cheer, '
        'eyes happily closed, head tilted back a little, the clipboard pressed against his chest with his left arm, '
        'one knee lifted slightly as if jumping, the whistle swinging out'
    ),
    'p3': (
        'Pose 3, analysing: he stands with a serious focused face, brows slightly drawn, eyes narrowed, '
        'holding the clipboard up in front of his chest with his left hand and pointing at it with the index '
        'finger of his right hand, mouth closed and determined, shoulders squared'
    ),
}

CHROMA = (
    'Replace the whole background with a completely plain flat solid pure ' + COLOR + ' chroma-key colour, '
    'including the narrow gaps between hair strands, between the arms and the torso and between the legs - '
    'no gradient, no shadow, no ground, no text, no watermark, no border, no frame.'
)


def run(pose):
    os.makedirs(f'{GEN}', exist_ok=True)
    if pose == 'full':
        prompt = f'Full-body character illustration of {IDENT}. {POSE[pose]}. {STYLE}. {CHROMA}'
        cmd = ['images', prompt, '--out', f'{GEN}/junho_full_raw.png']
    else:
        prompt = (
            'Use the reference image as the exact same character. Keep the SAME body size and the SAME floor '
            'position: his shoes must stay where they are in the reference, and the whole figure from the top of '
            'his head to his shoes must stay completely inside the frame with plenty of empty space around him. '
            'Keep his identity exactly the same: ' + IDENT + '; identical face, hairstyle, outfit design and '
            'colours, identical bright Korean webtoon art style, line art and cel shading. '
            'Change his arms, hands, head and expression: ' + POSE[pose] + '. Both feet stay planted on the '
            'same spot. ' + CHROMA
        )
        cmd = ['images', prompt, '--edit', f'{GEN}/junho_full_raw.png',
               '--out', f'{GEN}/{pose}_raw.png']
    r = subprocess.run(cmd, capture_output=True, text=True, cwd='/workspace')
    raw = f'{GEN}/junho_full_raw.png' if pose == 'full' else f'{GEN}/{pose}_raw.png'
    if not (os.path.exists(raw) and os.path.getsize(raw) > 10000):
        print(pose, 'GEN FAIL', r.stdout[-300:], r.stderr[-300:])
        return False
    print(pose, 'gen OK', raw)
    r2 = subprocess.run(['python3', f'{W}/tools/cutout2.py', raw, raw,
                         f'{GEN}/junho_{pose}.webp', '--key', KEY, '--mode', 'self',
                         '--debug', f'{GEN}/junho_{pose}_dark.png'],
                        capture_output=True, text=True)
    print('   cut', pose, r2.stdout.strip()[-400:], r2.stderr.strip()[-300:])
    return True


if __name__ == '__main__':
    for p in sys.argv[1:]:
        run(p)
