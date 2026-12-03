students = [
    {"name": "Mohith", "class": "CSE-A", "marks": 85},
    {"name": "Rahul", "class": "CSE-B", "marks": 72},
    {"name": "Anil", "class": "CSE-A", "marks": 92},
    {"name": "Kiran", "class": "CSE-B", "marks": 88},
    {"name": "Suresh", "class": "CSE-A", "marks": 78},
    {"name": "Arjun", "class": "CSE-B", "marks": 95}
]

groups = {}

for student in students:
    class_name = student["class"]
    if class_name not in groups:
        groups[class_name]=[]
    groups[class_name].append(student)

for class_name in groups:
    groups[class_name] = sorted( 
        groups[class_name],
        key = lambda student : student["marks"],
        reverse=True
        )

for class_name, students in groups.items():
    print(f"Class: {class_name}")
    for student in students:
        print(f"Name: {student['name']}, Marks: {student['marks']}")
    print()
