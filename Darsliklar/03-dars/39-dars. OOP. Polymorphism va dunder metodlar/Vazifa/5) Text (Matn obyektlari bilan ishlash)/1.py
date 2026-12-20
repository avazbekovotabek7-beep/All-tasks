import os
os.system("cls")

class Text:
    def __init__(self, content: str) -> None:
        self.content = content
        
    def __len__(self):
        return len(self.content)
    
    def __add__(self, other):
        return self.content + other.content 
    def __ge__(self, other):
        return self.content >= other.content
    def __eq__(self, value):
        return self.content == value.content
    def __str__(self) -> str:
        return f"Kitoblar: {self.content}"
    
    
# Klassdan foydalanish

t1 = Text("Hello")
t2 = Text(" World")

t3 = t1 + t2
print(t3)
# Hello World

print(len(t3))
# 11

print(t1 == t2)
# False