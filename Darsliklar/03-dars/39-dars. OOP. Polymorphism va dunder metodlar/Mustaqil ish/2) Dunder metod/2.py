import os
os.system("cls")

class Library:
    def __init__(self, books: str):
        self.books = books
        
    def __len__(self):
        return len(self.books)
    
    def add_book(self, book_name):
        self.books.append(book_name) 
        
    def __str__(self):
        return f"Book: {', '.join(self.books)}"
    
lib = Library(["Python Asoslari", "Sun'iy Intellekt"])
print(len(lib))  # 2
lib.add_book("Ma'lumotlar bazasi")
print(len(lib))  # 3