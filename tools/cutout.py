#!/usr/bin/env python3
"""Remove a flat (near-white) background by flood-filling from the border,
then feather the alpha edge, trim and export a transparent WebP.

usage: cutout.py <src.png> <dst.webp> [--height 1024]
"""
import sys
from collections import deque
from PIL import Image, ImageFilter

def cut(src, dst, height=1024, tol=26):
    im = Image.open(src).convert('RGBA')
    w, h = im.size
    px = im.load()
    # reference background colour = median of the border ring
    ring = [px[x, 0] for x in range(0, w, 3)] + [px[x, h - 1] for x in range(0, w, 3)] \
         + [px[0, y] for y in range(0, h, 3)] + [px[w - 1, y] for y in range(0, h, 3)]
    rs = sorted(p[0] for p in ring); gs = sorted(p[1] for p in ring); bs = sorted(p[2] for p in ring)
    m = len(ring) // 2
    br, bg_, bb = rs[m], gs[m], bs[m]
    seen = bytearray(w * h)
    dq = deque()
    for x in range(w):
        dq.append((x, 0)); dq.append((x, h - 1))
    for y in range(h):
        dq.append((0, y)); dq.append((w - 1, y))
    while dq:
        x, y = dq.popleft()
        if x < 0 or y < 0 or x >= w or y >= h:
            continue
        i = y * w + x
        if seen[i]:
            continue
        r, g, b, a = px[x, y]
        if a < 12 or (abs(r - br) <= tol and abs(g - bg_) <= tol and abs(b - bb) <= tol):
            seen[i] = 1
            px[x, y] = (r, g, b, 0)
            dq.append((x + 1, y)); dq.append((x - 1, y))
            dq.append((x, y + 1)); dq.append((x, y - 1))
    # feather: erode alpha very slightly then blur so the outline stays crisp but not stair-stepped
    alpha = im.getchannel('A')
    alpha = alpha.filter(ImageFilter.GaussianBlur(0.8))
    im.putalpha(alpha)
    box = im.getbbox()
    if box:
        im = im.crop(box)
    if height and im.height != height:
        im = im.resize((max(1, round(im.width * height / im.height)), height), Image.LANCZOS)
    im.save(dst, 'WEBP', quality=90, method=6)
    return im.size, (br, bg_, bb)

if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    h = 1024
    if '--height' in sys.argv:
        h = int(sys.argv[sys.argv.index('--height') + 1])
    print(cut(src, dst, h))
