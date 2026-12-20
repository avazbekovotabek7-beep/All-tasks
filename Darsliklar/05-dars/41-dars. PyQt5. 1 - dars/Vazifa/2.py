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
oyna.setWindowTitle("Juft sonlar")
oyna.resize(400, 300)

nums = QLineEdit(oyna)
nums.setGeometry(10, 10, 280, 25)

btn = QPushButton("Natija", oyna)
btn.move(10, 45)
btn.resize(55, 25)


label = QLabel("",oyna)
label.move(10, 80)
label.resize(280, 200)
label.setAlignment(Qt.AlignHCenter | Qt.AlignTop)


def juft_nums():
    res =  ""
    for d in nums.text().split():
        if int(d) % 2 == 0:
            res += d + " "

    label.setText(res)
    
    
btn.clicked.connect(juft_nums)

oyna.show()
sys.exit(app.exec_())