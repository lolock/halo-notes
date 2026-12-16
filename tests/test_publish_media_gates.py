import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import halo_publish
import validate_articles


def _pillow_usable() -> bool:
    try:
        from PIL import Image  # noqa: F401
        return True
    except ImportError:
        return False


class ExternalBodyImageGateTests(unittest.TestCase):
    def test_find_external_body_images_catches_md_html_and_ignores_local_and_fences(self):
        md = "\n".join([
            "# Title",
            "",
            "![md-https](https://cdn.example.com/one.png)",
            '![md-http](http://example.com/two.jpg "caption")',
            "![md-angle](<https://example.com/three.webp>)",
            "![md-proto-rel](//cdn.example.com/four.png)",
            '<img src="https://example.com/five.png" alt="five">',
            "<IMG class='hero' src='//cdn.example.com/six.jpg' />",
            "",
            "![local](articles/assets/demo/local.png)",
            '<img src="articles/assets/demo/local2.png">',
            "",
            "```markdown",
            "![in-backtick-fence](https://example.com/ignored1.png)",
            '<img src="https://example.com/ignored2.png">',
            "```",
            "",
            "~~~html",
            "![in-tilde-fence](https://example.com/ignored3.png)",
            '<img src="//cdn.example.com/ignored4.png">',
            "~~~",
            "",
            "![after-fence](https://example.com/seven.png)",
        ])
        found = validate_articles.find_external_body_images(md)
        self.assertEqual(
            found,
            [
                "https://cdn.example.com/one.png",
                "http://example.com/two.jpg",
                "https://example.com/three.webp",
                "//cdn.example.com/four.png",
                "https://example.com/five.png",
                "//cdn.example.com/six.jpg",
                "https://example.com/seven.png",
            ],
        )

    def test_find_markdown_header_issues_enforces_gate_and_honors_exceptions(self):
        with tempfile.TemporaryDirectory(prefix="halo-gate-test-") as tmp:
            tmp_root = Path(tmp)
            articles_dir = tmp_root / "articles"
            articles_dir.mkdir(parents=True)
            md_path = articles_dir / "sample.md"
            md_path.write_text(
                "\n".join([
                    "# Sample",
                    "- 原始链接：https://example.com/post",
                    "- 作者：Tester",
                    "- 发布时间：2026-01-01",
                    "---",
                    "![allowed](https://example.com/allowed.png)",
                    '<img src="https://example.com/blocked.png">',
                ]),
                encoding="utf-8",
            )

            with mock.patch.object(validate_articles, "ROOT", tmp_root), \
                 mock.patch.object(validate_articles, "ARTICLES_DIR", articles_dir):
                # Without exceptions file: both URLs flagged
                errors, _ = validate_articles.find_markdown_header_issues()
                self.assertIn(
                    "articles/sample.md: body image must be local, not a remote URL: https://example.com/allowed.png",
                    errors,
                )
                self.assertIn(
                    "articles/sample.md: body image must be local, not a remote URL: https://example.com/blocked.png",
                    errors,
                )

                # With exceptions file: only unexempted URL flagged
                docs_dir = tmp_root / "docs"
                docs_dir.mkdir()
                (docs_dir / "external-image-exceptions.json").write_text(
                    json.dumps({
                        "articles/sample.md": [
                            {"url": "https://example.com/allowed.png", "reason": "HTTP 404"}
                        ]
                    }),
                    encoding="utf-8",
                )
                errors_with_exc, _ = validate_articles.find_markdown_header_issues()
                self.assertNotIn(
                    "articles/sample.md: body image must be local, not a remote URL: https://example.com/allowed.png",
                    errors_with_exc,
                )
                self.assertIn(
                    "articles/sample.md: body image must be local, not a remote URL: https://example.com/blocked.png",
                    errors_with_exc,
                )


class PublishMediaDerivativeTests(unittest.TestCase):
    def test_generate_media_derivatives_skips_cleanly_without_pil(self):
        with tempfile.TemporaryDirectory(prefix="halo-nopil-test-") as tmp:
            tmp_root = Path(tmp)
            with mock.patch.dict(sys.modules, {"PIL": None, "PIL.Image": None}):
                created, modified = halo_publish.generate_media_derivatives(tmp_root)
            self.assertEqual(created, [])
            self.assertEqual(modified, [])

    @unittest.skipUnless(_pillow_usable(), "Pillow is not available in this environment")
    def test_generate_media_derivatives_creates_webp_and_is_idempotent(self):
        from PIL import Image

        with tempfile.TemporaryDirectory(prefix="halo-pil-test-") as tmp:
            tmp_root = Path(tmp)
            assets_dir = tmp_root / "articles" / "assets" / "demo"
            assets_dir.mkdir(parents=True)

            # Create a large cover PNG (> 480px wide) and noisy inline PNG (> 60KB, >15% WebP savings)
            import random
            rng = random.Random(42)
            cover_path = assets_dir / "cover.png"
            inline_path = assets_dir / "inline.png"
            img = Image.new("RGB", (1600, 1000))
            img.putdata([
                ((x // 4 + rng.randint(0, 25)) % 256, (y // 4 + rng.randint(0, 25)) % 256, 128)
                for y in range(1000)
                for x in range(1600)
            ])
            img.save(cover_path, format="PNG")
            img.save(inline_path, format="PNG")
            cover_bytes = cover_path.read_bytes()
            inline_bytes = inline_path.read_bytes()

            (tmp_root / "articles" / "demo.md").write_text(
                "\n".join([
                    "# Demo",
                    "- 原始链接：https://example.com/demo",
                    "- 作者：Tester",
                    "- 发布时间：2026-01-01",
                    "---",
                    "![inline](articles/assets/demo/inline.png)",
                ]),
                encoding="utf-8",
            )
            (tmp_root / "articles.json").write_text(
                json.dumps([
                    {
                        "title": "Demo",
                        "file": "articles/demo.md",
                        "date": "2026-01-01",
                        "published_at": "2026-01-01",
                        "source": "https://example.com/demo",
                        "summary": "Summary",
                        "quality": "A",
                        "cover": "articles/assets/demo/cover.png",
                        "category": "Tech",
                    }
                ]),
                encoding="utf-8",
            )

            created, modified = halo_publish.generate_media_derivatives(tmp_root)
            created_posix = [p.as_posix() for p in created]
            self.assertIn("articles/thumbs/assets/demo/cover.webp", created_posix)
            self.assertIn("articles/opt/assets/demo/inline.webp", created_posix)
            self.assertEqual(modified, [])
            # Originals must remain untouched
            self.assertEqual(cover_path.read_bytes(), cover_bytes)
            self.assertEqual(inline_path.read_bytes(), inline_bytes)

            # Second run should be idempotent
            created2, modified2 = halo_publish.generate_media_derivatives(tmp_root)
            self.assertEqual(created2, [])
            self.assertEqual(modified2, [])


if __name__ == "__main__":
    unittest.main()
