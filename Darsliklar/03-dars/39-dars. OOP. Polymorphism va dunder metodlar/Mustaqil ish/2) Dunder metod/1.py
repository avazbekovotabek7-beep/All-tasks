import os
os.system("cls")

class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price
        
    
    def __add__(self, other):
        return self.price + other.price
    def __sub__(self, other):
        return self.price - other.price
    def __mul__(self, times):
        return self.price * times
    def __truediv__(self, other):
        return self.price / other.price
    
    def __str__(self):
        return f"Product: {self.name}, Narxi: {self.price}"
    
p1 = Product("Olma", 3000)
p2 = Product("Banan", 5000)
print(p1 + p2)   # 8000
print(p2 - p1)   # 2000
print(p1 * 3)    # 9000
print(p2 / p1)   # 1.66...