
text = input("Enter text: ")
cleaned = "".join(text.split()).lower()

if cleaned and cleaned == cleaned[::-1]:
    print("It's a palindrome")
else:
    print("It's not a palindrome")