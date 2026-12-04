numbers = [12, 5, 28, 3, 19]

maximum = numbers[0]
minimum = numbers[0]

for i in range(1, len(numbers)):
    if numbers[i] > maximum:
        maximum = numbers[i]
    elif numbers[i] < minimum:
        minimum = numbers[i]

print("Maximum number:", maximum)
print("Minimum number:", minimum)
