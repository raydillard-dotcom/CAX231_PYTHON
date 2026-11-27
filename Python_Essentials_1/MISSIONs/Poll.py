
for number in range(5, 101, 5):
    print(number)

numbers = list(range(0, 101))

multiples_of_5 = []

for num in numbers:
    if num % 5 == 0:
        multiples_of_5.append(num)

print(multiples_of_5)

x = 2 ** 3 * 2 / 2
print(x)