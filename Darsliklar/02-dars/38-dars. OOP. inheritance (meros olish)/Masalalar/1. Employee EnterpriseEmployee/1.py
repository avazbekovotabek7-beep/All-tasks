import os
os.system("cls")


class Employee:
    def __init__(self, surname: str, position: str, salary: int) -> None:
        self.surname = surname
        self.position = position
        self.salary = salary
        print(f"Yangi ishchi yaratildi: {surname}, lavozimi: {position}, oyligi: {salary}")

    def __str__(self) -> str:
        return f"{self.surname} {self.position} {self.salary}"


class EnterpriseEmployee(Employee):
    def __init__(self, surname, position, salary, rating: int):
        super().__init__(surname, position, salary)
        if 0 <= rating <= 100:
            self.rating = rating
        else:
            print("Xatolik: Reyting oralig'i (0-100)")
            self.rating = 0
            
            
    def oshirilgan_oylik(self) -> float:
        if 60 <= self.rating < 75:
            foiz = 0.2
        elif 75 <= self.rating < 90:
            foiz = 0.4
        elif 90 <= self.rating <= 100:
            foiz = 0.6    
        else:
            foiz = 0
        return self.salary * (1 + foiz)
    
    
ishchi = Employee("Aliyev", "Muhandis", 8000)
enterprise_ishchi = EnterpriseEmployee("Karimov", "Boshliq", 10000, 80)
print(enterprise_ishchi.oshirilgan_oylik())
print(enterprise_ishchi.salary)
xato_ishchi = EnterpriseEmployee("Xusanov", "Mutaxassis", 9000, 105)
