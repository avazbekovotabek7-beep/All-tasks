import os
os.system("cls")

talabalar = {"Bobur": 85, "Lola": 92, "Temur": 78, "Nafisa": 96}

for ism, ball in sorted(talabalar.items(), key=lambda x: x[1], reverse=True):
    print(f"{ism:<10}{ball}")
    