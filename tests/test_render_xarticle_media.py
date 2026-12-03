import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from render_xarticle_media import extract_media, media_filenames


class RenderXArticleMediaTests(unittest.TestCase):
    def test_extracts_gif_and_video_in_source_order(self):
        fx = {
            'tweet': {
                'article': {
                    'media_entities': [
                        {
                            'media_id': 'gif-1',
                            'media_info': {
                                '__typename': 'ApiGif',
                                'preview_image': {'original_img_url': 'https://example.org/gif-1.jpg'},
                                'variants': [{
                                    'content_type': 'video/mp4',
                                    'bit_rate': 0,
                                    'url': 'https://video.example.org/gif-1.mp4',
                                }],
                            },
                        },
                        {
                            'media_id': 'video-1',
                            'media_info': {
                                '__typename': 'ApiVideo',
                                'duration_millis': 58000,
                                'preview_image': {'original_img_url': 'https://example.org/video-1.jpg'},
                                'variants': [
                                    {'content_type': 'video/mp4', 'bit_rate': 256000,
                                     'url': 'https://video.example.org/video-1-low.mp4'},
                                    {'content_type': 'video/mp4', 'bit_rate': 2176000,
                                     'url': 'https://video.example.org/video-1-mid.mp4'},
                                    {'content_type': 'video/mp4', 'bit_rate': 10368000,
                                     'url': 'https://video.example.org/video-1-high.mp4'},
                                ],
                            },
                        },
                        {
                            'media_id': 'still-1',
                            'media_info': {
                                '__typename': 'ApiImage',
                                'original_img_url': 'https://example.org/still-1.jpg',
                            },
                        },
                    ],
                },
            },
        }

        media = extract_media(fx)
        self.assertEqual(list(media), ['gif-1', 'video-1'])
        self.assertEqual(media['gif-1'], {
            'kind': 'gif',
            'mp4_url': 'https://video.example.org/gif-1.mp4',
            'poster_url': 'https://example.org/gif-1.jpg',
            'duration_ms': None,
        })
        self.assertEqual(media['video-1']['kind'], 'video')
        self.assertEqual(media['video-1']['mp4_url'], 'https://video.example.org/video-1-mid.mp4')
        self.assertEqual(media['video-1']['duration_ms'], 58000)

    def test_filenames_support_media_id_or_numbered_prefix(self):
        self.assertEqual(media_filenames('123'), ('123.mp4', '123-poster.jpg'))
        self.assertEqual(media_filenames('123', index=2, prefix='vid'), ('vid-2.mp4', 'vid-2-poster.jpg'))


if __name__ == '__main__':
    unittest.main()
