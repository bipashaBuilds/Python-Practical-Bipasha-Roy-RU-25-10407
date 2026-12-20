# Name: Bipasha Roy
# Roll Number: RU-25-10407
# Unit: 1
# Question Number: 1.3

students = []
number = int(input("Enter number of students: "))

for i in range(number):
    print("\nStudent", i + 1)
    roll_no = input("Enter roll number: ")
    name = input("Enter name: ")

    marks = []
    for subject in range(1, 5):
        mark = float(input("Enter marks for subject " + str(subject) + ": "))
        marks.append(mark)

    student = (roll_no, name, tuple(marks))
    students.append(student)

print("\n--- STUDENT GRADEBOOK ---")
results = []

for student in students:
    roll_no, name, marks = student
    total = sum(marks)
    percentage = total / 4

    if percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    results.append((name, percentage, total, grade))
    print(roll_no, name, "Total:", total, "Percentage:", round(percentage, 2), "Grade:", grade)

topper = max(results, key=lambda item: item[1])
lowest = min(results, key=lambda item: item[1])

print("\nClass topper:", topper[0], "-", round(topper[1], 2), "%")
print("Lowest scorer:", lowest[0], "-", round(lowest[1], 2), "%")

print("\nSubject-wise averages:")
for subject_index in range(4):
    total_marks = 0
    for student in students:
        total_marks += student[2][subject_index]
    print("Subject", subject_index + 1, ":", round(total_marks / number, 2))

passed_all = 0
for student in students:
    if all(mark >= 40 for mark in student[2]):
        passed_all += 1

print("Students passing all subjects:", passed_all)

ranked_students = tuple(
    item[0] for item in sorted(results, key=lambda item: item[1], reverse=True)
)
print("Ranked student names:", ranked_students)
