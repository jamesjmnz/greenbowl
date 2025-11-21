
students = []



while True:
    choice = int(input("1. Add Student\n2.Get Student\n3.Exit\n"))


    if choice == 1:
        name = input("Enter the name of the student: ")
        section = int(input("Enter the section of the student. "))
        student = {name: section}
        students.append(student)
    elif choice == 2:
        number = int(input("What number in the list of students?: "))
        print(students[number - 1])

    elif choice == 3:
        print("Thank you!")
        break
