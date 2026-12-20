import os
os.system("cls")

class Shape:
    def __init__(self, length = 0, symbol = "*"):
        self.length = length
        self.symbol = symbol
        
    def setSymbol(self, belgi):
        self.symbol = belgi
        
    def setLength(self, son):
        self.length = son
        
    def show(self):
        pass
    
class Line(Shape):
    def show(self):
        qator = ""
        for i in range(self.length):
            qator += self.symbol + " "
        print(qator)
    
class Triangle(Shape):
    def show(self):
        for i in range(1, self.length + 1):
            qator = ""
            for j in range(i):
                qator += self.symbol + " "
            print(qator)
    
class Rectangle(Shape):
    def show(self): 
        for i in range(self.length):
            qator = ""
            for j in range(self.length):
                qator += self.symbol + " "
            print(qator)
    
class NullShape(Shape):
    def show(self):
        print("Bo'sh shakl")
        
    
L = Line(5)
L.show()

print()
T = Triangle(4)
T.show()

print()
R = Rectangle(3)
R.setSymbol("@")
R.show()

print()
N = NullShape()
N.show()