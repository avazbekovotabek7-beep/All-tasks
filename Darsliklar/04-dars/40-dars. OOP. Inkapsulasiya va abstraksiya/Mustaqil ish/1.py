import os
os.system("cls")

class Student:
    def __init__(self, first_name, last_name, age, student_id, course):
        self.__first_name = first_name
        self.__last_name = last_name
        self.__age = age
        self.__student_id = student_id
        self.__course = course
        
    def get_full_name(self):
        return f"{self.__first_name}, {self.__last_name}"
    def get_age(self):
        return self.__age
    
    def get_student_id(self):
        return self.__student_id
    
    def get_course(self):
        return self.__course
    
    def set_age(self, age):
        if 18 < age < 30:
            self.__age = age
        return "Yosh 18 va 30 oralig'ida bo'lsin"
            
    def set_full_name(self,first_name, last_name):
        self.__first_name = first_name
        self.__last_name = last_name
        
    def increase_course(self):
        if self.__course < 4:
            self.__course += 1
        else:
            return "Kurs 4 dan oshmaydi"
        
    def update_student_id(self, new_id):
        self.__student_id += new_id
        
        
        
s = Student("Ali", "Valiyev", 20, 1001, 1)
print(s.get_full_name())    # Ali Valiyev
print(s.set_age(35))        # Yosh 18 va 30 oralig'ida bo'lsin
s.set_age(22)
print(s.get_age())          # 22
s.increase_course()
print(s.get_course())       # 2
s.update_student_id(2002)
print(s.get_student_id())   # 2002
        
        
        

        
        