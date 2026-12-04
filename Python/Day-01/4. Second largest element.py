numbers = [9, 9, 8, 7, 6, 5, 4, 3, 2, 1]
numbers.sort(reverse=True)
for num in numbers:
    if num < numbers[0]:
        print(num)
        break
else:
    print("No second largest element found.")
