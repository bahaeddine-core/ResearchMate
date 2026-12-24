
import re
from collections import Counter


def analyze_text(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    words = re.findall(r"\b\w+\b", text.lower())

    sentences = re.split(r"[.!?؟]+", text)
    sentences = [s for s in sentences if s.strip()]

    paragraphs = [
        p for p in re.split(r"\n\s*\n", text.strip())
        if p.strip()
    ]

    word_frequency = Counter(words)

    return {
        "characters": len(text),
        "words": len(words),
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "most_common_words": word_frequency.most_common(5)
    }
    
