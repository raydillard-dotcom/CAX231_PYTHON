
text = input("Enter text: ")
cleaned = text.replace(" ", "").lower()

is_palindrome = len(cleaned) > 0
left = 0
right = len(cleaned) - 1

while is_palindrome and left < right:
    if cleaned[left] != cleaned[right]:
        is_palindrome = False
    left += 1
    right -= 1

if is_palindrome:
    print("It's a palindrome")
else:
    print("It's not a palindrome")