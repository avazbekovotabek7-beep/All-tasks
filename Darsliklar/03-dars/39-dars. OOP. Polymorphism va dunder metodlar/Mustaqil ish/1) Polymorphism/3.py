import os
os.system("cls")
class Shape:
    def __init__(self, symbol = "*", length = 5):
        self.symbol = symbol
        self.length = length
        
        
    def setSymbol(symbol):
        if symbol == " " or len(symbol) > 1:
            symbol = "*"
            
    def setLength(length):
        if length <= 0:
            length = 5
            
            
    def show(self):
        pass
        
class Line(Shape):
    def __init__(self, symbol="*", length=5):
        super().__init__(symbol, length)
        qator = ""
        for i in range(self.length):
            qator += self.symbol + " "
        return qator
        
class Triangle(Shape):
    def __init__(self, symbol="*", length=5):
        super().__init__(symbol, length)
        for i in range(1, self.length + 1):
            qator = ""
            for j in range(i):
                qator += self.symbol + " "
                return qator
        
class Rectangle(Shape):
    def __init__(self, symbol="*", length=5):
        super().__init__(symbol, length)
        for i in range(1, self.length + 1):
            qator = ""
            for j in range(i):
                qator += self.symbol + " "
            return qator
        
class NullShape(Shape):
    def show(self):
        print("Bo'sh shakl")

shapes= [
	Line(5),
	Triangle(4),
	Rectangle(3),
	NullShape()
]

for shape in shapes:
	print(shape.show())
	print()
