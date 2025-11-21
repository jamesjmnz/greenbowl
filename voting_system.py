candidates = {"Alice": 0, "Bob": 0, "Charlie": 0}


foreach_candidate = ""
candidates_length = 0

for key in candidates.keys():
    foreach_candidate += key + " "
    candidates_length += 1


print("Welcome to the voting system!")
print(f"{candidates_length} Candidates: {foreach_candidate.strip()}")
voters = int(input("How many voters? "))

for i in range(1, voters + 1):
    while True:
        vote_candidate = input(f"Voter {i}, enter your vote: ")

        if vote_candidate.capitalize() in candidates:
            candidates[vote_candidate.capitalize()] += 1
            break
        else:
            print("Name not in the list of candidates")
            continue

print("Voting results: ")

for key, value in candidates.items():
    print(f"{key} with {value} votes")

winner = max(candidates, key=candidates.get)

print(winner)


