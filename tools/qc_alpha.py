#!/usr/bin/env python3
"""qc_alpha.py — find *forgotten background holes* left inside a cut-out PNG/WebP.

The flat studio background this art is drawn on is a perfectly uniform pure white, while
white clothing, socks, shoes and paper props are always shaded (gradient + line art).  So a
run of pixels that is opaque AND pure white AND almost zero-variance is background that the
matte missed — exactly the "white gap between hair strands / arm and torso / legs" defect.

usage: qc_alpha.py a.webp [b.webp ...]
"""
import sys
import numpy as np
import cv2
from PIL import Image


def report(path, verbose=True):
    im = Image.open(path).convert('RGBA')
    a = np.array(im).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3]
    white = ((al > 200) & (rgb.min(axis=2) >= 249)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(white, connectivity=4)
    bad = []
    for i in range(1, n):
        area = int(st[i, 4])
        if area < 25:
            continue
        m = lab == i
        v = rgb[m]
        if v.min() >= 251 and v.std() < 2.0:
            bad.append((area, tuple(int(x) for x in st[i, :4])))
    bad.sort(reverse=True)
    if verbose or bad:
        print(f'{path}: {im.size} flat-white leftovers={len(bad)} px={sum(b[0] for b in bad)} {bad[:6]}')
    return len(bad)


if __name__ == '__main__':
    tot = 0
    for p in sys.argv[1:]:
        tot += report(p)
    print('TOTAL leftover components:', tot)
