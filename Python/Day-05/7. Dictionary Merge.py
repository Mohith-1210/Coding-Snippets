a = {"name": "Mohith", "age": 19}
b = {"city": "Nellore", "course": "CSE"}

merged_dict = {}

for key, val in a.items():
    merged_dict[key] = val

for key, val in b.items():
    merged_dict[key] = val

print("Merged dictionary:", merged_dict)

"""
Another approach:

merged_dict = a|b
or
merged_dict = {**a, **b}

"""
