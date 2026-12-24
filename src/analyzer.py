
import re


def analyze_text(text):
    words = text.split()
    sentences = re.split(r'[.!?؟]+', text)
    sentences = [s for s in sentences if s.strip()]

    return {
        "characters": len(text),
        "words": len(words),
        "sentences": len(sentences)
    }
  
