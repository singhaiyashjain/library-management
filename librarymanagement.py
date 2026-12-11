books = []

# Display all books
def display_books():
    print("\n========== ALL BOOKS ==========")

    if len(books) == 0:
        print("No books available in the library.")

    else:
        for book in books:
            print("\nBook ID:", book["id"])
            print("Book Name:", book["name"])
            print("Author:", book["author"])
            print("Status:", book["status"])
            print("==============================")


# Add a new book
def add_book():
    print("\n========== ADD NEW BOOK ==========")

    book_id = int(input("Enter Book ID: "))

    for book in books:
        if book["id"] == book_id:
            print("Book ID already exists!")
            return

    book_name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")

    new_book = {
        "id": book_id,
        "name": book_name,
        "author": author,
        "status": "Available"
    }

    books.append(new_book)

    print("\nBook added successfully!")


# Search for a book
def search_book():
    print("\n========== SEARCH BOOK ==========")

    search_name = input("Enter Book Name: ")

    found = False

    for book in books:
        if book["name"].lower() == search_name.lower():
            print("\nBook Found")
            print("Book ID:", book["id"])
            print("Book Name:", book["name"])
            print("Author:", book["author"])
            print("Status:", book["status"])

            found = True
            break

    if found == False:
        print("Book not found!")


# Issue a book
def issue_book():
    print("\n========== ISSUE BOOK ==========")

    book_id = int(input("Enter Book ID: "))

    found = False

    for book in books:
        if book["id"] == book_id:

            if book["status"] == "Available":
                book["status"] = "Issued"

                print("Book issued successfully!")
                print("Book Name:", book["name"])

            else:
                print("Book is already issued!")

            found = True
            break

    if found == False:
        print("Book ID not found!")


# Return a book
def return_book():
    print("\n========== RETURN BOOK ==========")

    book_id = int(input("Enter Book ID: "))

    found = False

    for book in books:
        if book["id"] == book_id:

            if book["status"] == "Issued":
                book["status"] = "Available"

                print("Book returned successfully!")

            else:
                print("This book is already available!")

            found = True
            break

    if found == False:
        print("Book ID not found!")


# Main program
def main():
    while True:

        print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
        print("1. Add Book")
        print("2. Display All Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Exit")

        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            add_book()

        elif choice == 2:
            display_books()

        elif choice == 3:
            search_book()

        elif choice == 4:
            issue_book()

        elif choice == 5:
            return_book()

        elif choice == 6:
            print("\nThank you for using Library Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
    