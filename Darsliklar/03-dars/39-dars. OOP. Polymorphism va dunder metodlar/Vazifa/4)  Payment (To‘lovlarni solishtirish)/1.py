import os
os.system("cls")

class Payment:
    def __init__(self, amount: float):
        self.amount = amount
        
    def __add__(self, other):
        return self.amount + other.amount 
    def __ge__(self, other):
        return self.amount >= other.amount
    def __le__(self, other):
        return self.amount <= other.amount
    def __str__(self) -> str:
        return f"Kitoblar: {self.amount}"
    
    
# Klassdan foydalanish

p1 = Payment(1200)
p2 = Payment(800)

p3 = p1 + p2
print("To'lov:", p3)
	# To'lov: 2000

print(p1 >= p2)
# True

print(p2 <= p1)
# True