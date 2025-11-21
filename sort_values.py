ages = {"Pedro": 21, "Maria": 19, "Jose": 25}


sorted_ages = sorted(ages.items(), key=lambda x: x[1], reverse=True)

for key, value in sorted_ages:
    print(f"{key} - {value}")