import os
os.system("cls")

class Course:
    def __init__(self, title: str, teacher: str):
        self.title = title
        self. teacher = teacher
        self.students: list[str] = []

    def get_title(self) -> str:
        return self.title

    def get_teacher(self) -> str:
        return self. teacher

    def enroll(self, student_name: str) -> bool:
        if student_name in self.students:
            return False
        self.students.append(student_name)
        return True

    def drop(self, student_name: str) -> bool:
        if student_name in self.students:
            self.students. remove(student_name)
            return True
        return False

    def __str__(self) -> str:
        return f"Course: {self.title} ({self. teacher})"
    

class OnlineCourse(Course) :
    def __init__(self, title: str, teacher: str, url: str, max_students: int):
        super() .__init__(title, teacher)
        self.url = url
        self.max_students = max_students

    def enroll(self, student_name: str) -> bool:
        if len(self.students) >= self.max_students:
            return False
        return super().enroll(student_name)

    def get_room(self) -> str:
        return f"Virtual: {self.url}"

class OfflineCourse(Course):
    def __init__(self, title: str, teacher: str, room: str, capacity: int):
        super().__init__(title, teacher)
        self.room = room
        self.capacity = capacity

    def enroll(self, student_name: str) -> bool:
        if len(self.students) >= self.capacity:
            return False
        return super().enroll(student_name)

    def get_room(self) -> str:
        return f"Room: {self.room}"
    
    
o = OnlineCourse("Python Basics", "Guzal", url="https://nt.uz/py", max_students=2)
print(o.enroll("Ali"))      # True
print(o.enroll("Vali"))     # True
print(o.enroll("Karim"))    # False (to‘ldi)
print(o.get_room())         # Virtual: https://nt.uz/py

f = OfflineCourse("Algorithms", "Dilshod", room="B-203", capacity=1)
print(f.enroll("Soliha"))   # True
print(f.enroll("Nodir"))    # False
print(f.get_room())         # Room: B-203
print(f)
