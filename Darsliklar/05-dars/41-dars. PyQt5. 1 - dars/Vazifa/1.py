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
from PyQt5.QtCore import Qt

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Kvadrat chiqarish")
oyna.resize(400, 300)

nums = QLineEdit(oyna)
nums.setGeometry(10, 10, 280, 25)

btn = QPushButton("Chizish", oyna)
btn.move(10, 45)
btn.resize(55, 25)
# nums.setGeometry(10, 45, 280, 25)

label = QLabel("",oyna)
label.move(10, 80)
label.resize(280, 200)
label.setAlignment(Qt.AlignHCenter | Qt.AlignTop)


def drawing():
    if not nums.text().isdigit():
        label.setText("Son kiriting: ")
        return
    
    n = int(nums.text())
    res =  ""
    for d in range(n):
        for j in range(n):
            res += "* "
        res += "\n"
            
    label.setText(res)
    
    
btn.clicked.connect(drawing)

oyna.show()
sys.exit(app.exec_())