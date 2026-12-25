
import re
from collections import Counter


def analyze_text(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    # Extract Arabic and English words
    clean_text = re.sub(r"[\u064B-\u065F\u0670\u0640]", "", text.lower())
    words = re.findall(r"\w+", clean_text)
        r"[\u0600-\u06FF\w]+",
        text.lower()
    )

    # Count sentences
    sentences = re.split(r"[.!?؟]+", text)
    sentences = [s for s in sentences if s.strip()]

    # Count paragraphs
    paragraphs = [
        p for p in re.split(r"\n\s*\n", text.strip())
        if p.strip()
    ]

    # Count word frequency
    word_frequency = Counter(words)

    return {
        "characters": len(text),
        "words": len(words),
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "most_common_words": word_frequency.most_common(5)
    }
    
