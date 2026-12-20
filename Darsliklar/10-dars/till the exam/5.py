import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle(" Salom PyQt5 ")
oyna.resize(300, 150)

label = QLabel(" Assalomu alaykum, PyQt5", oyna)
label.move(50, 60)

oyna.show()
sys.exit(app.exec_())