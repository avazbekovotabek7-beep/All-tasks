import os
os.system("cls")

from PyQt5.QtWidgets import QApplication, QWidget, QGridLayout, QLabel, QLineEdit, QPushButton
import sys

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("QGridLayout misol")
        self.setGeometry(200, 200, 350, 200)

        # --- Grid Layout ---
        grid = QGridLayout()

        # --- Widgetlar ---
        lbl_name = QLabel("Ism:")
        lbl_age = QLabel("Yosh:")
        self.inp_name = QLineEdit()
        self.inp_age = QLineEdit()
        btn_save = QPushButton("Saqlash")

        # --- Joylashtirish (row, col) ---
        grid.addWidget(lbl_name, 0, 0)
        grid.addWidget(self.inp_name, 0, 1)

        grid.addWidget(lbl_age, 1, 0)
        grid.addWidget(self.inp_age, 1, 1)

        grid.addWidget(btn_save, 2, 0, 1, 2)   # 2 ustun egallaydi

        # Layoutni o‘rnatish
        self.setLayout(grid)

app = QApplication(sys.argv)
window = MyWindow()
window.show()
sys.exit(app.exec_())z