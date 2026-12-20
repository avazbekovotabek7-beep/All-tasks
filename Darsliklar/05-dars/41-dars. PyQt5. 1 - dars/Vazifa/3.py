import os
os.system("cls")

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QLabel,
    QWidget,
    QLineEdit,
    QPushButton,
    QMessageBox,
)
app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Python")
oyna.resize(440, 310)


screen = QLineEdit(oyna)
screen.move(10, 5)
screen.resize(425, 35)

btn = QPushButton("Back", oyna)
btn.move(10, 45)
btn.resize(140, 45)
btn.setStyleSheet("color: red")

btn = QPushButton("CE", oyna)
btn.move(155, 45)
btn.resize(140, 45)
btn.setStyleSheet("color: red")

btn = QPushButton("C", oyna)
btn.move(300, 45)
btn.resize(135, 45)
btn.setStyleSheet("color: red")

btn = QPushButton("7", oyna)
btn.move(10, 110)
btn.resize(80, 45)
btn.setStyleSheet("color: blue")

btn = QPushButton("4", oyna)
btn.move(10, 160)
btn.resize(80, 45)
btn.setStyleSheet("color: blue")

btn = QPushButton("1", oyna)
btn.move(10, 210)
btn.resize(80, 45)
btn.setStyleSheet("color: blue")

btn = QPushButton("0", oyna)
btn.move(10, 260)
btn.resize(80, 45)
btn.setStyleSheet("color: blue")

btn = QPushButton("8", oyna)
btn.move(96, 110)
btn.resize(80, 45)
btn.setStyleSheet("color: blue")

btn = QPushButton("5", oyna)
btn.move(96, 160)
btn.resize(80, 45)
btn.setStyleSheet("color: blue")

btn = QPushButton("2", oyna)
btn.move(96, 210)
btn.resize(80, 45)
btn.setStyleSheet("color: blue")

btn = QPushButton("+/-", oyna)
btn.move(96, 260)
btn.resize(80, 45)

btn = QPushButton("9", oyna)
btn.move(180, 110)
btn.resize(80, 45)
btn.setStyleSheet("color: blue")

btn = QPushButton("6", oyna)
btn.move(180, 160)
btn.resize(80, 45)
btn.setStyleSheet("color: blue")

btn = QPushButton("3", oyna)
btn.move(180, 210)
btn.resize(80, 45)
btn.setStyleSheet("color: blue")

btn = QPushButton(".", oyna)
btn.move(180, 260)
btn.resize(80, 45)

btn = QPushButton("/", oyna)
btn.move(265, 110)
btn.resize(80, 45)
btn.setStyleSheet("color: red")

btn = QPushButton("*", oyna)
btn.move(265, 160)
btn.resize(80, 45)
btn.setStyleSheet("color: red")

btn = QPushButton("-", oyna)
btn.move(265, 210)
btn.resize(80, 45)
btn.setStyleSheet("color: red")

btn = QPushButton("+", oyna)
btn.move(265, 260)
btn.resize(80, 45)
btn.setStyleSheet("color: red")

btn = QPushButton("√", oyna)
btn.move(355, 110)
btn.resize(80, 45)
btn.setStyleSheet("color: black")

btn = QPushButton("x^", oyna)
btn.move(355, 160)
btn.resize(80, 45)
btn.setStyleSheet("color: black")

btn = QPushButton("=", oyna)
btn.move(355, 210)
btn.resize(80, 95)
btn.setStyleSheet("color: red")


oyna.show()
sys.exit(app.exec_())