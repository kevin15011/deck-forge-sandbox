import unittest

import textkit


class TextkitTest(unittest.TestCase):
    def test_slug_joins_words(self):
        self.assertEqual(textkit.slug("  Hello  Big World "), "hello-big-world")

    def test_word_count_ignores_extra_spaces(self):
        self.assertEqual(textkit.word_count(" one  two "), 2)
