import os
os.system("cls")

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QRadioButton,
    QHBoxLayout,
    QVBoxLayout,
    QLabel
)


class Example(QWidget):
    def __init__(self):
        super().__init__()
        # Oynani sozlash
        self.setGeometry(400, 300, 350, 250)
        self.setWindowTitle("QRadioButton")
        self.init_ui()

    def init_ui(self):
        # Layoutlar
        vbox = QVBoxLayout()
        hbox = QHBoxLayout()

        # Radio tugmalar
        self.rb1 = QRadioButton("Kichik")
        self.rb2 = QRadioButton("O'rta")
        self.rb3 = QRadioButton("Katta")

        # Event bog‘lash
        self.rb1.toggled.connect(self.update_label)
        self.rb2.toggled.connect(self.update_label)
        self.rb3.toggled.connect(self.update_label)

        # Label
        self.label = QLabel('')

        # Layoutga joylash
        hbox.addWidget(self.rb1)
        hbox.addWidget(self.rb2)
        hbox.addWidget(self.rb3)

        vbox.addLayout(hbox)
        vbox.addWidget(self.label)

        self.setLayout(vbox)

        self.show()

    def update_label(self):
        rbtn = self.sender()
        if rbtn.isChecked():
            self.label.setText(rbtn.text())
            print(rbtn.text())

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = Example()
    sys.exit(app.exec())
