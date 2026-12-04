a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

print("Common elements in both lists are:", end=" ")
for el in a:
    if el in b:
        print(el, end=" ")
