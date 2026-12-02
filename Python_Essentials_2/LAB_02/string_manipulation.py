
def main() -> None:
    sentence = input("Enter a sentence: ")

    uppercase_sentence = sentence.upper()
    reversed_sentence = sentence[::-1]
    vowels = {"a", "e", "i", "o", "u"}
    vowel_count = sum(1 for char in sentence.lower() if char in vowels)
    hyphenated_sentence = sentence.replace(" ", "-")

    print(f"Uppercase: {uppercase_sentence}")
    print(f"Reversed: {reversed_sentence}")
    print(f"Vowel Count: {vowel_count}")
    print(f"Hyphenated: {hyphenated_sentence}")


if __name__ == "__main__":
    main()