import os
os.system("cls")

from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QPushButton, QLabel
import sys

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("QHBoxLayout misol")
        self.setGeometry(200, 200, 350, 120)

        # --- Layout ---
        layout = QHBoxLayout()

        # --- Widgetlar ---
        self.btn1 = QPushButton("Chap")
        self.btn2 = QPushButton("O'rta")
        self.btn3 = QPushButton("O'ng")

        # Layoutga qo‘shamiz
        layout.addWidget(self.btn1)
        layout.addWidget(self.btn2)
        layout.addWidget(self.btn3)

        self.setLayout(layout)

app = QApplication(sys.argv)
window = MyWindow()
window.show()
sys.exit(app.exec_())