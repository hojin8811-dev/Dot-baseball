#!/usr/bin/env python3
"""despill.py — 크로마 누끼 뒤 가장자리에 남은 키 색(초록/자홍) 기를 없앤다.

누끼(알파)는 그대로 두고 RGB만 고친다:
  · 알파가 255 미만인 가장자리 픽셀에서 k = G - max(R,B) (green) 또는 min(R,B) - G (magenta)
  · k > 0 이면 그만큼을 키 채널에서 덜어 낸다 (G -= k, 또는 R,B -= k)
  · 완전 불투명 픽셀도 기가 강하면(>6) 조금만 덜어 낸다(옷 위에 번진 경우)

usage: despill.py <in.webp> <out.webp> [--key green|magenta]
"""
import sys
import numpy as np
from PIL import Image


def despill(path, dst, key='green'):
    im = Image.open(path).convert('RGBA')
    a = np.array(im).astype(np.int32)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    if key == 'green':
        k = np.clip(g - np.maximum(r, b), 0, None)
        edge = (al > 0) & (al < 252)
        strong = (al >= 252) & (k > 6)
        g = g - np.where(edge, k, np.where(strong, (k - 6) // 2, 0))
    else:
        k = np.clip(np.minimum(r, b) - g, 0, None)
        edge = (al > 0) & (al < 252)
        strong = (al >= 252) & (k > 6)
        cut = np.where(edge, k, np.where(strong, (k - 6) // 2, 0))
        r, b = r - cut, b - cut
    out = np.stack([np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255), al], -1)
    Image.fromarray(out.astype(np.uint8), 'RGBA').save(dst, 'WEBP', quality=90, method=6)
    return im.size


if __name__ == '__main__':
    key = 'green'
    if '--key' in sys.argv:
        key = sys.argv[sys.argv.index('--key') + 1]
    print(despill(sys.argv[1], sys.argv[2], key))
