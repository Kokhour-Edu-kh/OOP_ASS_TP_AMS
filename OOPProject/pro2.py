

## Library Management System


class Book:

    def __init__(self,book_id ,title ,author):

        self.book_id =book_id
        self.title =title
        self.author =author
        self.is_issued =False


    def display_info(self):

        status ="Issued" if self.is_issued else "Not Issued"
        print(f"\t {self.book_id:<10} {self.title:<25} {self.author:<20} {status:<12}")

class Library:
    def __init__(self):
        self.books =[]

    def add_book(self):

        book_id =int(input("Enter Book ID : "))
        for book in self.books:
            if book.book_id == book_id:
                print("Book ID already exists!")
                return

        title =input("Enter Book Title : ")
        author =input("Enter Author Book : ")
        book =Book(book_id,title,author)
        self.books.append(book)

        print("Book Added Succesfully ! ")
    

    def display_book(self):

        if not self.books:
            print("No Book Availible ")
            return

        print(f"\n\t {'BOOK ID':<10} {'TITLE':<25} {'AUTHOR':<20} {'STATUS':<12}")
        print("\t " + "-" * 67)

        for book in self.books:
            book.display_info()

    def issue_book(self):

        book_id =int(input("Enter BOOK ID to Issue BOOK : "))
        for book in self.books:
            if book.book_id == book_id:
                if not book.is_issued:

                    book.is_issued = True
                    print("Book Issued Succesfully ! ")
                else:
                    print("Book is Already Issued ! ")
                return

        print("Book Not Found !")
    

    def return_book(self):

        book_id =int(input("Enter BOOK ID to Return BOOK : "))
        for book in self.books:
            if book.book_id == book_id:
                if book.is_issued:
                    book.is_issued = False

                    print("Book Returned Succesfully !")
                else:
                    print("Book is Not Issued !")
                return

        print("Book Not Found !")
    
    def search_book(self):
        keyword =input("Enter ID or Title BOOK : ").strip()
        Found =False

        for book in self.books:
            if str(book.book_id) ==keyword or book.title.lower() == keyword.lower():
                if not Found:
                    print(f"\n\t {'BOOK ID':<10} {'TITLE':<25} {'AUTHOR':<20} {'STATUS':<12}")
                    print("\t " + "-" * 67)
                book.display_info()
                Found =True

        if not Found:
            print("Book Not Found !")

library =Library()

while True:

    print("\n\t ================== Library  Management System ================")
    print("\t 1. Add Book")
    print("\t 2. Display All Books")
    print("\t 3. Issue Book")
    print("\t 4. Return Book")
    print("\t 5. Search Book")
    print("\t 6. Exit")

    try:
        choice = int(input("\t Enter Your Choice : "))
    except ValueError:
        print("Invalid input! Please enter a number from 1 to 6.")
        continue

    try:
        if choice == 1:
            library.add_book()
        elif choice == 2:
            library.display_book()
        elif choice == 3:
            library.issue_book()
        elif choice == 4:
            library.return_book()
        elif choice == 5:
            library.search_book()
        elif choice == 6:
            print("Goodbye!")
            break
        else:
            print("Invalid Choice! Please try again.")
    except ValueError:
        print("Invalid numeric input! Please enter a valid Book ID.")


    
    
    


