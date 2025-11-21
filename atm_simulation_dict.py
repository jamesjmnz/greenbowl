users = {
    "juan123": {
        "name": "Juan Dela Cruz",
        "password": "juan1234",
        "balance": 5000
    }
}


username = input("Enter username: ")
input_password = input("Enter password: ")

if username in users:

    if input_password == users[username]["password"]:
        user_balance = users[username]["balance"]
        print("You are successfully logged in.")

        while True:
            choose = int(input("Choose a number:" \
            "1.View Balance" \
            "2.Deposit Balance" \
            "3.Withdraw Balance" \
            "4. Exit" ))

            if choose == 1:
                print(user_balance)
            elif choose == 2:

                add = int(input("Enter amount to deposit: "))
                user_balance += add
                print("Successfully deposited.")
            elif choose == 3:
                while True:

                    withdraw = int(input("Enter amount to withdraw: "))
                    if withdraw > user_balance:
                        print("Insufficient amount.")
                        continue
                    else:
                        user_balance -= withdraw
                        print("Successfully withdrawed")
                        break
            elif choose == 4:
                print("Thank you.")
                break
    

    else:
        print("Password do not match.")


else:
    print("Username do not exists.")
