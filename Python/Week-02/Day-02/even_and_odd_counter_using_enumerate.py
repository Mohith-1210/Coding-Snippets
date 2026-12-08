list = [5, 4, 6, 7, 9, 11, 10, 13]

even = []
odd = []

for index, value in enumerate(list):
    if value % 2 == 0:
        even.append(index)
    else:
        odd.append(index)

print("Even Indexes: ", even)
print("Odd Indexes: ", odd)

print("Even Count: ", len(even))
print("Odd Count: ", len(odd))
