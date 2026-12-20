import os
os.system("cls")

class Library:
    def __init__(self, books: list):
        self.books = books
        
    def add_book(self, book_name: str) -> None:
        self.books.append(book_name) 
    def __len__(self):
        return len(self.books)
    def __str__(self):
        return f"Kitoblar: {self.books}"
    
    
# Klassdan foydalanish

lib = Library(["Python Asoslari", "Sun'iy Intellekt"])
print(len(lib))
# 2

lib.add_book("Ma'lumotlar bazasi")
print(len(lib))
# 3

print(lib)
# Kutubxonada 3 ta kitob mavjud.