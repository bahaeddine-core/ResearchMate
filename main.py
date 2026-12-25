
from src.analyzer import analyze_text
from src.summarizer import summarize_text


MESSAGES = {
    "en": {
        "title": "ResearchMate AI",
        "menu": ["Analyze Text", "Summarize Text", "Exit"],
        "choice": "Choose an option: ",
        "invalid": "Invalid choice. Try again.",
        "input": "Enter your text. Type END on a new line to finish:",
        "summary": "Summary",
        "analysis": "Analysis Results",
        "goodbye": "Thank you for using ResearchMate!",
        "labels": {
            "characters": "Characters",
            "words": "Words",
            "sentences": "Sentences",
            "paragraphs": "Paragraphs",
            "most_common_words": "Most common words"
        }
    },
    "ar": {
        "title": "مساعد البحث الذكي",
        "menu": ["تحليل النص", "تلخيص النص", "خروج"],
        "choice": "اختر عملية: ",
        "invalid": "اختيار غير صحيح.",
        "input": "أدخل النص. اكتب END في سطر جديد للإنهاء:",
        "summary": "الملخص",
        "analysis": "نتائج التحليل",
        "goodbye": "شكراً لاستخدام ResearchMate!",
        "labels": {
            "characters": "عدد الحروف",
            "words": "عدد الكلمات",
            "sentences": "عدد الجمل",
            "paragraphs": "عدد الفقرات",
            "most_common_words": "الكلمات الأكثر تكراراً"
        }
    }
}


def get_multiline_text(prompt):
    print(prompt)
    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    return "\n".join(lines)


def main():
    print("========================")
    print("     ResearchMate AI")
    print("========================")

    language = input("Language (en/ar): ").strip().lower()

    if language not in MESSAGES:
        language = "en"

    messages = MESSAGES[language]

    while True:
        print("\n1.", messages["menu"][0])
        print("2.", messages["menu"][1])
        print("3.", messages["menu"][2])

        choice = input(messages["choice"]).strip()

        if choice == "1":
            text = get_multiline_text(messages["input"])

            try:
                result = analyze_text(text)
                print("\n---", messages["analysis"], "---")

                for key, value in result.items():
                    if key == "most_common_words":
                        value = ", ".join(
                            f"{word} ({count})" for word, count in value
                        )

                    print(f"{messages['labels'][key]}: {value}")

            except (TypeError, ValueError) as error:
                print(error)

        elif choice == "2":
            text = get_multiline_text(messages["input"])

            try:
                print("\n---", messages["summary"], "---")
                print(summarize_text(text))

            except (TypeError, ValueError) as error:
                print(error)

        elif choice == "3":
            print(messages["goodbye"])
            break

        else:
            print(messages["invalid"])


if __name__ == "__main__":
    main()

