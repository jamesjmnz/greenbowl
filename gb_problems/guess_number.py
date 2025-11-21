import random

number = random.randint(1,100)
attempts = 0

while True:
    guess = int(input("Guess the number from 1-100: "))

    if guess > number:
        print("Too high")
        attempts += 1
    elif guess < number:
        print("Too low")
        attempts += 1
    elif guess == number:
        attempts += 1
        print(f"Congratulations! You guessed the number with {attempts} attempts")
        break