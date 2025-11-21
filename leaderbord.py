scores = {"Ana": 95, "Juan": 87, "Mark": 92, "Liza": 87}

sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)

for rank, (key,value) in enumerate(sorted_scores, start=1):
    print(f"{rank}. {key:<4} - {value}")