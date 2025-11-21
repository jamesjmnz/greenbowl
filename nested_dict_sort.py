students = {
    "Ana": {"math": 90, "science": 85},
    "Juan": {"math": 88, "science": 92},
    "Mark": {"math": 95, "science": 80}
}



sorted_students = sorted(students.items(), key=lambda x: x[1]["science"], reverse=True)

for key, value in sorted_students:
    print(f"{key} - {value["science"]}")
