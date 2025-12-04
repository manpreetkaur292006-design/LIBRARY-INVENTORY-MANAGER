# LIBRARY-INVENTORY.py

# Author : Manpreet Kaur

# Date : 5-December-2025

# Library Inventory Manager - Single File Solution

# creating a class book - this class represents a book in the library that
# contain all the details of the books

class Book:
    
    # creating an initialization function that initializes the book details
    
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = "available"  
    
    # this function will print all the details of the book when printed
    
    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn}) - {self.status}"
    
    # this function converts all the details of the books to a dictionery
    # to save the detail in the JSON file
    
    def to_dict(self):
        return {
            'title': self.title,
            'author': self.author,
            'isbn': self.isbn,
            'status': self.status
        }
    
    # this function marks the book as issued id available 
    
    def issue(self):
        if self.status == "available":
            self.status = "issued"
            print(f"Book '{self.title}' issued successfully")
            return True
        else:
            print(f"Error: Book '{self.title}' is not available")
            return False
    
    # this function marrks the book as returned if it was issued before
    
    def return_book(self):
        if self.status == "issued":
            self.status = "available"
            print(f"Book '{self.title}' returned successfully")
            return True
        else:
            print(f"Error: Book '{self.title}' was not issued")
            return False
        
    # Checks whether the book is currently available or not.
    
    def is_available(self):
        return self.status == "available"
    
# importing the required pathlib and json modules for file handling 

from pathlib import Path
import json

# creating a class LibraryInventory that performs all the main function 
# that are performed in the library

class LibraryInventory:
    
    # creating an initializing function that initialize the details mentioned
    # here
    
    def __init__(self, filename="library.json"):
        self.filename = Path(filename)
        self.books = []
        self.load_books()
    
    # this function adds new books to the library
    
    def add_book(self, book):
        self.books.append(book)
        print(f"Added book: {book.title}")
        
    # this function allows the user to search book by inputting its name
    
    def search_by_title(self, title):
        return [book for book in self.books if title.lower() in book.title.lower()]
    
    # this function allows the user to search book by inputting its ISBN no.
    
    def search_by_isbn(self, isbn):
        return [book for book in self.books if isbn == book.isbn]
    
    # this function displayes all the details of the books avaiable
    
    def display_all(self):
        if not self.books:
            print("No books in inventory.")
            return
        for book in self.books:
            print(book)
            
    # this function saves all the details of the books to the JSON files
    
    def save_books(self):
        try:
            books_data = [book.to_dict() for book in self.books]
            with self.filename.open('w') as f:
                json.dump(books_data, f, indent=2)
            print("Inventory saved to file")
        except Exception as e:
            print(f"Error saving inventory: {e}")
            
    # this function loads the data from the JSON file when the program starts
    
    def load_books(self):
        try:
            if self.filename.exists():
                with self.filename.open('r') as f:
                    books_data = json.load(f)
                self.books = []
                for b in books_data:
                    book = Book(b['title'], b['author'], b['isbn'])
                    book.status = b['status']
                    self.books.append(book)
                print("Inventory loaded from file")
        except (json.JSONDecodeError, KeyError, FileNotFoundError) as e:
            print(f"Error loading inventory: {e}")
            self.books = []
            
# creating the main() function that provides the interface for user inputs
            
def main():
    
    inventory = LibraryInventory()
    
    while True:
        print("\n=== Library Management System ===")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. View All Books")
        print("5. Search by Title")
        print("6. Search by ISBN")
        print("7. Exit")
        
        try:
            
            # asking user to enter their choice
            
            choice = input("Enter choice (1-7): ").strip()
            
            # 1. adding the details of the books
            
            if choice == '1':
                title = input("Enter title: ").strip()
                author = input("Enter author: ").strip()
                isbn = input("Enter ISBN: ").strip()
                if title and author and isbn:
                    book = Book(title, author, isbn)
                    inventory.add_book(book)
                    inventory.save_books()
                else:
                    print("All fields are required!")
                    
            # 2. issuing the books using ISBN no.
            
            elif choice == '2':
                isbn = input("Enter ISBN to issue: ").strip()
                found_books = inventory.search_by_isbn(isbn)
                if found_books:
                    book = found_books[0]
                    book.issue()
                    inventory.save_books()
                else:
                    print("Book not found!")
                    
            # 3. returning the book by ISBN no.
            
            elif choice == '3':
                isbn = input("Enter ISBN to return: ").strip()
                found_books = inventory.search_by_isbn(isbn)
                if found_books:
                    book = found_books[0]
                    book.return_book()
                    inventory.save_books()
                else:
                    print("Book not found!")
                    
            # 4. showing all the available books
            
            elif choice == '4':
                inventory.display_all()
                
            # 5. searching the books by their title
            
            elif choice == '5':
                title = input("Enter title to search: ").strip()
                results = inventory.search_by_title(title)
                if results:
                    for book in results:
                        print(book)
                else:
                    print("No books found!")
                    
            # 6. searching the books by their ISBN no.
            
            elif choice == '6':
                isbn = input("Enter ISBN to search: ").strip()
                results = inventory.search_by_isbn(isbn)
                if results:
                    for book in results:
                        print(book)
                else:
                    print("No books found!")
                    
            # exiting the program
            
            elif choice == '7':
                inventory.save_books()
                print("Goodbye!")
                break
            
            # printing the message if your input is wrong
            
            else:
                print("Invalid choice! Please enter 1-7.")
        
        # exception handling part
        
        except KeyboardInterrupt:
            print("\nExiting...")
            inventory.save_books()
            break
        except Exception as e:
            print(f"Unexpected error: {e}")
            
# this ensure that program run properly

if __name__ == "__main__":
    main()
