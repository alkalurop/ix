#!/usr/bin/env python3
"""Procedural seamless op-art wave stripes (numpy + PIL).

Tileable by construction: every warp term uses integer frequencies on a
2*pi torus. Gradient-based anti-aliasing. Optional --calm band flattens
warp in a horizontal strip.

Usage:
  python3 opwave.py --size 4096 --seed 7 --stripes 28 --warp 1.6 --octaves 4 --out wave.png
"""

from __future__ import annotations

import argparse

import numpy as np
from PIL import Image


def periodic_noise(X, Y, rng, octaves, base=1):
    """Sum of random sinusoids with integer frequencies -> tiles perfectly."""
    n = np.zeros_like(X)
    for o in range(octaves):
        f = base * 2**o
        for _ in range(3):
            kx, ky = rng.integers(-f, f + 1, 2)
            if kx == 0 and ky == 0:
                kx = f
            ph = rng.uniform(0, 2 * np.pi)
            n += np.sin(kx * X + ky * Y + ph) / (2**o)
    return n


def _periodic_gradient(s):
    """Central differences with wrap so AA stays tileable at the torus edge."""
    gy = 0.5 * (np.roll(s, -1, axis=0) - np.roll(s, 1, axis=0))
    gx = 0.5 * (np.roll(s, -1, axis=1) - np.roll(s, 1, axis=1))
    return gy, gx


def render_array(
    size=4096,
    seed=7,
    stripes=18,
    warp=1.2,
    octaves=2,
    angle=1,
    edge=1.0,
    invert=False,
    ss=1,
    calm=0.0,
    calm_y=0.5,
    calm_width=1.0,
):
    """Return the tile as a float32 array in [0, 1], shape (size*ss, size*ss)."""
    rng = np.random.default_rng(seed)
    n = size * ss
    t = np.arange(n, dtype=np.float32) * (2 * np.pi / n)
    x, y = np.meshgrid(t, t)
    # Domain warp twice (warp the warp) for liquid folds.
    wx = periodic_noise(x, y, rng, octaves)
    wy = periodic_noise(x, y, rng, octaves)
    x2, y2 = x + 0.35 * warp * wx, y + 0.35 * warp * wy
    field = periodic_noise(x2, y2, rng, octaves) * warp
    if calm > 0:
        # Periodic mask: 1 at calm_y (0..1 of tile height), 0 opposite.
        band = 0.5 + 0.5 * np.cos(y - 2.0 * np.pi * calm_y)
        width = max(float(calm_width), 1e-6)
        mask = 1.0 - float(calm) * np.power(band, 2.0 / width)
        field = field * mask
    # Base stripe direction: integer (angle, 1) keeps it periodic.
    phase = stripes * y + angle * x + field * stripes * 0.25
    s = np.sin(phase)
    gy, gx = _periodic_gradient(s)
    g = np.sqrt(gx * gx + gy * gy) + 1e-6
    img = np.clip(0.5 + s / (g * 2 * edge), 0, 1)
    if invert:
        img = 1 - img
    return img.astype(np.float32, copy=False)


def render(
    size=4096,
    seed=7,
    stripes=18,
    warp=1.2,
    octaves=2,
    angle=1,
    edge=1.0,
    invert=False,
    ss=1,
    calm=0.0,
    calm_y=0.5,
    calm_width=1.0,
):
    img = render_array(
        size,
        seed,
        stripes,
        warp,
        octaves,
        angle,
        edge,
        invert,
        ss,
        calm,
        calm_y,
        calm_width,
    )
    im = Image.fromarray((img * 255).astype(np.uint8))
    if ss > 1:
        im = im.resize((size, size), Image.LANCZOS)
    return im


def build_parser():
    p = argparse.ArgumentParser(
        description="Procedural seamless op-art wave stripes (tileable by construction)."
    )
    p.add_argument("--size", type=int, default=4096)
    p.add_argument("--seed", type=int, default=7)
    p.add_argument("--stripes", type=int, default=18, help="stripe pairs across tile (integer)")
    p.add_argument("--warp", type=float, default=1.2, help="liquid distortion strength")
    p.add_argument("--octaves", type=int, default=2, help="detail levels")
    p.add_argument("--angle", type=int, default=1, help="integer slant")
    p.add_argument("--edge", type=float, default=1.0, help="AA softness in px")
    p.add_argument("--invert", action="store_true")
    p.add_argument("--calm", type=float, default=0.0, help="0..1 flatten waves in a horizontal band")
    p.add_argument("--calm-y", type=float, default=0.5, help="band center, 0=top 1=bottom")
    p.add_argument("--calm-width", type=float, default=1.0, help="band width, bigger=wider")
    p.add_argument("--out", default="wave.png")
    p.add_argument("--preview", action="store_true", help="also save 2x2 tiled preview")
    return p


def main(argv=None):
    a = build_parser().parse_args(argv)
    im = render(
        a.size,
        a.seed,
        a.stripes,
        a.warp,
        a.octaves,
        a.angle,
        a.edge,
        a.invert,
        calm=a.calm,
        calm_y=a.calm_y,
        calm_width=a.calm_width,
    )
    im.save(a.out, optimize=True)
    if a.preview:
        w = 1024
        t = im.resize((w, w), Image.LANCZOS)
        pv = Image.new("L", (2 * w, 2 * w))
        for i in range(2):
            for j in range(2):
                pv.paste(t, (i * w, j * w))
        pv.save(a.out.replace(".png", "_preview2x2.png"))
    print("saved", a.out)


if __name__ == "__main__":
    main()
