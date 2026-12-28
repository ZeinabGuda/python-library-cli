# Library Management System

A simple Library Management System built with Python.
The project runs in the terminal and allows users to manage books through a menu-based interface.

## Screenshot
![Library Management System Screenshot](screenshot.png)
<!-- Or as a clickable link: [View Screenshot](screenshot.png) -->

## Features
- **Login System:** Password verification using SHA-256 hashing and `hmac.compare_digest` with up to 3 attempts (local/educational setup).
- **Book Management:** Add new books or extra copies and display available books.
- **Borrow Books:** Borrow books while checking their availability.
- **Return Books:** Return borrowed books and update the library records.
- **Search Books:** Case-insensitive search for books by title.
- **Book Count:** Display unique titles, total copies, and currently borrowed books.
- **Borrowed Books:** Show all currently borrowed books.

## Data Storage
The project uses a JSON file (`library_data.json`) to save book information, so data is preserved even after the program is closed.
It also includes:
- **Data Validation & Sanitization:** Validates data types and skips invalid entries (ignoring boolean values).
- **Safe Atomic Saving:** Uses `tempfile` and `os.replace` to prevent file corruption while saving.
- **Backup Handling:** Automatically creates a backup (`library_data.json.bak`) if the data file is corrupted before resetting.

## Technologies Used
- Python 3
- `json`
- `hashlib`
- `hmac`
- `os`
- `tempfile`
- `copy`

## How to Run
1. Open the project folder (`python-library-cli`).
2. Run the following command:
```bash
python library_manager.
```
## Demo Screenshot
![CLI Demo](screenshots/demo.png)