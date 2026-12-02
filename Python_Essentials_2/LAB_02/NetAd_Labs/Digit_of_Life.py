
def digit_of_life(birthday: str) -> int:
    total = sum(int(ch) for ch in birthday)
    while total > 9:
        total = sum(int(digit) for digit in str(total))
    return total

birthday = input("Enter your birthday (YYYYMMDD, YYYYDDMM, or MMDDYYYY): ").strip()

if not birthday or not birthday.isdigit():
    print("Invalid input. Please enter numeric digits only.")
else:
    print(digit_of_life(birthday))