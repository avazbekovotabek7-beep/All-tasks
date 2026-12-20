import os
os.system("cls")

class Employee:
    def __init__(self, name: str, salary: float) -> None:
        self.name = name
        self.salary = salary
        
    def get_task(self) -> str:
            return NotImplementedError
        
    def calculate_salary(self) -> float:
        return self.salary
    
class Worker(Employee):
         
    def get_task(self) -> str:
        return "Umumiy ishlab chiqarish ishlarini bajaradi"
    
    
class Programmer(Employee):
         
    def get_task(self) -> str:
        return "Kod yozadi va dastur yaratadi"
    
    def calculate_salary(self) -> float:
        return self.salary * 1.2
    
class Accountant(Employee):
        
    def get_task(self) -> str:
        return "Hisob-kitob va moliyani yuritadi"
    
    def calculate_salary(self) -> float:
        return self.salary * 1.15
    
    

# Klassdan foydalanish

ishchi = Worker("Ali", 3000000)
print(ishchi.get_task())
print(ishchi.calculate_salary())

# Umumiy ishlab chiqarish ishlarini bajaradi

# 3000000

dasturchi = Programmer("Bekzod", 10000000)
print(dasturchi.get_task())
print(dasturchi.calculate_salary())
# Kod yozadi va dastur yaratadi

# 12000000

buxgalter = Accountant("Malika", 8000000)
print(buxgalter.get_task())
print(buxgalter.calculate_salary())
# Hisob-kitob va moliyani yuritadi

# 9200000
        
    