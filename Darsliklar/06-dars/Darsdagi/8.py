import os
os.system("cls")

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QRadioButton, QHBoxLayout, QPushButton, QFormLayout, QComboBox, QSpinBox, QMessageBox

class Sorovnoma(QWidget):
    def __init__(self):
        super().__init__()

        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Sorovnoma')
        self.setStyleSheet("font-size:25px")
        self.ism_input = QLineEdit(self)
        self.sharif_input = QLineEdit(self)

        self.jins_radio_erkak = QRadioButton('Erkak', self)
        self.jins_radio_erkak.setChecked(True)
        self.jins_radio_ayol = QRadioButton('Ayol', self)

        self.hbox = QHBoxLayout()
        self.hbox.addWidget(self.jins_radio_erkak)
        self.hbox.addWidget(self.jins_radio_ayol)

        self.yoshi_spinbox = QSpinBox(self)
        self.yoshi_spinbox.setMinimum(10)  # Minimum yosh
        self.yoshi_spinbox.setMaximum(120)  # Maksimum yosh

        self.mamlakat_combobox = QComboBox(self)
        self.mamlakat_combobox.addItems(["O'zbekiston", 'Rossiya', 'AQSh',"Kanada"])

        self.saqlash_btn = QPushButton('Saqlash', self)
        self.saqlash_btn.clicked.connect(self.saqlash)

        layout = QFormLayout()
        layout.addRow('Ism:', self.ism_input)
        layout.addRow('Sharif:', self.sharif_input)
        layout.addRow('Jins:', self.hbox)
        # layout.addRow()
        layout.addRow('Yoshi:', self.yoshi_spinbox)
        layout.addRow('Mamlakat:', self.mamlakat_combobox)
        layout.addRow('', self.saqlash_btn)

        self.setLayout(layout)

    def saqlash(self):
        ism = self.ism_input.text()
        if not ism:
            QMessageBox.information(self, "Ism", "Iltimos, Ismingizni kiriting!")
        sharif = self.sharif_input.text()
        if not sharif:
            QMessageBox.information(self, "Sharif", "Iltimos, Sharifingizni kiriting!")
        jins = 'Erkak' if self.jins_radio_erkak.isChecked() else 'Ayol'
        yoshi = self.yoshi_spinbox.value() 
        mamlakat = self.mamlakat_combobox.currentText()
        fayl_nomi = f"{sharif}.txt"
        if sharif:
            with open(fayl_nomi, 'w') as file:
                file.write(f'Ism: {ism}\nSharif: {sharif}\nJins: {jins}\nYoshi: {yoshi}\nMamlakat: {mamlakat}')

app = QApplication(sys.argv)
oyna = Sorovnoma()
oyna.show()
sys.exit(app.exec_())

