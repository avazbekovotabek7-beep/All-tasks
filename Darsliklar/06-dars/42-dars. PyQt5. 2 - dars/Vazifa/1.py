
import sys
import os
os.system("cls")

from PyQt5.QtWidgets import (
    QApplication, 
    QWidget, 
    QLabel, 
    QLineEdit,
    QComboBox, 
    QPushButton,
    QVBoxLayout)

class Kanvertor(QWidget):
    def __init__(self):
        super().__init__()
        self.__init__ui()

    def __init__ui(self):
        self.setWindowTitle("Valyuta kanventatsiya dasturi")
        self.resize(400, 300)

        self.som_label = QLabel("So'm miqdorini kiriting:")
        self.som_input = QLineEdit()

        self.valyuta_label = QLabel("Valyutani tanlang:")
        self.valyuta_combobox = QComboBox()
        self.valyuta_combobox.addItems(["USD", "EUR", "RUB", "GBP", "JPY",
                                        "AZN", "BDT", "BGN", "BHD", "BND"])

        self.ogir_btn = QPushButton("0'gir")

        self.natija_label = QLabel("Natija:")

        layout = QVBoxLayout()
        layout. addWidget(self.som_label)
        layout.addWidget(self.som_input)
        layout. addWidget(self.valyuta_label)
        layout. addWidget(self.valyuta_combobox)
        layout. addWidget(self.ogir_btn)
        layout.addWidget(self.natija_label)

        self.setLayout(layout)

app = QApplication(sys.argv)
oyna = Kanvertor()
oyna. show()
sys.exit(app.exec_())
