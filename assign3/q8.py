import json
from datetime import datetime

class Book:
    def __init__(self, book_id, title, author, copies=1):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.copies = copies

class Library:
    def __init__(self, filename="library.json"):
        self.filename = filename
        self.books = self.load_books()
    
    def load_books(self):
        try:
            with open(self.filename, "r") as f:
                return json.load(f)
        except:
            return []
    
    def save_books(self):
        with open(self.filename, "w") as f:
            json.dump(self.books, f, indent=4)
    
    def add_book(self):
        book_id = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")
        copies = int(input("Copies: "))
        self.books.append({"id": book_id, "title": title, "author": author, "copies": copies})
        self.save_books()
        print("Book added!")
    
    def borrow_book(self):
        book_id = input("Enter Book ID to borrow: ")
        for book in self.books:
            if book["id"] == book_id and book["copies"] > 0:
                book["copies"] -= 1
                self.save_books()
                print(f"Book '{book['title']}' borrowed successfully!")
                return
        print("Book not available or does not exist.")
    
    def return_book(self):
        book_id = input("Enter Book ID to return: ")
        for book in self.books:
            if book["id"] == book_id:
                book["copies"] += 1
                self.save_books()
                print("Book returned successfully!")
                return
        print("Book not found.")
    
    def search_book(self):
        title = input("Enter book title to search: ").lower()
        for book in self.books:
            if title in book["title"].lower():
                print(f"Found: {book['title']} by {book['author']} | Copies: {book['copies']}")


lib = Library()
while True:
    print("\n=== Library Management System ===")
    print("1. Add Book\n2. Borrow Book\n3. Return Book\n4. Search Book\n5. Exit")
    choice = input("Choose option: ")
    if choice == '1':
        lib.add_book()
    elif choice == '2':
        lib.borrow_book()
    elif choice == '3':
        lib.return_book()
    elif choice == '4':
        lib.search_book()
    elif choice == '5':
        break