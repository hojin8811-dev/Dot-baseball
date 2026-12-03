"""v27 — 투수 정면 투구 스프라이트(fp_0~4) 생성.
원본: preview/v27_pitcher_sheet.png (5포즈 시트, 마젠타 배경 · 생성 프롬프트는 HANDOFF §2-V27)
1) 마젠타 키아웃 + 프린지 제거
2) 5프레임 공통 배율(서 있는 자세 높이 132px)로 144×144 캔버스에 배치
3) 발밑 중심을 x=72, 발끝을 y=139 에 맞춤 (기존 fp_* 와 동일 기준)
4) WebP(무손실) 저장 + 공(빨간 실밥) 중심 실측 → BALL_PT 표 출력
"""
import os
import numpy as np
from PIL import Image

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'preview', 'v27_pitcher_sheet.png')
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'chibi')
RUNS = [(83, 330), (444, 681), (779, 1072), (1165, 1470), (1554, 1845)]
TARGET_STAND_H = 132.0      # 144 캔버스에서 서 있는 자세(모자 위~발끝) 높이
FEET_Y = 139                # 기존 fp_* 와 같은 발끝선
CX = 72.0

im = Image.open(SRC).convert('RGB')
a = np.array(im).astype(int)
r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
bg = (r > 150) & (g < 120) & (b > 150) & ((r - g) > 70) & ((b - g) > 70)
alpha = np.where(bg, 0, 255).astype(np.uint8)
rgba = np.dstack([a.astype(np.uint8), alpha])
full = Image.fromarray(rgba, 'RGBA')

# 1프레임 기준 배율
def frame_crop(i):
    x0, x1 = RUNS[i]
    return full.crop((x0, 0, x1 + 1, full.height))

def stats(fr):
    ar = np.array(fr)[:, :, 3] > 8
    ys, xs = np.where(ar)
    top, bot = ys.min(), ys.max()
    h = bot - top + 1
    fy0 = bot - int(h * .12)
    fys, fxs = np.where(ar[fy0:bot + 1])
    return dict(top=top, bot=bot, h=h, feet_cx=float(fxs.mean()), w=xs.max() - xs.min() + 1,
                xmin=int(xs.min()), xmax=int(xs.max()))

frames = [frame_crop(i) for i in range(5)]
st = [stats(f) for f in frames]
scale = TARGET_STAND_H / st[0]['h']
print('scale', round(scale, 4), 'stand h', st[0]['h'])

# 공(빨간 실밥) 실측 — 프레임별
def ball_of(fr, s):
    ar = np.array(fr).astype(int)
    rr, gg, bb, aa = ar[:, :, 0], ar[:, :, 1], ar[:, :, 2], ar[:, :, 3]
    red = (aa > 8) & (rr > 150) & (gg < 95) & (bb < 110) & ((rr - gg) > 90)
    ys, xs = np.where(red)
    if len(ys) < 40:
        return None
    return (float(xs.mean()), float(ys.mean()), len(ys))

res = {}
for i, fr in enumerate(frames):
    s = st[i]
    w2 = max(1, int(round(fr.width * scale)))
    h2 = max(1, int(round(fr.height * scale)))
    small = fr.resize((w2, h2), Image.LANCZOS)
    # 리사이즈 후 프린지(마젠타) 한 번 더 제거
    ar = np.array(small).astype(int)
    rr, gg, bb = ar[:, :, 0], ar[:, :, 1], ar[:, :, 2]
    fringe = (rr > 140) & (gg < 130) & (bb > 140) & ((rr - gg) > 55) & ((bb - gg) > 55)
    ar[:, :, 3] = np.where(fringe, 0, ar[:, :, 3])
    small = Image.fromarray(ar.astype(np.uint8), 'RGBA')
    # 배치 — 리사이즈 결과의 실제 콘텐츠 bbox 로 발끝을 맞춘다
    ar3 = np.array(small)[:, :, 3] > 8
    ys3, xs3 = np.where(ar3)
    bot3, top3 = ys3.max(), ys3.min()
    feet_x = (s['feet_cx'] - s['xmin']) * scale + xs3.min() * 0 + 0  # placeholder
    feet_x = s['feet_cx'] * scale
    ox = int(round(CX - feet_x))
    canvas = Image.new('RGBA', (144, 144), (0, 0, 0, 0))
    oy = FEET_Y - int(bot3)
    canvas.alpha_composite(small, (ox, oy))
    canvas.save(f'{OUT}/fp_{i}.webp', 'WEBP', quality=92, method=6)
    bpt = ball_of(fr, scale)
    if bpt:
        bx = bpt[0] * scale + ox
        by = bpt[1] * scale + oy
        res[i] = ((bx - CX) / TARGET_STAND_H, (FEET_Y - by) / TARGET_STAND_H, bpt[2])
    ar2 = np.array(canvas)[:, :, 3] > 8
    ys, xs = np.where(ar2)
    print(f'fp_{i}: bbox x{xs.min()}-{xs.max()} y{ys.min()}-{ys.max()} h{ys.max()-ys.min()+1} '
          f'ball={res.get(i)}')
print('BALL_PT', {k: (round(v[0], 3), round(v[1], 3)) for k, v in res.items()})
