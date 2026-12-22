import os
os.system("cls")

narxlar = [50000, 30000, 70000, 20000]

# qo'shish
narxlar.append(45000)
print(narxlar)

# o'chirish
o_chirilgan = narxlar.pop(0)
print(o_chirilgan)

# Saralash
narxlar.sort()
print(narxlar)

# Teskari tartib
narxlar.sort(reverse=True)
print(narxlar)

# Eng kichik / Eng katta
print(min(narxlar))
print(max(narxlar))
print(sum(narxlar))
print(sum(narxlar))