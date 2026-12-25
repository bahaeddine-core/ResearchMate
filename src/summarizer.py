
import re
from collections import Counter


STOP_WORDS = {
    "the", "is", "and", "a", "an", "of", "to", "in",
    "for", "on", "with", "are", "was", "it",
    "في", "من", "على", "إلى", "عن", "أن", "هذا",
    "هذه", "هو", "هي", "و", "ما", "مع",
    "التي", "الذي", "الذين", "كان", "كانت", "قد", "لا", "لم", "لن",
    "إن", "أو", "ثم", "كل", "بين", "عند", "ذلك", "تلك", "كما",
    "be", "as", "at", "by", "or", "this", "that", "from"
}


def get_words(text):
    clean_text = re.sub(r"[\u064B-\u065F\u0670\u0640]", "", text.lower())
    return re.findall(r"\w+", clean_text)


def summarize_text(text, max_sentences=3):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    if not isinstance(max_sentences, int) or isinstance(max_sentences, bool):
        raise TypeError("max_sentences must be an integer")

    if max_sentences < 1:
        raise ValueError("max_sentences must be positive")

    if not text.strip():
        return ""

    sentences = re.split(r"(?<=[.!?؟])\s+", text.strip())
    sentences = [s.strip() for s in sentences if s.strip()]

    words = get_words(text)

    keywords = [
        word for word in words
        if word not in STOP_WORDS and len(word) > 1
    ]

    frequencies = Counter(keywords)

    def score_sentence(sentence):
        important = [w for w in get_words(sentence) if w in frequencies]

        if not important:
            return 0

        return sum(frequencies[w] for w in important) / len(important)

    ranked = sorted(
        enumerate(sentences),
        key=lambda item: (-score_sentence(item[1]), item[0])
    )

    selected = sorted(
        ranked[:max_sentences],
        key=lambda item: item[0]
    )

    return " ".join(sentence for _, sentence in selected)

