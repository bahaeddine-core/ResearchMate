
from src.analyzer import analyze_text


def main():
    print("========================")
    print("     ResearchMate AI")
    print("========================")

    text = input("\nEnter your text: ")

    result = analyze_text(text)

    print("\n--- Analysis Results ---")
    print(f"Characters: {result['characters']}")
    print(f"Words: {result['words']}")
    print(f"Sentences: {result['sentences']}")


if __name__ == "__main__":
    main()
    
from src.analyzer import analyze_text
from src.summarizer import summarize_text


def main():
    print("========================")
    print("     ResearchMate AI")
    print("========================")

    while True:
        print("\n1. Analyze Text")
        print("2. Summarize Text")
        print("3. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            text = input("\nEnter your text: ")
            result = analyze_text(text)

            print("\n--- Analysis Results ---")
            for key, value in result.items():
                print(f"{key}: {value}")

        elif choice == "2":
            text = input("\nEnter your text: ")
            summary = summarize_text(text)

            print("\n--- Summary ---")
            print(summary)

        elif choice == "3":
            print("Thank you for using ResearchMate!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
    
