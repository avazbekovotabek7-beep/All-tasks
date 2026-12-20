from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QRadioButton, QHBoxLayout, QPushButton, QFormLayout, QComboBox, QSpinBox, QMessageBox
import sys
import os
os.system("cls")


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

        

        self.saqlash_btn = QPushButton('Saqlash', self)
        self.saqlash_btn.clicked.connect(self.saqlash)

        self.telefon_input = QLineEdit(self)
        self.fakultet_input = QLineEdit(self)

        self.kurs_combobox = QComboBox(self)
        self.kurs_combobox.addItems(["1", "2", "3", "4"])

        self.manzil_combobox = QComboBox(self)
        self.manzil_combobox.addItems(
            ["Toshkent", "Samargand", "Buxoro", "Andijon"])

        self.layout = QFormLayout()
        self.layout.addRow('Ism:', self.ism_input)
        self.layout.addRow('Sharif:', self. sharif_input)
        self.layout.addRow('Yoshi:', self.yoshi_spinbox)
        self.layout.addRow('Jinsi:', self.hbox)
        self.layout.addRow('Manzili:', self.manzil_combobox)
        self.layout.addRow('Telefon raqami:', self. telefon_input)
        self.layout.addRow('Fakulteti:', self.fakultet_input)
        self.layout.addRow('Kurs:', self.kurs_combobox)
        self.layout.addRow('', self. saqlash_btn)
        self.setLayout(self.layout)
        
    def saqlash(self):
        ism = self.ism_input.text().strip()
        if not ism:
            QMessageBox. information(self, "Ism", "Iltimos, ismingizni kiriting!")
            return

        sharif = self.sharif_input.text().strip()
        if not sharif:
            QMessageBox. information(self, "Sharif", "Iltimos, sharifingizni kiriting!")
            return

        jins = 'Erkak' if self.jins_radio_erkak. isChecked() else 'Ayol'
        with open(f"{sharif}.txt", 'w', encoding='utf-8') as file:
            file.write(
                f"Ism: {ism}\n"
                f"Sharif: {sharif}\n"
                f"Yoshi: {self.yoshi_spinbox.value()}\n"
                f"Jinsi: {jins}\n"
                f"Manzili: {self.manzil_combobox.currentText()}\n"
                f"Telefon raqami: {self.telefon_input.text()}\n"
                f"Fakulteti: {self.fakultet_input.text()}\n"
                f"Kurs: {self.kurs_combobox.currentText()} \n"
            )

        QMessageBox. information(self, "Saqlandi", "Ma'lumotlar faylga yozildi!")               

app = QApplication(sys.argv)
oyna = Sorovnoma()
oyna.show()
sys.exit(app.exec_())

