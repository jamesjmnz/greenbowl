grades = {"Ana": 90, "Sandy": 92, "Juan": 85, "Mark": 92}

sorted_grades = sorted(grades.items(), key=lambda x: x[0])

for key,value in sorted_grades:
    print(f"{key} - {value}")

