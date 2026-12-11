# Library Management System

A command-line library management system in Python. You can add books, view all books, search by name, and issue or return books.

## Features

- Add a book (ID, name, author)
- Display all books
- Search a book by name
- Issue a book
- Return a book

## How to run

```bash
git clone https://github.com/singhaiyashjain/library-management.git
cd library-management
python library_management.py
```

Requires Python 3. No external libraries are used.

## Menu

```
========== LIBRARY MANAGEMENT SYSTEM ==========
1. Add Book
2. Display All Books
3. Search Book
4. Issue Book
5. Return Book
6. Exit
```

## How it works

Books are stored in a list, and each book is a dictionary:

```python
{"id": 101, "name": "Wings of Fire", "author": "APJ Abdul Kalam", "status": "Available"}
```

- `add_book()` adds a new book. Book IDs must be unique.
- `display_books()` prints all books.
- `search_book()` finds a book by name. The search ignores case.
- `issue_book()` sets the status to Issued.
- `return_book()` sets the status back to Available.
- `main()` runs the menu loop.

## Limitations

- Data is not saved. All books are lost when the program closes.
- Entering a non-number for the ID or menu choice crashes the program.

## Planned

- Save data to a file
- Delete a book
- Search by author
