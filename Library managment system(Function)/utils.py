books = []
issued_books = {}

def find_book(book_id):
    for book in books:
        if book['id'] == book_id:
            return book
    return None

def authenticate():
    password = input("Enter security password: ")

    if password == "Krishna123":
        return True
    print("Security check failed! Access denied.\n")
    return False
