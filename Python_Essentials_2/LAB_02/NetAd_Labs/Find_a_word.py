
def is_word_hidden(word: str, haystack: str) -> bool:
    word = word.strip().lower()
    haystack = haystack.strip().lower()

    if not word:
        return True

    start_pos = 0
    for ch in word:
        idx = haystack.find(ch, start_pos)
        if idx == -1:
            return False
        start_pos = idx + 1

    return True


word = input("Enter the word to find: ")
haystack = input("Enter the combination of characters: ")

print("Yes" if is_word_hidden(word, haystack) else "No")