
import copy
import hashlib
import hmac
import json
import os
import tempfile

DATA_FILE = "library_data.json"
MAX_ATTEMPTS = 3

# Educational password hash for "1234"
PASSWORD_HASH = (
    "03ac674216f3e15c761ee1a5e255f067"
    "953623c8b388b4459e13f978d7c846f4"
)

DEFAULT_BOOKS = {
    "python": {"total": 2, "borrowed": 0},
    "java": {"total": 1, "borrowed": 0},
    "html": {"total": 3, "borrowed": 0}
}


def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def sanitize_library_data(raw_data):
    """Validate and clean library data."""
    if not isinstance(raw_data, dict):
        return None

    cleaned = {}

    for title, info in raw_data.items():
        if not isinstance(title, str) or not title.strip():
            continue

        if not isinstance(info, dict):
            continue

        total = info.get("total")
        borrowed = info.get("borrowed")

        if not isinstance(total, int) or isinstance(total, bool):
            continue

        if not isinstance(borrowed, int) or isinstance(borrowed, bool):
            continue

        if total < 1 or borrowed < 0 or borrowed > total:
            continue

        cleaned[title.strip()] = {
            "total": total,
            "borrowed": borrowed
        }

    return cleaned


def save_data(library):
    """Save data safely using a temporary file."""
    directory = os.path.dirname(os.path.abspath(DATA_FILE))

    fd, temp_path = tempfile.mkstemp(
        dir=directory,
        prefix="library_",
        suffix=".tmp"
    )

    try:
        with os.fdopen(fd, "w", encoding="utf-8") as file:
            json.dump(
                library,
                file,
                indent=4,
                ensure_ascii=False
            )
            file.flush()
            os.fsync(file.fileno())

        os.replace(temp_path, DATA_FILE)

    except Exception:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise


def backup_corrupt_file():
    """Keep a backup before resetting corrupted data."""
    if os.path.exists(DATA_FILE):
        backup_path = DATA_FILE + ".bak"

        if os.path.exists(backup_path):
            print("Warning: Backup file already exists.")
            return

        os.replace(DATA_FILE, backup_path)


def load_data():
    default_copy = copy.deepcopy(DEFAULT_BOOKS)

    if not os.path.exists(DATA_FILE):
        save_data(default_copy)
        return default_copy

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            raw_data = json.load(file)

    except (json.JSONDecodeError, OSError):
        print("Warning: Data file is corrupted or unreadable.")

        backup_corrupt_file()
        save_data(default_copy)
        return default_copy

    cleaned_data = sanitize_library_data(raw_data)

    if cleaned_data is None:
        print("Warning: Invalid data structure.")
        backup_corrupt_file()
        save_data(default_copy)
        return default_copy

    if cleaned_data != raw_data:
        print("Warning: Invalid entries were found and skipped.")
        save_data(cleaned_data)

    return cleaned_data


def find_book_key(library, name):
    for key in library:
        if key.lower() == name.lower():
            return key
    return None


def login():
    attempts = 0

    while attempts < MAX_ATTEMPTS:
        user_password = input("Enter password: ").strip()
        attempts += 1

        entered_hash = hash_password(user_password)

        if hmac.compare_digest(entered_hash, PASSWORD_HASH):
            print("Password is correct.")
            return True

        print("Wrong password.")

        if attempts == MAX_ATTEMPTS:
            print("Account locked.")
        else:
            print("Try again.")

    return False


def show_books(library):
    print("\nAvailable Books:")
    available_found = False

    for title, info in library.items():
        available = info["total"] - info["borrowed"]

        if available > 0:
            print(
                f"- {title} "
                f"(Available: {available} / Total: {info['total']})"
            )
            available_found = True

    if not available_found:
        print("No available books right now.")


def borrow_book(library):
    show_books(library)

    choose_book = input("Choose a book to borrow: ").strip()

    if not choose_book:
        print("Book name cannot be empty.")
        return

    key = find_book_key(library, choose_book)

    if key is None:
        print("Book not found.")
        return

    available = library[key]["total"] - library[key]["borrowed"]

    if available <= 0:
        print(f"All copies of '{key}' are currently borrowed.")
        return

    library[key]["borrowed"] += 1
    save_data(library)

    print(
        f"Borrowed '{key}' successfully. "
        f"Remaining copies: {available - 1}"
    )


def return_book(library):
    name_book = input("Enter book name to return: ").strip()

    if not name_book:
        print("Book name cannot be empty.")
        return

    key = find_book_key(library, name_book)

    if key is None:
        print("Book not found.")
        return

    if library[key]["borrowed"] == 0:
        print(f"No borrowed copies of '{key}' to return.")
        return

    library[key]["borrowed"] -= 1
    save_data(library)

    print(f"Returned '{key}' successfully.")


def add_book(library):
    new_book = input("Enter book name: ").strip()

    if not new_book:
        print("Book name cannot be empty.")
        return

    try:
        copies = int(input("How many copies to add? ").strip())

        if copies <= 0:
            print("Number of copies must be at least 1.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    key = find_book_key(library, new_book)

    if key is not None:
        library[key]["total"] += copies

        print(
            f"Added {copies} more copies to '{key}'. "
            f"Total is now {library[key]['total']}."
        )

    else:
        library[new_book] = {
            "total": copies,
            "borrowed": 0
        }

        print(f"Added '{new_book}' with {copies} copies.")

    save_data(library)


def show_count(library):
    total_titles = len(library)
    total_copies = sum(info["total"] for info in library.values())
    total_borrowed = sum(info["borrowed"] for info in library.values())
    print(f"\nUnique titles: {total_titles}")
    print(f"Total copies: {total_copies}")
    print(f"Currently borrowed: {total_borrowed}")


def show_borrowed_books(library):
    print("\nBorrowed Books:")
    found = False

    for title, info in library.items():
        if info["borrowed"] > 0:
            print(
                f"- {title} "
                f"(Borrowed: {info['borrowed']} / Total: {info['total']})"
            )
            found = True

    if not found:
        print("No borrowed books.")


def search_book(library):
    name = input("Enter book name to search: ").strip()

    if not name:
        print("Book name cannot be empty.")
        return

    key = find_book_key(library, name)

    if key is None:
        print("Book not found.")
        return

    info = library[key]
    available = info["total"] - info["borrowed"]

    print(
        f"'{key}' -> Available: {available}, "
        f"Borrowed: {info['borrowed']}, "
        f"Total: {info['total']}"
    )


def show_menu():
    print("\n--- Library Menu ---")
    print("1 - Show available books")
    print("2 - Borrow a book")
    print("3 - Return a book")
    print("4 - Add book / copies")
    print("5 - Count books")
    print("6 - Show borrowed books")
    print("7 - Search book")
    print("8 - Exit")


def main():
    if not login():
        print("Exiting the program.")
        return

    library = load_data()

    print("\nWelcome to the Library!")

    while True:
        show_menu()

        try:
            choice = int(input("Choose an option: ").strip())

        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 1:
            show_books(library)

        elif choice == 2:
            borrow_book(library)

        elif choice == 3:
            return_book(library)

        elif choice == 4:
            add_book(library)

        elif choice == 5:
            show_count(library)

        elif choice == 6:
            show_borrowed_books(library)

        elif choice == 7:
            search_book(library)

        elif choice == 8:
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
