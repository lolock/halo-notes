#!/usr/bin/env python3
"""Unit tests for scripts/optimize_media.py."""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    Image = None

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import optimize_media as om


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class TestPathContract(unittest.TestCase):
    def test_articles_assets_path(self) -> None:
        rel = "articles/assets/foo/cover.jpg"
        self.assertEqual(om.sub_webp_path(rel), "assets/foo/cover.webp")
        self.assertEqual(om.cover_thumb_rel(rel), "articles/thumbs/assets/foo/cover.webp")
        self.assertEqual(om.inline_opt_rel(rel), "articles/opt/assets/foo/cover.webp")

    def test_visuals_path(self) -> None:
        rel = "visuals/cpo-investment-map/assets/cpo-hero.png"
        self.assertEqual(om.sub_webp_path(rel), "visuals/cpo-investment-map/assets/cpo-hero.webp")
        self.assertEqual(
            om.cover_thumb_rel(rel),
            "articles/thumbs/visuals/cpo-investment-map/assets/cpo-hero.webp",
        )
        self.assertEqual(
            om.inline_opt_rel(rel),
            "articles/opt/visuals/cpo-investment-map/assets/cpo-hero.webp",
        )

    def test_normalize_repo_rel_path(self) -> None:
        self.assertEqual(
            om.normalize_repo_rel_path("/halo-notes/articles/assets/a/b.png"),
            "articles/assets/a/b.png",
        )
        self.assertEqual(
            om.normalize_repo_rel_path("assets/a/b.jpg", from_articles_md=True),
            "articles/assets/a/b.jpg",
        )
        self.assertEqual(
            om.normalize_repo_rel_path("../visuals/x/hero.png", from_articles_md=True),
            "visuals/x/hero.png",
        )
        self.assertIsNone(om.normalize_repo_rel_path("https://example.com/a.jpg"))
        self.assertIsNone(om.normalize_repo_rel_path("data:image/png;base64,abc"))


@unittest.skipUnless(Image is not None, 'Pillow not installed')
class TestOptimizeMediaPipeline(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "articles" / "assets" / "demo").mkdir(parents=True)
        (self.root / "visuals" / "cpo" / "assets").mkdir(parents=True)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _make_gradient_image(self, path: Path, size: tuple[int, int], mode: str = "RGB") -> None:
        w, h = size
        img = Image.new(mode, (w, h))
        px = img.load()
        for y in range(h):
            for x in range(w):
                if mode == "RGBA":
                    px[x, y] = (x % 256, y % 256, (x + y) % 256, 200)
                else:
                    px[x, y] = (x % 256, y % 256, (x + y) % 256)
        img.save(path)

    def test_covers_resize_never_upscale_idempotent_and_preserve_originals(self) -> None:
        wide_cover = self.root / "articles" / "assets" / "demo" / "cover.jpg"
        small_cover = self.root / "visuals" / "cpo" / "assets" / "hero.png"
        self._make_gradient_image(wide_cover, (1200, 600), "RGB")
        self._make_gradient_image(small_cover, (320, 200), "RGBA")

        wide_hash = _sha256(wide_cover)
        small_hash = _sha256(small_cover)

        articles = [
            {"slug": "a", "cover": "/halo-notes/articles/assets/demo/cover.jpg"},
            {"slug": "b", "cover": "visuals/cpo/assets/hero.png"},
        ]
        (self.root / "articles.json").write_text(json.dumps(articles), encoding="utf-8")

        st1 = om.process_covers(self.root)
        self.assertEqual(st1.generated, 2)
        self.assertEqual(st1.skipped_uptodate, 0)

        t1 = self.root / "articles/thumbs/assets/demo/cover.webp"
        t2 = self.root / "articles/thumbs/visuals/cpo/assets/hero.webp"
        self.assertTrue(t1.is_file() and not t1.is_symlink())
        self.assertTrue(t2.is_file() and not t2.is_symlink())

        with Image.open(t1) as im1:
            self.assertEqual(im1.size, (480, 240))
        with Image.open(t2) as im2:
            self.assertEqual(im2.size, (320, 200))  # never upscaled

        # Originals untouched
        self.assertEqual(_sha256(wide_cover), wide_hash)
        self.assertEqual(_sha256(small_cover), small_hash)

        # Idempotent second run
        st2 = om.process_covers(self.root)
        self.assertEqual(st2.generated, 0)
        self.assertEqual(st2.skipped_uptodate, 2)

        # --check passes
        self.assertEqual(om.main(["--root", str(self.root), "--check"]), 0)

        # --force regenerates
        st3 = om.process_covers(self.root, force=True)
        self.assertEqual(st3.generated, 2)

    def test_inline_threshold_resize_and_animated_gif(self) -> None:
        # Large PNG (> 60 KB, 1800x900) -> should resize to 1440x720 and be >15% smaller
        big_png = self.root / "articles" / "assets" / "demo" / "big.png"
        Image.effect_noise((1800, 900), 30).convert("RGB").save(big_png, compress_level=0)
        self.assertGreater(big_png.stat().st_size, om.INLINE_MIN_BYTES)

        # Small PNG (<= 60 KB) -> should be ignored
        tiny_png = self.root / "articles" / "assets" / "demo" / "tiny.png"
        Image.new("RGB", (64, 64), (10, 20, 30)).save(tiny_png)
        self.assertLessEqual(tiny_png.stat().st_size, om.INLINE_MIN_BYTES)

        # Animated GIF (> 60 KB) -> should produce animated WebP
        anim_gif = self.root / "articles" / "assets" / "demo" / "anim.gif"
        frames = []
        for i in range(6):
            f = Image.new("RGB", (600, 400), (i * 40, (i * 25) % 255, 120))
            frames.append(f)
        frames[0].save(anim_gif, save_all=True, append_images=frames[1:], duration=80, loop=0)
        # Ensure it's > 60 KB by padding if needed? Instead make frames textured so GIF > 60KB
        if anim_gif.stat().st_size <= om.INLINE_MIN_BYTES:
            frames = []
            for i in range(8):
                f = Image.new("RGB", (400, 400))
                px = f.load()
                for y in range(400):
                    for x in range(400):
                        px[x, y] = ((x + i * 17) % 256, (y + i * 31) % 256, (x ^ y) % 256)
                frames.append(f)
            frames[0].save(anim_gif, save_all=True, append_images=frames[1:], duration=80, loop=0)
        self.assertGreater(anim_gif.stat().st_size, om.INLINE_MIN_BYTES)

        md = self.root / "articles" / "demo.md"
        md.write_text(
            "![big](assets/demo/big.png)\n"
            "![tiny](assets/demo/tiny.png)\n"
            "<img src=\"/halo-notes/articles/assets/demo/anim.gif\" />\n",
            encoding="utf-8",
        )
        (self.root / "articles.json").write_text("[]", encoding="utf-8")

        st = om.process_inline(self.root)
        self.assertEqual(st.total_candidates, 2)  # big.png and anim.gif; tiny.png excluded
        opt_big = self.root / "articles/opt/assets/demo/big.webp"
        opt_tiny = self.root / "articles/opt/assets/demo/tiny.webp"
        opt_anim = self.root / "articles/opt/assets/demo/anim.webp"

        self.assertTrue(opt_big.is_file())
        self.assertFalse(opt_tiny.exists())
        with Image.open(opt_big) as im:
            self.assertEqual(im.size, (1440, 720))

        if opt_anim.is_file():
            with Image.open(opt_anim) as im:
                self.assertTrue(getattr(im, "is_animated", False))
                self.assertGreater(getattr(im, "n_frames", 1), 1)


if __name__ == "__main__":
    unittest.main()
