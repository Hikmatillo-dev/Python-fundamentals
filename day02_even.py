numbers = [3, 8, 12, 7, 20, 5, 6]

even_numbers = []

for number in numbers:
    if number  % 2 == 0:
        even_numbers.append(number)
print("Even numbers:", even_numbers)
print("Count:", len(even_numbers))
