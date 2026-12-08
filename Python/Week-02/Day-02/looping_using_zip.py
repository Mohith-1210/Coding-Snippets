# Same length

list1 = [8, 7, 3, 7, 9, 11, 10, 13]
list2 = [5, 4, 6, 7, 9, 12, 8, 567]

print("List 1 and List 2: ")
for a, b in zip(list1, list2):
    print(a, b)


# Different length

list1 = [8, 7, 3, 7, 9, 11, 10, 13]
list2 = [5, 4, 6, 7, 9, 12]

print("List 1 and List 2: ")
for a, b in zip(list1, list2):
    print(a, b)
