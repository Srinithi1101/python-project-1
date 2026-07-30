class Book:
    def __init__(self, book_id, title, author, category, publisher):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.publisher = publisher
        self.available = True


class Member:
    def __init__(self, member_id, name, department, phone): 
        self.member_id = member_id
        self.name = name
        self.department = department
        self.phone = phone
        self.borrowed_books = []


class Librarian:

    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    # ---------- Book Methods ----------
    def add_book(self):
        book_id = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")
        category = input("Category: ")
        publisher = input("Publisher: ")

        book = Book(book_id, title, author, category, publisher)
        self.books.append(book)
        print("Book Added Successfully!")

    def display_books(self):
        if not self.books:
            print("No books available.")
        else:
            for book in self.books:
                status = "Available" if book.available else "Issued"
                print("--------------------------------")
                print("Book ID   :", book.book_id)
                print("Title     :", book.title)
                print("Author    :", book.author)
                print("Category  :", book.category)
                print("Publisher :", book.publisher)
                print("Status    :", status)
 
    # ---------- Member Methods ----------
    def add_member(self):
        member_id = input("Member ID: ")
        name = input("Member Name: ")
        department = input("Department: ")
        phone = input("Phone Number: ")

        member = Member(member_id, name, department, phone)
        self.members.append(member)
        print("Member Registered Successfully!")

    def display_members(self):
        if not self.members:
            print("No members found.")
        else:
            for member in self.members:
                print("--------------------------------")
                print("Member ID :", member.member_id)
                print("Name      :", member.name)
                print("Department:", member.department)
                print("Phone     :", member.phone)

    # ---------- Issue Book ----------
    def issue_book(self):
        member_id = input("Enter Member ID: ")
        book_id = input("Enter Book ID: ")

        member = None
        book = None

        for m in self.members:
            if m.member_id == member_id:
                member = m
                break

        for b in self.books:
            if b.book_id == book_id:
                book = b
                break

        if member and book:
            if book.available:
                book.available = False
                member.borrowed_books.append(book.title)
                print("Book Issued Successfully!")
            else:
                print("Book is already issued.")
        else:
            print("Invalid Member ID or Book ID.")

    # ---------- Return Book ----------
    def return_book(self):
        member_id = input("Enter Member ID: ")
        book_id = input("Enter Book ID: ")

        for member in self.members:
            if member.member_id == member_id:
                for book in self.books:
                    if book.book_id == book_id:
                        if not book.available:
                            book.available = True
                            if book.title in member.borrowed_books:
                                member.borrowed_books.remove(book.title)
                            print("Book Returned Successfully!")
                            return
        print("Book not found or already returned.")


library = Library()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Add Member")
    print("4. Display Members")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.add_book()
    elif choice == "2":
        library.display_books()
    elif choice == "3":
        library.add_member()
    elif choice == "4":
        library.display_members()
    elif choice == "5":
        library.issue_book()
    elif choice == "6":
        library.return_book()
    elif choice == "7":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")