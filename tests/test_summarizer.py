import unittest

from src.summarizer import summarize_text


class TestSummarizer(unittest.TestCase):

    def test_empty_text(self):
        self.assertEqual(summarize_text(""), "")

    def test_summary_length(self):
        text = (
            "Python is a programming language. "
            "Python is used in artificial intelligence. "
            "Python is popular among developers. "
            "The sky is blue."
        )

        result = summarize_text(text, max_sentences=2)
        self.assertEqual(len(result.split(". ")), 2)

    def test_arabic_text(self):
        text = (
            "الذكاء الاصطناعي علم مهم. "
            "الذكاء الاصطناعي يساعد في تحليل البيانات. "
            "الرياضة مفيدة للصحة."
        )

        result = summarize_text(text, max_sentences=2)
        self.assertTrue(len(result) > 0)

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            summarize_text(123)

    def test_invalid_sentence_limit(self):
        with self.assertRaises(ValueError):
            summarize_text("Hello world.", 0)


if __name__ == "__main__":
    unittest.main()
  
