import os
os.system("cls")

class Developer:
    def __init__(self, surname, position, salary):
        self.surname = surname
        self.position = position
        self.salary = salary
        
        
class SoftwareEngineer(Developer):
    def __init__(self, surname, position, salary, bonus, department):
        super().__init__(surname, position, salary)
        self.bonus = bonus
        self.department = department
        
    def umumiy_summa(self):
        return self.salary + self.bonus
    
    
dasturchilar = [
    SoftwareEngineer("Anvar", "Junior", 500, 100, 1),
    SoftwareEngineer("Asror", "Middle", 1500, 500, 2),
    SoftwareEngineer("Kamola", "Senior", 2500, 100, 3),
    SoftwareEngineer("Vali", "Junior", 500, 100, 1),
    SoftwareEngineer("Davron", "Middle", 1500, 100, 2),
]


soni = {}
summa = {}

for d in dasturchilar:
    if d.department not in soni:
        soni[d.department] = 0
        summa[d.department] = 0
    soni[d.department] += 1
    summa[d.department] += d.umumiy_summa()
    
for b in soni:
    print(f"{b}-bo'lim: {soni[b]} ta dasturchi, jami to'lov {summa[b]}")