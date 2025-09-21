a = int(input("Введіть число №1: "))
b = int(input("Введіть число №2: "))
c = int(input("Введіть число №3: "))

numbers = [a, b, c]

sorted_numbers = sorted(numbers)

print(*sorted_numbers)