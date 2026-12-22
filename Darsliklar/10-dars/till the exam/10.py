import os
os.system("cls")

kvadrat = []
for x in range (1, 6):
    kvadrat.append(x ** 2)
    
print(kvadrat)

print("____________________")

kvadrat = [x ** 2 for x in range(1, 6)]
print(kvadrat)