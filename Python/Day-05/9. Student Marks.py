marks = {"Mohith": 85, "Rahul": 75, "Anil": 90}

students = 0
marks_sum = 0

for value in marks.values():
    students += 1
    marks_sum += value

average = marks_sum / students
print("Expected average :", f"{average:.2f}")
