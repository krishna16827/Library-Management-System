from utils import books

def show_books():
    if not books:
        print("No books available.\n")
        return

    print("\nLibrary Books:")
    for book in books:
        status = "Available" if book['available'] else "Issued"
        print(f"ID: {book['id']}, Title: {book['title']}, Author: {book['author']}, Status: {status}")
    print()