
def are_anagrams(first_text, second_text):
    first_cleaned = first_text.replace(" ", "").lower()
    second_cleaned = second_text.replace(" ", "").lower()

    if not first_cleaned or not second_cleaned:
        return False

    return sorted(first_cleaned) == sorted(second_cleaned)

text_1 = input("Enter first text: ")
text_2 = input("Enter second text: ")

if are_anagrams(text_1, text_2):
    print("Anagrams")
else:
    print("Not anagrams")