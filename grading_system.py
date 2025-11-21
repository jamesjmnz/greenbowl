print("Welcome to the Student Grading System !")
count_students = int(input("How many students? "))

students = {}



for i in range(1, count_students + 1):
    name = input("Enter student name: ")
    all_grades = []
    grade_count = int(input(f"How many grades for {name}?: "))

    for i in range(1, grade_count + 1):
        grade = int(input(f"Enter grade {i}: "))
        all_grades.append(grade)

    average = sum(all_grades) / len(all_grades)
    students[name] = {
        "grades": all_grades,
        "average": average
    }

print(students)

