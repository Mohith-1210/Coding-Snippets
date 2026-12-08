# Ascending Order
numbers = [5, 2, 9, 1, 5, 6]
sorted_numbers = sorted(numbers)

print("Original List: ", numbers)
print("Sorted List in Ascending Order: ", sorted_numbers)

# Descending Order
print("Sorted List in Descending Order: ", end=" ")
for number in reversed(sorted_numbers):
    print(number, end=" ")
print()
