import copy

print("shallow copy")
a = [[1, 2], [3, 4]]
b = copy.copy(a)

print(f"a: {a}")
print(f"b: {b}")

b[0].append(5)
print(f"a: {a}")
print(f"b: {b}")

print("deep copy")
c = copy.deepcopy(a)
print(f"c: {c}")

c[0].append(6)
print(f"c: {c}")
print(f"a: {a}")
