from utils import books, issued_books, find_book, authenticate

def return_book():
    if not authenticate():
        return
    book_id = input("Enter Book ID to return: ")
    book = find_book(book_id)


    if book and not book['available']:
        book['available'] = True
        issued_books.pop(book_id, None)
        print("Book returned successfully!\n")
    else:
        print("Invalid return request.\n")
