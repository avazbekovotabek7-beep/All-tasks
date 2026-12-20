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


temp = "1234"
cnt = [0]
def click():
    matn = text.text()
    if matn == temp:
        label.setText("Parol to'g'ri")
        btn.setEnabled(False)
    else:
        cnt[0] += 1
        qoldi = 3 - cnt[0]
        label.setText(f"Parol noto'g'ri. {qoldi} ta urunish qoldi")
        if qoldi == 0:
            label.setText("Urunishlar tugadi")

            

btn.clicked.connect(click)
oyna.show()
sys.exit(app.exec_())