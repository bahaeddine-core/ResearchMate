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

    def test_paragraph_count(self):
        result = analyze_text(
            "First paragraph.\n\nSecond paragraph."
        )
        self.assertEqual(result["paragraphs"], 2)

    def test_empty_text(self):
        result = analyze_text("")

        self.assertEqual(result["words"], 0)
        self.assertEqual(result["unique_words"], 0)
        self.assertEqual(result["sentences"], 0)
        self.assertEqual(result["paragraphs"], 0)

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            analyze_text(123)

    def test_arabic_word_count(self):
        result = analyze_text(
            "مرحبا بالعالم هذا مشروعنا"
        )
        self.assertEqual(result["words"], 4)

    def test_mixed_languages(self):
        result = analyze_text(
            "Hello مرحبا World عالم"
        )
        self.assertEqual(result["words"], 4)

    def test_unique_words(self):
        result = analyze_text(
            "Hello hello World"
        )
        self.assertEqual(result["unique_words"], 2)

    def test_arabic_unique_words(self):
        result = analyze_text(
            "مرحبا مرحبا بالعالم"
        )
        self.assertEqual(result["unique_words"], 2)

    def test_most_common_words(self):
        result = analyze_text(
            "Python Python AI"
        )

        self.assertEqual(
            result["most_common_words"][0],
            ("python", 2)
        )


if __name__ == "__main__":
    unittest.main()
