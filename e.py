students = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]
grade = ["B", "A", "C"]

for student, score, grade in zip(students, scores, grade):
    print(student, "-", score, "=>", grade)
