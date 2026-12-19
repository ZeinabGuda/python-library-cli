# Library Management System

A simple Library Management System built with Python.
The project runs in the terminal and allows users to manage books through a menu-based interface.

## Features
- Login System: Password verification using SHA-256 hashing with up to 3 attempts (local/educational setup).
- Book Management: Add new books and display available books.
- Borrow Books: Borrow books while checking their availability.
- Return Books: Return borrowed books and update the library records.
- Search Books: Search for books by title.
- Book Count: Display the total number of books.
- Borrowed Books: Show all currently borrowed books.

## Data Storage
The project uses a JSON file (`library_data.json`) to save book information, so data is preserved even after the program is closed.
It also includes basic data validation and error handling to deal with missing or incorrect data.

## Technologies Used
- Python 3
- JSON
- hashlib
- os
- copy

## How to Run
1. Open the project folder (`python-library-cli`).
2. Run the following command:
```bash
python library_manager.py
```
## Demo Screenshot
![CLI Demo](screenshots/demo.png)