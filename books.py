books = {"Python 101": "Available", "Data Science": "Available"}
print("Welcome to the Library System!")
print("Current books: ")
print(books)

while True:
    choice = int(input("1. View Books\n" \
    "2. Borrow Book\n" \
    "3. Return Book\n" \
    "4. Exit\n"))

    if choice == 1:
        print(books)
    elif choice == 2:
        book_name = input("Enter name of the book: ")
        if book_name in books:
            books[book_name] = "Borrowed"
            print("Borrowed successfully.")
        else:
            print(f"{book_name} is not in the list of books")
    elif choice == 3:
        book_name = input("Enter name of the book: ")
        if book_name in books:
            if books[book_name] == "Available":
                print(f"{book_name} is still available.")
            else:
                books[book_name] = "Available"
                print("Returned succesfully.")
        else:
            print(f"{book_name} is not in the list of books")
    elif choice == 4:
        print("Thank you")
        break
