def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    else:
        return "D"

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\n--- Enter details of Student {i+1} ---")
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    marks = []
    for j in range(5):
        m = int(input(f"Enter marks of subject {j+1}: "))
        marks.append(m)

    total = sum(marks)
    percentage = total / 5
    grade = calculate_grade(percentage)

    students.append([name, roll, marks, total, percentage, grade])

print("\n===== STUDENT RESULTS =====")
for s in students:
    print("\nName:", s[0])
    print("Roll Number:", s[1])
    print("Marks:", s[2])
    print("Total:", s[3])
    print("Percentage:", round(s[4], 2))
    print("Grade:", s[5])
