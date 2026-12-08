names = ["Mohith", "Kousic", "Rahul"]
marks = [85, 92, 78]

print("Student Marks Report")
for student, mark in zip(names, marks):
    print(f"{student}: {mark}")
