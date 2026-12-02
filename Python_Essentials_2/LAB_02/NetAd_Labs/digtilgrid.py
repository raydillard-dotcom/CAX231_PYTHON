
digits = [
    ["###", "# #", "# #", "# #", "###"],  # 0
    ["  #", "  #", "  #", "  #", "  #"],  # 1
    ["###", "  #", "###", "#  ", "###"],  # 2
    ["###", "  #", "###", "  #", "###"],  # 3
    ["# #", "# #", "###", "  #", "  #"],  # 4
    ["###", "#  ", "###", "  #", "###"],  # 5
    ["###", "#  ", "###", "# #", "###"],  # 6
    ["###", "  #", "  #", "  #", "  #"],  # 7
    ["###", "# #", "###", "# #", "###"],  # 8
    ["###", "# #", "###", "  #", "###"],  # 9
]

def print_led_number(num_str):
    lines = [""] * 5
    for ch in num_str:
        digit = int(ch)
        for row in range(5):
            lines[row] += digits[digit][row] + " "

    for line in lines:
        print(line)

number = input("Enter a non-negative integer: ").strip()
if number.isdigit():
    print_led_number(number)
else:
    print("Please enter a valid non-negative integer.")
