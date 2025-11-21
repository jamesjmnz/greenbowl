balance = 5000

def view(balance):
    print(balance)

def add_balance(balance):
    add = int(input("How many amount do you want to add on your balance?: "))
    balance += add
    print(f"{add} successfully added to your balance.")
    return balance

def withdraw(balance):
    while True:
        withdraw = int(input("How many amount would you want to withdraw on your balance?: "))
    
        if withdraw > balance:
         print(f"Insufficient balance.")
         continue

        else:
            balance -= withdraw
            print(f"{balance} successfully withdrawed on your account")
            return balance
            
        

while True:
    choose = (input("Choose a number: " \
    "1. View Balance\n" \
    "2. Add Balance\n" \
    "3. Withdraw Balance\n"
    "Enter q to quit\n" ))

    if choose == "1":
        view(balance)
    elif choose == "2":
        balance = add_balance(balance)
    elif choose == "3":
       balance =  withdraw(balance)
    elif choose.lower() == "q":
        break
    



