#!/usr/bin/env python3
"""cutout2.py — matte a character drawn on a flat background, including *closed* background holes.

v71's tools/cutout.py only flood-filled the outside border, so every background hole enclosed
by the drawing (between hair strands, between an arm and the torso, between the legs, around
props) stayed opaque white.  v72 takes the alpha from a **chroma render** of the same drawing:
the picture repainted with a flat key colour (#00FF00 or #FF00FF) behind the character, which
fills those interior gaps too.  The key colour sits far from every character palette, so the
matte is exact and no hole has to be guessed by colour or size heuristics.

Two modes:
  --mode orig   RGB comes from the ORIGINAL drawing (fidelity); alpha from the chroma render,
                aligned to the original by integer shift.  Use for an already existing pose.
  --mode self   RGB and alpha both come from the chroma render, with chroma spill removed by
                unmixing each edge pixel against the key colour.  Use for a newly generated
                pose that only exists on the chroma background.

usage:
  cutout2.py <base.png> <chroma.png> <dst.webp> [--key green|magenta] [--mode orig|self]
             [--height 1024] [--debug out.png]
"""
import sys
import numpy as np
import cv2
from PIL import Image, ImageFilter


KEY = {
    'green':   dict(t0=18, t1=95, kc=(0, 255, 0)),      # k = G - max(R,B)   (#00FF00 -> ~237)
    'magenta': dict(t0=22, t1=105, kc=(255, 0, 255)),   # k = min(R,B) - G   (#FF00FF -> ~255)
}


def key_excess(rgb, key):
    r = rgb[..., 0].astype(np.int32)
    g = rgb[..., 1].astype(np.int32)
    b = rgb[..., 2].astype(np.int32)
    if key == 'green':
        return g - np.maximum(r, b)
    return np.minimum(r, b) - g


def soft_step(x, lo, hi):
    t = np.clip((x - lo) / float(hi - lo), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def chroma_matte(chroma_rgb, key):
    """1.0 = character, 0.0 = key colour, smooth in between."""
    k = key_excess(chroma_rgb, key).astype(np.float32)
    p = KEY[key]
    return 1.0 - soft_step(k, p['t0'], p['t1'])


def border_bg_mask(rgb, tol=26):
    """v71-style outside flood fill of a flat background, returned as alpha (1 = keep)."""
    h, w, _ = rgb.shape
    px = rgb.astype(np.int16)
    ring = np.concatenate([px[0, ::3], px[h - 1, ::3], px[::3, 0], px[::3, w - 1]])
    br, bg_, bb = [int(np.median(ring[:, i])) for i in range(3)]
    near = ((np.abs(px[..., 0] - br) <= tol) & (np.abs(px[..., 1] - bg_) <= tol)
            & (np.abs(px[..., 2] - bb) <= tol)).astype(np.uint8)
    n, lab = cv2.connectedComponents(near, connectivity=4)
    b = set(lab[0, :]) | set(lab[-1, :]) | set(lab[:, 0]) | set(lab[:, -1])
    b.discard(0)
    out = np.ones((h, w), np.uint8)
    for i in b:
        out[lab == i] = 0
    return out


def align_shift(orig, matte, rng=6):
    """integer shift that best overlays the chroma matte on the original drawing's silhouette."""
    keep = border_bg_mask(orig).astype(np.float32)
    h, w = keep.shape
    best_cost, best = 1e18, (0, 0)
    for dy in range(-rng, rng + 1):
        for dx in range(-rng, rng + 1):
            M = np.float32([[1, 0, dx], [0, 1, dy]])
            m = cv2.warpAffine(matte, M, (w, h), borderValue=0)
            cost = float(np.abs(m - keep).sum())
            if cost < best_cost:
                best_cost, best = cost, (dx, dy)
    return best


def unmix(rgb, alpha, key):
    """Remove key-colour spill from edge pixels: C = a*F + (1-a)*K  ->  F."""
    K = np.array(KEY[key]['kc'], np.float32)
    a = alpha[..., None]
    out = rgb.astype(np.float32).copy()
    soft = (a[..., 0] > 0.02) & (a[..., 0] < 0.99)
    if soft.any():
        F = (rgb[soft].astype(np.float32) - (1 - a[soft]) * K) / np.maximum(a[soft], 0.02)
        out[soft] = np.clip(F, 0, 255)
    return out


def cut(base_path, chroma_path, dst, key='green', mode='orig', height=1024, debug=None, feather=0.7):
    base = Image.open(base_path).convert('RGB')
    ch = Image.open(chroma_path).convert('RGB')
    if ch.size != base.size:
        ch = ch.resize(base.size, Image.LANCZOS)
    b = np.array(base)
    c = np.array(ch)

    matte = chroma_matte(c, key)
    if mode == 'orig':
        dx, dy = align_shift(b, matte)
        M = np.float32([[1, 0, dx], [0, 1, dy]])
        matte = cv2.warpAffine(matte, M, (b.shape[1], b.shape[0]), borderValue=0)
        # what the plain border fill already proved to be background stays background
        matte = matte * border_bg_mask(b)
        rgb = b
    else:
        dx, dy = 0, 0
        rgb = unmix(c, matte, key)
    matte = np.clip(matte, 0.0, 1.0)

    alpha = Image.fromarray((matte * 255).round().astype(np.uint8), 'L')
    if feather:
        alpha = alpha.filter(ImageFilter.GaussianBlur(feather))
    im = Image.fromarray(rgb.astype(np.uint8)).convert('RGBA')
    im.putalpha(alpha)
    box = im.getbbox()
    if box:
        im = im.crop(box)
    if height and im.height != height:
        im = im.resize((max(1, round(im.width * height / im.height)), height), Image.LANCZOS)
    im.save(dst, 'WEBP', quality=90, method=6)

    if debug:
        a = np.array(im).astype(np.float32)
        bg = np.zeros_like(a)
        bg[..., 0], bg[..., 1], bg[..., 2] = 12, 12, 20
        al = a[..., 3:4] / 255.0
        comp = a[..., :3] * al + bg[..., :3] * (1 - al)
        Image.fromarray(comp.astype(np.uint8)).save(debug)

    return im.size, (dx, dy)


if __name__ == '__main__':
    a = sys.argv[1:]
    def opt(name, default):
        return a[a.index(name) + 1] if name in a else default
    print(cut(a[0], a[1], a[2], key=opt('--key', 'green'), mode=opt('--mode', 'orig'),
              height=int(opt('--height', 1024)), debug=opt('--debug', None)))
