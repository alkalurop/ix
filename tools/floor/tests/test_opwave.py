from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "textures"))

import numpy as np  # noqa: E402
from opwave import build_parser, render, render_array  # noqa: E402


APPROVED = dict(size=256, seed=11, warp=2.0, calm=0.5, calm_y=0.42, calm_width=0.6)


def _max_wrap_vs_interior(arr, axis: int):
    """Max |Δ| across the torus join vs max |Δ| of interior neighbours."""
    step = np.abs(arr - np.roll(arr, 1, axis=axis))
    wrap = step.take(0, axis=axis)
    interior = np.delete(step, 0, axis=axis)
    return float(wrap.max()), float(interior.max())


class OpwaveCliTest(unittest.TestCase):
    def test_parser_flags_and_defaults(self) -> None:
        p = build_parser()
        a = p.parse_args([])
        self.assertEqual(a.size, 4096)
        self.assertEqual(a.seed, 7)
        self.assertEqual(a.stripes, 18)
        self.assertEqual(a.warp, 1.2)
        self.assertEqual(a.octaves, 2)
        self.assertEqual(a.angle, 1)
        self.assertEqual(a.edge, 1.0)
        self.assertFalse(a.invert)
        self.assertEqual(a.calm, 0.0)
        self.assertEqual(a.calm_y, 0.5)
        self.assertEqual(a.calm_width, 1.0)
        self.assertEqual(a.out, "wave.png")
        self.assertFalse(a.preview)
        help_text = p.format_help()
        for flag in (
            "--size",
            "--seed",
            "--stripes",
            "--warp",
            "--octaves",
            "--angle",
            "--edge",
            "--invert",
            "--calm",
            "--calm-y",
            "--calm-width",
            "--out",
            "--preview",
        ):
            self.assertIn(flag, help_text)

    def test_approved_preset_parses(self) -> None:
        a = build_parser().parse_args(
            [
                "--size",
                "8192",
                "--seed",
                "11",
                "--warp",
                "2.0",
                "--calm",
                "0.5",
                "--calm-y",
                "0.42",
                "--calm-width",
                "0.6",
                "--out",
                "wave.png",
            ]
        )
        self.assertEqual(a.size, 8192)
        self.assertEqual(a.seed, 11)
        self.assertEqual(a.warp, 2.0)
        self.assertEqual(a.calm, 0.5)
        self.assertEqual(a.calm_y, 0.42)
        self.assertEqual(a.calm_width, 0.6)


class OpwaveSeamTest(unittest.TestCase):
    def test_roll_tiling_has_no_extra_seam(self) -> None:
        arr = render_array(**APPROVED)
        self.assertEqual(arr.shape, (256, 256))
        self.assertGreater(arr.max() - arr.min(), 0.5)
        for axis in (0, 1):
            wrap, interior = _max_wrap_vs_interior(arr, axis)
            self.assertLessEqual(
                wrap,
                interior + 1e-5,
                f"axis {axis} wrap jump {wrap} exceeds interior {interior}",
            )

        tiled = np.tile(arr, (2, 2))
        seam_y = abs(tiled[255, :] - tiled[256, :]).max()
        interior_y = abs(np.diff(arr, axis=0)).max()
        seam_x = abs(tiled[:, 255] - tiled[:, 256]).max()
        interior_x = abs(np.diff(arr, axis=1)).max()
        self.assertLessEqual(seam_y, interior_y + 1e-5)
        self.assertLessEqual(seam_x, interior_x + 1e-5)

    def test_uint8_tile_matches_float_field(self) -> None:
        im = render(**APPROVED)
        pix = np.asarray(im, dtype=np.int16)
        self.assertEqual(pix.shape, (256, 256))
        self.assertEqual(im.mode, "L")
        wrap_x = abs(pix[:, 0] - pix[:, -1]).max()
        interior_x = abs(np.diff(pix, axis=1)).max()
        wrap_y = abs(pix[0, :] - pix[-1, :]).max()
        interior_y = abs(np.diff(pix, axis=0)).max()
        self.assertLessEqual(int(wrap_x), int(interior_x) + 1)
        self.assertLessEqual(int(wrap_y), int(interior_y) + 1)
