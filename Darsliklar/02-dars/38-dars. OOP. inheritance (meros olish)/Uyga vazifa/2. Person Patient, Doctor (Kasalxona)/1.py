import os
os.system("cls")

class Person:
    def __init__(self, name: str, id_number: str):
        self.name = name
        self.id_number = id_number

    def get_name(self) -> str:
        return self. name

    def get_id(self) -> str:
        return self.id_number

    def __str__(self) -> str:
        return f"Person: {self.name} (#{self.id_number})"

class Patient(Person) :
    def __init__(self, name: str, id_number: str):
        super() .__init__ (name, id_number)
        self.diagnoses: list[str] = []
        self.bill: int = 0

    def add_diagnosis(self, text: str) -> None:
        self.diagnoses.append(text)

    def add_charge(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("amount musbat bo'lishi kerak")
        self.bill += amount
        
    def pay(self, amount: int) -> bool:
        if amount <= 0:
            return False
        if amount >= self.bill:
            self.bill = 0
        else:
            self.bill -= amount
        return True

    def get_balance(self) -> int:
        return self.bill

    def print_history(self) -> None:
        print(f"Tashxislar tarixi: {self.name}")
        if not self.diagnoses:
            print(" (bo'sh)")
        for i, d in enumerate(self.diagnoses, 1):
            print(f" {i}. {d}")
        print(f"Joriy qarz: {self.bill} so'm")

class Doctor(Person) :
    def __init__(self, name: str, id_number: str, specialty: str):
        super() .__init__(name, id_number)
        self.specialty = specialty
        self.schedule: dict[str, list[str]] = {}
        
    def add_slot(self, day: str, time: str) -> None:
        slots = self. schedule.setdefault(day, [])
        if time not in slots:
            slots.append(time)

    def book_slot(self, day: str, time: str) -> bool:
        if time in self.schedule.get(day, []):
            self.schedule[day]. remove(time)
            return True
        return False

    def available_slots(self, day: str) -> list[str]:
        return list(self.schedule.get(day, []))

    def __str__ (self) -> str:
        return f"Dr. {self.name} ({self.specialty} )"
    
    
    
p = Patient("Aziz", "AB1234567")
p.add_diagnosis("ORVI")
p.add_charge(150_000)
p.add_charge(80_000)
print(p.get_balance())  # 230000
p.pay(100_000)
print(p.get_balance())  # 130000
p.print_history()

d = Doctor("Gulrux", "CD7654321", specialty="Cardiologist")
d.add_slot("Mon", "09:00")
d.add_slot("Mon", "09:30")
print(d.book_slot("Mon", "09:00"))  # True
print(d.book_slot("Mon", "09:00"))  # False
print(d.available_slots("Mon"))     # ["09:30"]
print(d) # Dr.Gulrux (Cardiologist)