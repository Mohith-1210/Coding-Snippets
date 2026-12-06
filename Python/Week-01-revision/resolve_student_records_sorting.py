students = [
    {"name": "Mohith", "class": "CSE-A", "marks": 85},
    {"name": "Rahul", "class": "CSE-B", "marks": 72},
    {"name": "Anil", "class": "CSE-A", "marks": 92},
    {"name": "Kiran", "class": "CSE-B", "marks": 88},
    {"name": "Suresh", "class": "CSE-A", "marks": 78},
    {"name": "Arjun", "class": "CSE-B", "marks": 95},
]

groups = {}

for student in students:
    section = student["class"]
    if section not in groups:
        groups[section] = []
    groups[section].append(student)

for section, students in groups.items():
    groups[section] = sorted(
        groups[section], key=lambda student: student["marks"], reverse=True
    )

for section, students in groups.items():
    print(f"Class: {section}")
    for student in students:
        print(f"Name: {student['name']}, Marks: {student['marks']}")
    print()
