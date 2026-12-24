
import unittest

from src.analyzer import analyze_text


class TestAnalyzer(unittest.TestCase):

    def test_word_count(self):
        result = analyze_text("Hello world")
        self.assertEqual(result["words"], 2)

    def test_character_count(self):
        result = analyze_text("Hello")
        self.assertEqual(result["characters"], 5)

    def test_sentence_count(self):
        result = analyze_text("Hello. How are you?")
        self.assertEqual(result["sentences"], 2)


if __name__ == "__main__":
    unittest.main()
  
