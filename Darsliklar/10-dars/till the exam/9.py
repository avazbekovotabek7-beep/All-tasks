import os
os.system("cls")

a = [0, 10, 20, 30, 40, 50, 60]
#  idx: 0   1   2   3   4   5   6

print(a[1:4])      # [10, 20, 30]   — 1 dan 4 gacha (4 kirmaydi)

print(a[:3])       # [0, 10, 20]    — boshidan 3 gacha
print(a[4:])       # [40, 50, 60]   — 4 dan oxirigacha
print(a[:])        # [0,10,20,30,40,50,60] — to'liq nusxa
print(a[0:6:2])  # [0, 20, 40]    — har 2-element
print(a[::-1])    # [60,50,40,30,20,10,0] — teskari
print(a[-3:])      # [40, 50, 60]   — oxirgi 3 ta