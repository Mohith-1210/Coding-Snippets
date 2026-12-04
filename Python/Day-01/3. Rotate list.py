list = [1, 2, 3, 4, 5]
k = 8
list.reverse()
k %= len(list)
list[:k] = list[:k][::-1]
list[k:] = list[k:][::-1]
print(list)
