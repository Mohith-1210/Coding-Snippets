import copy

a = [1, 2, 3]
b = copy.copy(a)

b.append(5)
print(a)
print(b)

c = a.copy()
print(c)

c.append(5)
print(c)
