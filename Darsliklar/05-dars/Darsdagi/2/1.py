import os
os.system("cls")

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Mening dasturim")
oyna.resize(300, 150)

label = QLabel("Menig ilk dasturim", oyna)
label.move(50, 50)

oyna.show()
sys.exit(app.exec_())