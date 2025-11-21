import random
choices = ["Bato", "Papel", "Gunting"]
score = 3

while True:
    move = int(input("Your move (1.Bato, 2.Papel, 3.Gunting)"))
    pc_move = choices[move-1]
    print(f"PC's move: {pc_move}")
    computer = random.choice(choices)
    print(f"Computer's move: {computer}")

    if pc_move == "Bato" and computer == "Papel" or pc_move == "Papel" and computer == "Gunting" or pc_move == "Gunting" and computer == "Bato":
        print("You lose")
        score -= 1
    else:
        print("You win")
        score += 1

    if score == 0:
        break
