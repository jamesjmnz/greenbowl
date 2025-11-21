for i in range(1, 5 + 1):
    print(" " * (5 - i), end="")
    for j in range(1, i * 2):
        print("*", end="")
    
    print()