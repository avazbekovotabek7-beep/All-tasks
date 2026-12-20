import os
os.system("cls")

class User:
    def __init__(self, name: str, email: str, address: str):
        self.name = name
        self.email = email
        self.address = address
    def get_name(self) -> str:
        return self.name
    
    def get_email(self) -> str:
        return self.email
    
    def get_address(self) -> str:
        return self.address
    
    def set_address(self, new_address: str) -> None:
        self.address = new_address
    
    def __str__(self) -> str:
        return f"User {self.name} {self.email}"
    
class Customer(User):
    def __init__(self, name, email, address, balance: int = 0):
        super().__init__(name, email, address)
        self.balance = balance
        self.cart = []
        
    def add_to_cart(self, product, qty, price) -> None:
        if qty > 0 and price >= 0:
            self.cart.append((product, qty, price))

    def clear_cart(self) -> None:
        self.cart = []

    def get_cart_total(self) -> int:
        jami = 0
        for item in self.cart:
            jami += item[1] * item[2]
        return jami

    def checkout(self) -> bool:
        jami = self.get_cart_total()
        if self.balance >= jami:
            self.balance -= jami
            self.clear_cart()
            return True
        return False

    def __str__(self) -> str:
        return f"Customer: {self.name} (balance: {self.balance} so'm)"
    

class Seller(User):
    def __init__(self, name, email, address, rating: float = 0.0):
        super() .__init__ (name, email, address)
        self.products ={}
        self.rating = rating

    def add_product(self, name, qty) -> None:
        if qty > 0:
            if name in self.products:
                self.products[name] += qty
            else:
                self.products[name] = qty

    def remove_product(self, name) -> bool:
        if name in self.products:
            del self.products[name]
            return True
        return False

    def update_stock(self, name, delta_qty) -> bool:
        if name not in self.products:
            return False
        yangi = self.products[name] + delta_qty
        if yangi < 0:
            return False
        self.products[name] = yangi
        return True
    
    def get_stock(self) -> dict:
        return self.products.copy()

    def __str__(self) -> str:
        jami = 0
        for nom in self.products:
            jami += self.products[nom]
        return f"Seller: {self.name} (rating: {self.rating}, items: {jami})"


c = Customer("Ali", "ali@mail.com", "Toshkent", balance=2_000_000)
c.add_to_cart("Keyboard", 1, 300_000)
c.add_to_cart("Mouse", 2, 150_000)
print(c.get_cart_total())     # 600000
print(c.checkout())           # True
print(c)                      # Customer: Ali (balance: 1400000 so‘m)

s = Seller("Gulbahor", "g@mail.com", "Samarqand", rating=4.8)
s.add_product("Keyboard", 10)
s.update_stock("Keyboard", -3)
print(s.get_stock())          # {'Keyboard': 7}
print(s)                      # Seller: Gulbahor (rating: 4.8, items: 7)
