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
oyna.setWindowTitle("Information")
oyna.resize(400, 200)

label = QLabel("First name", oyna)
label.move(10, 13)

name1 = QLineEdit(oyna)
name1.move(80, 10)
name1.resize(150, 25)

label = QLabel("Last name", oyna)
label.move(10, 40)

name2 = QLineEdit(oyna)
name2.move(80, 40)
name2.resize(150, 25)

label = QLabel("Last name", oyna)
label.move(10, 40)

name3 = QLineEdit(oyna)
name3.move(80, 40)
name3.resize(150, 25)

label = QLabel("Phone number", oyna)
label.move(10, 80)

name3 = QLineEdit(oyna)
name3.move(100, 75)
name3.resize(130, 25)


btn = QPushButton(" Add new contact", oyna)
btn.move(10, 110)
btn.resize(220, 30)


oyna.show()
sys.exit(app.exec_())