
def caesar_encrypt(text, shift):
    cipher = ""

    for char in text:
        if char.islower():
            base = ord("a")
            cipher += chr((ord(char) - base + shift) % 26 + base)
        elif char.isupper():
            base = ord("A")
            cipher += chr((ord(char) - base + shift) % 26 + base)
        else:
            cipher += char

    return cipher


text = input("Enter your message: ")

while True:
    try:
        shift = int(input("Enter shift value (1..25): "))
        if 1 <= shift <= 25:
            break
        print("Shift value must be between 1 and 25.")
    except ValueError:
        print("Please enter a valid integer.")

print(caesar_encrypt(text, shift))