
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
    
