import os
os.system("cls")

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("New dastur")
oyna.resize(400, 200)

text = QLineEdit(oyna)
text.move(60, 60)

label = QLabel("The brand-new dastur I could made ", oyna)
label.move(60, 90)

oyna.show()
sys.exit(app.exec_())