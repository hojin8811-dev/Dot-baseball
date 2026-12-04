#!/usr/bin/env python3
"""v31 — 타자 스프라이트(bat_0~2)의 눈동자를 '투수(위·안쪽)' 쪽으로 올린다.

배호진 님 지적(v30 검수): 타자 눈이 수평 옆(1·3루 관중석)을 봐서 투수를 쳐다보지 않는 것처럼 보인다.
원화는 우타자 기준 3/4 측면이라 얼굴이 오른쪽을 향한다. 얼굴 자체를 다시 그리지 않고,
**눈(검은자 + 흰자)을 위로 2px 올리고 눈 아래에 흰자 2줄**을 남겨 "눈을 들어 투수를 보는" 인상을 만든다.
(참고: 이 게임의 캐릭터는 144×144 원화를 경기장에서 40~60px로 그리므로, 픽셀 보정은 6~10배 확대해야 보인다.)

  python3 tools/v31_build_bat_gaze.py [--preview]
"""
import sys
import numpy as np
from PIL import Image

FILES = ["bat_0", "bat_1", "bat_2"]
LIFT = 1          # 눈을 위로 올리는 픽셀
SCLERA = 1        # 눈 아래에 남기는 흰자 줄 수
WHITE = np.array([250, 248, 242, 255], dtype=np.uint8)


def is_dark(p):
    return p[3] > 60 and p[0] < 80 and p[1] < 80 and p[2] < 95


def is_white(p):
    return p[3] > 60 and p[0] > 200 and p[1] > 190 and p[2] > 175


def is_skin(p):
    return p[3] > 60 and p[0] > 185 and p[1] > 140 and p[2] > 105 and int(p[0]) - int(p[2]) > 45


def find_eyes(a):
    """얼굴(살색) 안쪽 + 머리 영역(위 45%)에 있는 검은 덩어리 중 눈 모양(세로로 긴) 두 개."""
    h, w = a.shape[:2]
    op = np.array([a[y, x, 3] > 60 for y in range(h) for x in range(w)], bool).reshape(h, w)
    oy, ox = np.where(op)
    top, bot = oy.min(), oy.max()
    headBot = top + (bot - top) * 0.45          # 눈은 머리(위 45%) 안에 있다
    skin = np.zeros((h, w), bool)
    for y in range(h):
        for x in range(w):
            if is_skin(a[y, x]):
                skin[y, x] = True
    ys, xs = np.where(skin)
    if not len(ys):
        return []
    sx0, sy0, sx1, sy1 = xs.min(), ys.min(), xs.max(), ys.max()
    dark = np.zeros((h, w), bool)
    for y in range(h):
        for x in range(w):
            if is_dark(a[y, x]):
                dark[y, x] = True
    seen = np.zeros((h, w), bool)
    cand = []
    for y in range(sy0 + 1, sy1):
        for x in range(sx0 + 1, sx1):
            if seen[y, x] or not dark[y, x]:
                continue
            stack = [(x, y)]
            bb = [x, y, x, y, 0]
            while stack:
                px, py = stack.pop()
                if px < 0 or py < 0 or px >= w or py >= h:
                    continue
                if seen[py, px] or not dark[py, px]:
                    continue
                seen[py, px] = True
                bb[4] += 1
                bb[0] = min(bb[0], px); bb[1] = min(bb[1], py)
                bb[2] = max(bb[2], px); bb[3] = max(bb[3], py)
                stack += [(px + 1, py), (px - 1, py), (px, py + 1), (px, py - 1)]
            x0, y0, x1, y1, n = bb
            if (n >= 12 and x0 > sx0 and x1 < sx1 and y0 > sy0 and y1 < sy1
                    and 3 <= (x1 - x0 + 1) <= 12 and 6 <= (y1 - y0 + 1) <= 14
                    and y1 <= headBot):
                cand.append((n, (x0, y0, x1, y1)))
    cand.sort(reverse=True)
    eyes = [b for _, b in cand[:2]]
    if len(eyes) == 2:
        (ax0, ay0, ax1, ay1), (bx0, by0, bx1, by1) = eyes
        ov = min(ay1, by1) - max(ay0, by0)
        if ov < min(ay1 - ay0, by1 - by0) * 0.3:     # 세로로 나란하지 않으면 눈이 아니다
            return []
    eyes.sort()
    return eyes


def gaze_eyes(a, boxes):
    """각 눈의 위/아래 3분할 흰자 수 — 보정 전후 확인용."""
    rows = []
    for (x0, y0, x1, y1) in boxes:
        hh = y1 - y0 + 1
        th = max(1, round(hh / 3))
        wt = wb = 0
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if is_white(a[y, x]):
                    if y < y0 + th:
                        wt += 1
                    if y > y1 - th:
                        wb += 1
        rows.append({"box": [x0, y0, x1, y1], "whiteTop": wt, "whiteBottom": wb})
    return rows


def shift_eyes(a, boxes):
    out = a.copy()
    for (x0, y0, x1, y1) in boxes:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                p = a[y, x]
                if is_dark(p) or is_white(p):
                    out[y - LIFT, x] = p
        for yy in range(y1 - SCLERA + 1, y1 + 1):
            for x in range(x0, x1 + 1):
                if is_dark(a[yy, x]) or is_white(a[yy, x]) or is_dark(out[yy, x]):
                    out[yy, x] = WHITE
    return out


def main():
    preview = "--preview" in sys.argv
    tiles = []
    for k in FILES:
        path = f"assets/chibi/{k}.webp"
        src = Image.open(path).convert("RGBA")
        a = np.array(src)
        boxes = find_eyes(a)
        print(k, "eyes", boxes, "gaze", gaze_eyes(a, boxes))
        if len(boxes) < 2:
            print("  !! 눈을 찾지 못했습니다 — 그대로 둡니다")
            continue
        out = shift_eyes(a, boxes)
        Image.fromarray(out).save(path, "WEBP", quality=95, method=6)
        print("  ->", path, "gaze", gaze_eyes(out, boxes))
        if preview:
            head0 = src.crop((52, 38, 122, 96))
            head1 = Image.fromarray(out).crop((52, 38, 122, 96))
            tiles.append((k, head0, head1))
    if preview and tiles:
        S = 8
        cols = len(tiles)
        sheet = Image.new("RGB", (cols * 300, 620), (26, 30, 38))
        for i, (k, h0, h1) in enumerate(tiles):
            for j, hh in enumerate((h0, h1)):
                big = hh.resize((hh.width * 3, hh.height * 3), Image.NEAREST)
                sheet.paste(big.convert("RGB"), (i * 300 + 6, 40 + j * 290), big)
        sheet.save("preview/v31_bat_eyes.png")
        print("preview/v31_bat_eyes.png")


main()
