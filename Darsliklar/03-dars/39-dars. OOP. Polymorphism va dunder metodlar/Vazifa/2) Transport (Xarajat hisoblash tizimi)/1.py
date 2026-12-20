import os
os.system("cls")

class Transport:
    def __init__(self, distance: float) -> None:
        self.distance = distance
        
    def calculate_cost(self) -> float:
        raise NotImplementedError
    
class Walker(Transport):
    def calculate_cost(self):
        return 0
class Bicycle(Transport):
    def calculate_cost(self):
        return self.distance * 200
class Car(Transport):
    def calculate_cost(self):
        return self.distance * 1500 + 10000
        
class Train(Transport):
    def calculate_cost(self):
        return self.distance * 500
        
class Airplane(Transport):
    def calculate_cost(self):
        return self.distance * 5000 + 50000

# Klassdan foydalanish

piyoda = Walker(10)
print(piyoda.calculate_cost())
# 0

velo = Bicycle(10)
print(velo.calculate_cost())
# 2000

car = Car(10)
print(car.calculate_cost())
# 15000 + 10000 = 25000

train = Train(10)
print(train.calculate_cost())
# 5000

plane = Airplane(10)
print(plane.calculate_cost())
# 50000 + 50000 = 100000
        