import os
os.system("cls")

try: 
    son = int(input("Son kiriting: "))
    natija = 100 / son
    print(f"Natija: {natija}")
    
except ZeroDivisionError:
    print("Xato: Nolga bo'lish mumkin emas!")