import os
os.system("cls")

class MyDate:
    MONTHS = ["Yanvar", "Fevral", "Mart", "Aprel", "May", "Iyun",
            "Iyul", "Avgust", "Sentabr", "Oktabr", "Noyabr", "Dekabr"]

    DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year

    def isLeapYear(self):
        if self.year % 400 == 0:
            return True
        elif self.year % 100 == 0:
            return False
        elif self.year % 4 == 0:
            return True
        else:
            return False

    def maxDay(self):
        if self.month == 2 and self.isLeapYear():
            return 29
        return MyDate.DAYS[self.month - 1]

    def setDate(self, day, month, year):
        if month < 1 or month > 12:
            print("Noto'g'ri oy!")
            return
        self.day = day
        self.month = month
        self.year = year

    def nextDay(self):
        self.day += 1
        if self.day > self.maxDay():
            self.day = 1
            self.month += 1
        if self.month > 12:
            self.month = 1
            self.year += 1

    def previousDay(self):
        self.day -= 1
        if self.day < 1:
            self.month = 12
            self.month < 1
            
        self.day = MyDate.DAYS[self.month - 1]
       
    def nextYear(self):
        self.year += 1
    def previousYear(self):
        self.year -= 1
        
    def __str__(self):
        return f"{self.day:02d} - {MyDate.MONTHS[self.month - 1]} {self.year}yil"
    

date = MyDate(28, 2, 2025)
print(date)

date.nextDay()
print(date)

date.nextDay()
print(date)

date.nextYear()
print(date)