numbers = [1, 2, 3, 4, 5, 6]

even = 0
odd = 0

for i in range(len(numbers)):
    if numbers[i] % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even numbers count:", even)
print("Odd numbers count:", odd)
