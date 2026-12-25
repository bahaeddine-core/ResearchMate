import re
from collections import Counter


def analyze_text(text):
    """
    Analyze Arabic and English text.

    Returns:
        - Character count
        - Word count
        - Unique word count
        - Sentence count
        - Paragraph count
        - Most common words
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    # Normalize text and remove Arabic diacritics
    clean_text = re.sub(
        r"[\u064B-\u065F\u0670\u0640]",
        "",
        text.lower()
    )

    # Extract Arabic and English words
    words = re.findall(r"\w+", clean_text)

    # Count sentences
    sentences = re.split(r"[.!?؟]+", text)
    sentences = [
        sentence for sentence in sentences
        if sentence.strip()
    ]

    # Count paragraphs
    paragraphs = [
        paragraph
        for paragraph in re.split(r"\n\s*\n", text.strip())
        if paragraph.strip()
    ]

    # Count word frequency
    word_frequency = Counter(words)

    # Count unique words
    unique_words = len(set(words))

    # Return analysis results
    return {
        "characters": len(text),
        "words": len(words),
        "unique_words": unique_words,
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "most_common_words": word_frequency.most_common(5)
    }
