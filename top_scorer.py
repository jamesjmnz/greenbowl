grades = {"Ana": 90, "Juan": 85, "Mark": 92, "Liza": 87}

sorted_grades = max(grades.items(), key=lambda x: x[1])

print(sorted_grades)