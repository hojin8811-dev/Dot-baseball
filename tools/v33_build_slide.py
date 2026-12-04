#!/usr/bin/env python3
"""v33 — 야수 다이빙/슬라이딩 포즈 ff_1 재제작.

v24에 들어온 ff_1은 ff_0/2/3과 화풍이 따로 놀았다(납작한 채색, 다른 모자 모양, 작은 머리).
호진 님이 원하는 16비트 도트 화풍 그대로 다시 그린 시트에서
(시트는 `images` 명령으로 ff_0·ff_2·ff_3 참조 + 다이빙 포즈 1컷을 요청해 만들고
 preview/v33_ff1_gen.png 로 저장한다 — 저장소에는 결과 webp만 올린다)
네 번째(다이빙) 포즈를 떼어 내 ff_1.webp로 만든다.

  1) 마젠타(#FF00FF) 키아웃 + 테두리 프린지 제거
  2) 시트 1번(수비 대기) 포즈의 몸 높이를 ff_0(132px)에 맞춰 배율을 정한다
  3) 다이빙 포즈를 그 배율로 줄여 144×144 캔버스에 앉힌다 — 발끝(가장 아래 픽셀) y=139, 몸 중심 x=72
  4) ff_0·ff_2·ff_3 팔레트로 색을 맞춘다(팀 컬러 스왑이 같은 파란 픽셀을 잡도록)
  5) 무손실 WebP로 저장
"""
import os
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'preview', 'v33_ff1_gen.png')
DST = os.path.join(ROOT, 'assets', 'chibi', 'ff_1.webp')
REF = [os.path.join(ROOT, 'assets', 'chibi', n + '.webp') for n in ('ff_0', 'ff_2', 'ff_3')]
TARGET_H = 132.0     # ff_ 세트 기준 높이(ff_0 bbox h)
FEET_Y = 139         # 기존 ff_* 와 같은 발끝선
CX = 72.0
MAX_W = 140


def keyout(im):
    a = np.array(im.convert('RGB')).astype(int)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    magenta = (r > 140) & (b > 140) & (g < 130) & ((r - g) > 60) & ((b - g) > 60)
    # 마젠타와 섞인 가장자리(프린지)도 지운다 — 남으면 분홍 테두리가 보인다
    fringe = (r > 110) & (b > 110) & (g < 170) & ((r - g) > 28) & ((b - g) > 28)
    out = np.dstack([a.astype(np.uint8), np.where(magenta | fringe, 0, 255).astype(np.uint8)])
    return Image.fromarray(out, 'RGBA')


def columns(im):
    """알파가 있는 열 구간을 4덩어리로 나눈다(포즈 사이 빈 열 기준)."""
    a = np.array(im)[:, :, 3] > 8
    on = a.any(axis=0)
    runs, s = [], None
    for x, v in enumerate(on):
        if v and s is None:
            s = x
        elif not v and s is not None:
            runs.append((s, x - 1)); s = None
    if s is not None:
        runs.append((s, len(on) - 1))
    runs = [r for r in runs if r[1] - r[0] > 8]
    return runs


def bbox(im):
    a = np.array(im)[:, :, 3] > 8
    ys, xs = np.where(a)
    return xs.min(), ys.min(), xs.max(), ys.max()


def palette():
    cols = {}
    for p in REF:
        a = np.array(Image.open(p).convert('RGBA')).astype(int)
        for px in a.reshape(-1, 4):
            if px[3] > 60:
                cols[(px[0], px[1], px[2])] = cols.get((px[0], px[1], px[2]), 0) + 1
    # 빈도 높은 색만(안티에일리어싱 잡색 제거)
    return [c for c, n in sorted(cols.items(), key=lambda kv: -kv[1]) if n >= 3]


def map_palette(im, pal):
    a = np.array(im).astype(int)
    pal_a = np.array(pal)
    out = a.copy()
    flat = a.reshape(-1, 4)
    for i, px in enumerate(flat):
        if px[3] <= 8:
            flat[i] = (0, 0, 0, 0); continue
        d = ((pal_a[:, 0] - px[0]) ** 2 + (pal_a[:, 1] - px[1]) ** 2 + (pal_a[:, 2] - px[2]) ** 2)
        c = pal[int(np.argmin(d))]
        flat[i, 0], flat[i, 1], flat[i, 2] = c
        flat[i, 3] = 255 if px[3] > 120 else (0 if px[3] < 60 else px[3])
    out = flat.reshape(a.shape)
    return Image.fromarray(out.astype(np.uint8), 'RGBA')


def main():
    sheet = keyout(Image.open(SRC))
    runs = columns(sheet)
    print('pose columns', runs)
    assert len(runs) >= 4, runs
    # ① 기준 포즈(1번) 몸 높이 → ff_0 132px 배율
    stand = sheet.crop((runs[0][0], 0, runs[0][1] + 1, sheet.height))
    sx0, sy0, sx1, sy1 = bbox(stand)
    h_stand = sy1 - sy0 + 1
    scale = TARGET_H / h_stand
    print('stand h', h_stand, 'scale', round(scale, 4))
    # ② 다이빙 포즈
    d0, d1 = runs[3]
    dive = sheet.crop((d0, 0, d1 + 1, sheet.height))
    bx0, by0, bx1, by1 = bbox(dive)
    dive = dive.crop((bx0, by0, bx1 + 1, by1 + 1))
    w = int(round(dive.width * scale)); h = int(round(dive.height * scale))
    if w > MAX_W:
        k = MAX_W / w
        w = MAX_W; h = int(round(dive.height * scale * k))
        print('width fit', round(k, 3))
    dive = dive.resize((max(1, w), max(1, h)), Image.LANCZOS)
    dive = map_palette(dive, palette())
    canvas = Image.new('RGBA', (144, 144), (0, 0, 0, 0))
    x = int(round(CX - dive.width / 2))
    y = int(FEET_Y - dive.height + 1)
    canvas.alpha_composite(dive, (x, y))
    canvas.save(DST, 'WEBP', lossless=True, quality=100, method=6)
    bx0, by0, bx1, by1 = bbox(canvas)
    print('saved', DST, 'box', (bx0, by0, bx1, by1), 'w/h', (bx1 - bx0 + 1, by1 - by0 + 1))
    # 전후 비교 시트
    names = ['ff_0', 'ff_2', 'ff_3']
    ims = [Image.open(os.path.join(ROOT, 'assets', 'chibi', n + '.webp')).convert('RGBA') for n in names]
    ims.insert(1, canvas)
    prev = Image.open(os.path.join(ROOT, 'preview', 'v33_ff1_old.webp')).convert('RGBA') if os.path.exists(os.path.join(ROOT, 'preview', 'v33_ff1_old.webp')) else None
    out = Image.new('RGBA', (144 * (len(ims) + (1 if prev else 0)), 144), (22, 26, 34, 255))
    for i, im in enumerate(ims):
        out.alpha_composite(im, (i * 144, 0))
    if prev:
        out.alpha_composite(prev, (len(ims) * 144, 0))
    out.resize((out.width * 2, out.height * 2), Image.NEAREST).convert('RGB').save(
        os.path.join(ROOT, 'preview', 'v33_ff1_compare.png'))
    print('compare sheet saved')


if __name__ == '__main__':
    main()
