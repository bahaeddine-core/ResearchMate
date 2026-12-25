
from src.analyzer import analyze_text
from src.summarizer import summarize_text


MESSAGES = {
    "en": {
        "title": "ResearchMate AI",
        "menu": ["Analyze Text", "Summarize Text", "Read from File", "Exit"],
        "file": "Enter the .txt file name: ",
        "file_error": "Could not read the file.",
        "file_action": "1. Analyze  2. Summarize: ",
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
        "menu": ["تحليل النص", "تلخيص النص", "قراءة من ملف", "خروج"],
        "file": "أدخل اسم ملف ‎.txt: ",
        "file_error": "تعذرت قراءة الملف.",
        "file_action": "1. تحليل  2. تلخيص: ",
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


def show_analysis(text, messages):
    print("\n---", messages["analysis"], "---")

    for key, value in analyze_text(text).items():
        if key == "most_common_words":
            value = ", ".join(f"{word} ({count})" for word, count in value)

        print(f"{messages['labels'][key]}: {value}")


def show_summary(text, messages):
    print("\n---", messages["summary"], "---")
    print(summarize_text(text))


def read_text_file(path):
    with open(path, encoding="utf-8-sig") as file:
        return file.read()


def main():
    print("========================")
    print("     ResearchMate AI")
    print("========================")

    language = input("Language (en/ar): ").strip().lower()

    if language not in MESSAGES:
        language = "en"

    messages = MESSAGES[language]

    while True:
        print()

        for number, item in enumerate(messages["menu"], start=1):
            print(f"{number}. {item}")

        choice = input(messages["choice"]).strip()

        if choice == "1":
            show_analysis(get_multiline_text(messages["input"]), messages)

        elif choice == "2":
            show_summary(get_multiline_text(messages["input"]), messages)

        elif choice == "3":
            path = input(messages["file"]).strip()

            try:
                text = read_text_file(path)
            except (OSError, UnicodeDecodeError):
                print(messages["file_error"])
                continue

            action = input(messages["file_action"]).strip()

            if action == "1":
                show_analysis(text, messages)
            elif action == "2":
                show_summary(text, messages)
            else:
                print(messages["invalid"])

        elif choice == "4":
            print(messages["goodbye"])
            break

        else:
            print(messages["invalid"])


if __name__ == "__main__":
    m
    ain()
    
