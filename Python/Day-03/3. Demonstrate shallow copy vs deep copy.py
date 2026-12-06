import copy

print("Shallow Copy")

a = [[1, 2], [3, 4]]
b = copy.copy(a)

print(f"a: {a}")

b.append([5, 6])
print(f"b: {b}")

b[0].append(7)

print(f"a: {a}")
print(f"b: {b}")

print("Deep Copy")

c = copy.deepcopy(a)

print(f"c: {c}")

c.append([8, 9])
print(f"c: {c}")

c[0].append(10)
print(f"c: {c}")
print(f"a: {a}")
