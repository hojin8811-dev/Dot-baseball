#!/usr/bin/env python3
"""v35 — 다이빙 포즈 ff_1 배율 정렬(ff_0/2/3 과 머리·몸 크기 일치).

v33의 ff_1(호진 님 화풍으로 다시 그린 다이빙 컷)은 포즈 자체는 좋았지만
**원화가 0.66배로 작게 그려져** 있어서, 경기장에서 혼자 머리·몸이 작은 다른 캐릭터처럼 보였다.
(ff_0 머리 74px · ff_1 머리 45px → 같은 기준높이 132로 나누면 61% 크기)

여기서는 포즈를 다시 그리지 않고, 원화를 **머리 크기 기준으로 1.5배** 키워
ff_0/2/3 과 같은 머리(≈68px)·같은 선 굵기로 맞춘 뒤
  · 216×120 캔버스에 발끝선 y=119, 몸 중심 x=108 로 앉힌다
  · ff_0/2/3 팔레트로 색을 다시 맞춘다(팀 컬러 스왑이 같은 파란 픽셀을 잡도록)
  · 무손실 WebP 로 저장한다
결과물은 경기장에서 hgt(=132 기준) 로 그려져 **서 있는 야수와 같은 머리 크기**가 된다.

usage: python3 tools/v35_build_slide.py
"""
import os
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'assets', 'chibi', 'ff_1.webp')
OLD = os.path.join(ROOT, 'preview', 'v35_ff1_v33.webp')
DST = SRC
REF = [os.path.join(ROOT, 'assets', 'chibi', n + '.webp') for n in ('ff_0', 'ff_2', 'ff_3')]
SCALE = 1.5          # 45px 머리 → 68px (ff_0 68px)
CW, CH = 216, 120    # 결과 캔버스
FEET_Y = 119         # 발끝선(캔버스 바닥 1px 여유)
CX = 108.0


def palette():
    cols = {}
    for p in REF:
        a = np.array(Image.open(p).convert('RGBA')).astype(int)
        for px in a.reshape(-1, 4):
            if px[3] > 60:
                cols[(px[0], px[1], px[2])] = cols.get((px[0], px[1], px[2]), 0) + 1
    return [c for c, n in sorted(cols.items(), key=lambda kv: -kv[1]) if n >= 3]


def map_palette(im, pal):
    a = np.array(im).astype(int)
    pal_a = np.array(pal)
    flat = a.reshape(-1, 4).copy()
    for i, px in enumerate(flat):
        if px[3] <= 8:
            flat[i] = (0, 0, 0, 0)
            continue
        d = ((pal_a[:, 0] - px[0]) ** 2 + (pal_a[:, 1] - px[1]) ** 2 + (pal_a[:, 2] - px[2]) ** 2)
        c = pal[int(np.argmin(d))]
        flat[i, 0], flat[i, 1], flat[i, 2] = c
        flat[i, 3] = 255 if px[3] > 120 else (0 if px[3] < 60 else px[3])
    return Image.fromarray(flat.reshape(a.shape).astype(np.uint8), 'RGBA')


def bbox(im):
    a = np.array(im)[:, :, 3] > 8
    ys, xs = np.where(a)
    return int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())


def head_px(im):
    """머리(모자·헬멧 = 파란 덩어리)의 가로 크기 — 세트 배율을 맞추는 기준."""
    a = np.array(im).astype(int)
    r, g, b, al = a[:, :, 0], a[:, :, 1], a[:, :, 2], a[:, :, 3]
    m = (al > 60) & (b > 90) & ((b - r) > 40) & ((b - g) > 30)
    seen = np.zeros_like(m, dtype=bool)
    h, w = m.shape
    best = None
    for y in range(h):
        for x in range(w):
            if not m[y, x] or seen[y, x]:
                continue
            stack = [(x, y)]
            seen[y, x] = True
            xs, ys = [], []
            while stack:
                cx, cy = stack.pop()
                xs.append(cx)
                ys.append(cy)
                for nx, ny in ((cx+1, cy), (cx-1, cy), (cx, cy+1), (cx, cy-1)):
                    if 0 <= nx < w and 0 <= ny < h and m[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        stack.append((nx, ny))
            if best is None or len(xs) > best[0]:
                best = (len(xs), min(xs), max(xs), min(ys), max(ys))
    if not best:
        return 0, None
    return best[2] - best[1] + 1, best


def field_draw(im, hgt, grass):
    """경기장에서 그려지는 그대로(132 기준높이 · 40px) 흉내 낸 미리보기."""
    a = np.array(im)
    ys, xs = np.where(a[:, :, 3] > 8)
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max(), ys.max()
    crop = im.crop((int(x0), int(y0), int(x1) + 1, int(y1) + 1))
    k = hgt / 132.0
    dw, dh = max(1, int(round(crop.width * k))), max(1, int(round(crop.height * k)))
    return crop.resize((dw, dh), Image.LANCZOS)


def main():
    if not os.path.exists(OLD):
        Image.open(SRC).save(OLD)          # v33 원본 백업
        print('backup', OLD)
    src = Image.open(SRC).convert('RGBA')
    x0, y0, x1, y1 = bbox(src)
    crop = src.crop((x0, y0, x1 + 1, y1 + 1))
    print('src content', crop.size, 'head', head_px(src))
    w = int(round(crop.width * SCALE))
    h = int(round(crop.height * SCALE))
    up = crop.resize((w, h), Image.NEAREST)
    up = map_palette(up, palette())
    canvas = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
    px = int(round(CX - w / 2))
    py = FEET_Y - h + 1
    if px < 0 or py < 0 or px + w > CW or py + h > CH:
        raise SystemExit(f'does not fit: {w}x{h} at {px},{py}')
    canvas.alpha_composite(up, (px, py))
    canvas.save(DST, 'WEBP', lossless=True, quality=100, method=6)
    print('saved', DST, 'content', bbox(canvas), 'head', head_px(canvas))

    # 비교 시트 — ① 원화 2배 나란히 ② 경기장 크기(높이 40px)로 나란히
    names = ['ff_0', 'ff_2', 'ff_3']
    refs = [Image.open(os.path.join(ROOT, 'assets', 'chibi', n + '.webp')).convert('RGBA') for n in names]
    row = [refs[0], canvas, refs[1], refs[2]]
    pad = 8
    sheet = Image.new('RGBA', (CW * 2 + 144 * 3 + pad * 8, 264), (26, 30, 38, 255))
    for i, im in enumerate(row):
        scaled = im.resize((im.width * 2, im.height * 2), Image.NEAREST)
        sheet.alpha_composite(scaled, (pad + sum(int(x.width * 2) + pad for x in row[:i]), 8))
    grass = Image.new('RGBA', (sheet.width, 120), (58, 104, 56, 255))
    sheet.alpha_composite(grass, (0, 144))
    cx = pad
    for im in row:
        d = field_draw(im, 40, grass)
        sheet.alpha_composite(d, (cx, 144 + 78 - d.height))
        cx += d.width + pad
    sheet.convert('RGB').save(os.path.join(ROOT, 'preview', 'v35_ff1_compare.png'))
    print('compare', os.path.join(ROOT, 'preview', 'v35_ff1_compare.png'))


if __name__ == '__main__':
    main()
