
students = {"James": "123", "Emman": "456"}


username = input("Enter username: ")
password = input("Enter password: ")

if username in students.keys():

    if password == students[username]:
        print("You are successfully logged in.")
    else:
        print("Wrong password")
else:
    print("Username not exists")