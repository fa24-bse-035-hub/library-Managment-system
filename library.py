# Library Management System

books = []

def add_book():
    book = input("Enter book name: ")
    books.append(book)
    print("Book added successfully!")

def view_books():
    if len(books) == 0:
        print("No books available.")
    else:
        print("\nAvailable Books:")
        for i in range(len(books)):
            print(i + 1, books[i])

def search_book():
    name = input("Enter book name to search: ")

    if name in books:
        print("Book found!")
    else:
        print("Book not found.")

def remove_book():
    name = input("Enter book name to remove: ")

    if name in books:
        books.remove(name)
        print("Book removed successfully!")
    else:
        print("Book not found.")

while True:

    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Remove Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        remove_book()

    elif choice == "5":
        print("Program closed.")
        break

    else:
        print("Invalid choice!")