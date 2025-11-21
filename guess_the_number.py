import random

choose = random.randint(1,20)


while True:
    n = int(input("Guess the number: "))

    if n < choose:
        print("Add More")
    elif n > choose:
        print("Less")
    elif n == choose:
        print("You guessed it.")
        break
