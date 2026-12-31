"""Regression cases for incomplete metadata in the public page."""
import unittest

from verify import Links


class PreviewFields(unittest.TestCase):
    def test_empty_metadata_key_names_the_attribute(self):
        for attr in ('name', 'property'):
            for value in ('', '=""', '="   "'):
                with self.subTest(attr=attr, value=value):
                    with self.assertRaisesRegex(ValueError, f'Empty meta attribute: {attr}'):
                        Links().feed(f'<meta {attr}{value} content="text">')

    def test_charset_needs_no_preview_key(self):
        page = Links()
        page.feed('<meta charset="utf-8"><meta property="og:title" content="Example">')
        self.assertEqual(page.preview, {'og:title': 'Example'})


if __name__ == '__main__':
    unittest.main()
