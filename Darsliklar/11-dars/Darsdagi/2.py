import os
os.system("cls")

text = "Hello World"
cnt = 0
for d in text:
    if d.isalpha():
        cnt += 1
        
print(cnt)