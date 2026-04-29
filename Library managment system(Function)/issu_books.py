from utils import books, issued_books, find_book, authenticate

def issue_book():
    if not authenticate():
        return

    book_id = input("Enter Book ID to issue: ")
    book = find_book(book_id)

    if book and book['available']:
        user = input("Enter User Name: ")
        book['available'] = False
        issued_books[book_id] = user
        print("Book issued successfully!\n")
    else:
        print("Book not available or invalid ID.\n")


