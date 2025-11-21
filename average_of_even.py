numbers = [36, 19, 10, 27, 1, 6]
even_count = 0
even_numbers = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
        even_numbers += num



average = even_numbers / even_count

print(f"{average:.2f}")



