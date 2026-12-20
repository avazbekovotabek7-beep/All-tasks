import os
os.system("cls")

import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QCheckBox, QVBoxLayout,
    QHBoxLayout, QLabel, QPushButton
)

from PyQt5 import QtCore

class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QCheckBox")
        self.setMinimumSize(400, 200)
        self.setStyleSheet("font-size:25px")
        # --- Main Layout ---
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # --- Label ---
        self.lang_label = QLabel("Qaysi tillarni bilasiz?")
        self.lang_label.setAlignment(QtCore.Qt.AlignCenter)
        self.layout.addWidget(self.lang_label)

        # --- Checkboxes ---
        self.checkBoxA = QCheckBox("C")
        self.checkBoxB = QCheckBox("C++")
        self.checkBoxC = QCheckBox("Python")
        self.checkBoxD = QCheckBox("JS")
        self.checkBoxE = QCheckBox("Go")

        # Hammasini listga yig'ib qo'yamiz
        self.checkBoxes = [self.checkBoxA, self.checkBoxB, self.checkBoxC, self.checkBoxD, self.checkBoxE]

        # Layoutga qo'shamiz
        for checkBox in self.checkBoxes:
            self.layout.addWidget(checkBox)

        # --- Button ---
        self.btn_send = QPushButton("Send")

        self.h_box = QHBoxLayout()
        self.h_box.addStretch()
        self.h_box.addWidget(self.btn_send)
        self.layout.addLayout(self.h_box)

        # Signal
        self.btn_send.clicked.connect(self.on_press)

    def on_press(self):
        """Tanlangan checkboxlarni terminalga chiqarish"""
        for checkBox in self.checkBoxes:
            if checkBox.isChecked():
                print(checkBox.text())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    myApp = MyApp()
    myApp.show()
    sys.exit(app.exec_())
