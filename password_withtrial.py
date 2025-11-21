password = "james"
chance = 3

while chance > 0:
    input_pass = input("Enter password: ")
    if input_pass != password:
        chance -=1
        print(f"You failed. You still have {chance} tries left.")
    else:
        print("Successfully logged in.")
