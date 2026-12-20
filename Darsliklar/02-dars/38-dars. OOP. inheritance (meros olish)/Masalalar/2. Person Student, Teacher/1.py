import os
os.system("cls")


class Person:
    def __init__(self, name: str, address: str) -> None:
        self.name = name
        self.address = address

    def get_name(self) -> str:
        return self.name
    def get_address(self) -> str:
        return self.address
    
    def set_address(self, new_address: str) -> None:
        self.address = new_address

    def __str__(self) -> str:
        return f"{self.name} ({self.address})"


class Student(Person):
    def __init__(self, name, address):
        super().__init__(name, address)
        self.couses = {}
        self.mentor = None

    def add_course_grade(self, course: str, grade: int) -> None:
        if grade < 0 or grade > 100:
            print("Xatolik: Grade should be in (0-100)")
        else:
            self.couses[course] = grade
            

    def assign_mentor(self, teacher: "Teacher") -> None:
        self.mentor = teacher
        teacher.students.append(self)

    def print_grades(self) -> None:
        for kurs in self.couses:
            print(f"{kurs}: {self.couses[kurs]}")

    def get_average_grade(self) -> float:
        if len(self.couses) == 0:
            return 0.0
        jami = 0
        for kurs in self.couses:
            jami += self.couses[kurs]
        return jami / len(self.couses)

    def calculate_gpa(self) -> float:
        if len(self.couses) == 0:
            return 0.0
        Jami = 0
        for kurs in self.couses:
            bahosi = self.couses[kurs]
            if bahosi >= 90:
                Jami += 4.0
            elif bahosi >= 80:
                Jami += 3.0
            elif bahosi >= 70:
                Jami += 2.0
            elif bahosi >= 60:
                Jami += 1.0
            else:
                Jami += 0.0
        return Jami / len(self.couses)       

    def __str__(self) -> str:
        if self.mentor == None:
            ustoz = "None"
        else:
            ustoz = self.mentor.get_name()
        return f"Student: {self.name} ({self.address}) | Mentor: {ustoz}"


class Teacher(Person):
    def __init__(self, name, address: str) -> None:
        super().__init__(name, address)
        self.max_courses = 3
        self.courses = []
        self.students = []

    def add_course(self, course: str) -> bool:
        if len(self.courses) >= self.max_courses:
            return False
        self.courses.append(course)
        return True

    def remove_course(self, course: str) -> None:
        if course in self.courses:
            self.courses.remove(course)

    def add_student(self, student: Student) -> None:
        self.students.append(student)

    def list_students(self) -> None:
        nomlar = []
        for d in self.students:
            nomlar.append(d.get_name())
        print(nomlar)

    def __str__(self) -> str:
        return f"Teacher: {self.name} ({self.address}) | Courses: {len(self.courses)}"



person = Person("Ali Valiyev", "Toshkent")
print(person)

person.set_address("Samarqand")
print(person.get_address())


student = Student("Madina Karimova", "Samarqand")
student.add_course_grade("Matematika", 95)
student.add_course_grade("Fizika", 85)
print(student.get_average_grade())
print(student.calculate_gpa())

print(student)



teacher = Teacher("Olimjon Sobirov", "Toshkent")
teacher.add_course("Matematika")
teacher.add_course("Fizika")
teacher.list_students()

student.assign_mentor(teacher)
teacher.list_students()

print(teacher)


