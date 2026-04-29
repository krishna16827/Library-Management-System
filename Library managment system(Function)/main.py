from add_books import add_book
from show_books import show_books
from issu_books import issue_book
from return_books import return_book


def main():
    while True:
        print("===== Library Management System =====")
        print("1. Add Book")
        print("2. Show Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_book()
        elif choice == '2':
            show_books()
        elif choice == '3':
            issue_book()
        elif choice == '4':
            return_book()
        elif choice == '5':
            print("Exiting system...")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
