student_marks = {}

for i in range(5):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    student_marks[name] = marks

topper = max(student_marks, key=student_marks.get)
top_marks = student_marks[topper]

total = sum(student_marks.values())
average = total / len(student_marks)

def assign_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

print("\n----- Student Report -----")

for student, marks in student_marks.items():
    grade = assign_grade(marks)
    print(f"{student} : {marks} marks, Grade: {grade}")

print("\nTopper:", topper, "with", top_marks, "marks")
print("Class Average:", average)

