import os
os.system("cls")

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("New dastur")
oyna.resize(400, 450)


label = QLabel("", oyna)
label.move(30, 70)
label.resize(300, 30)

text = QLineEdit("",oyna)
text.move(10, 10)

btn = QPushButton(oyna)
btn.move(10, 50)



def click():
    amal = text.text().split(" ")
    amal[0] = int(amal[0])
    amal[2] = int(amal[2])
    print(amal)
    
    if amal[1] == "/":
        res = f"{amal[0]} {amal[1]} {amal[2]} = {amal[0] / amal[2]}"
        label.setText(res)
        print(label.text())
    elif amal[1] == "*":
        res = f"{amal[0]} {amal[1]} {amal[2]} = {amal[0] * amal[2]}"
        label.setText(res)
        print(label.text())
        
    elif amal[1] == "+":
        res = f"{amal[0]} {amal[1]} {amal[2]} = {amal[0] + amal[2]}"
        label.setText(res)
        print(label.text())
        
    elif amal[1] == "-":
        res = f"{amal[0]} {amal[1]} {amal[2]} = {amal[0] - amal[2]}"
        label.setText(res)
        print(label.text())

btn.clicked.connect(click)
oyna.show()
sys.exit(app.exec_())