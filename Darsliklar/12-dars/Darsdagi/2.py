import os
os.system("cls")

import random
import time

for i in range(10, 0, -1):
    print(i)
    time.sleep(1)

print("\n🎆 HAPPY NEW YEAR 2027! 🎆\n")

symbols = ["🎆", "🎇", "✨", "🎉", "🎄", "⭐"]

for _ in range(30):
    spaces = " " * random.randint(0, 40)
    print(spaces + random.choice(symbols))
    time.sleep(0.1)