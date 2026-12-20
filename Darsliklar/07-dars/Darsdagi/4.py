import os
os.system("cls")

from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QPushButton, QLabel, QLineEdit
)
import sys


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("3 Layout birlashgan misol")
        self.setGeometry(200, 200, 400, 300)

        # ===============================
        #   ASOSIY VERTICAL LAYOUT (VBOX)
        # ===============================
        main_layout = QVBoxLayout()

        # ========================================
        #   1) YUQORI QISM — HBOX (yonma-yon tugmalar)
        # ========================================
        top_buttons = QHBoxLayout()

        btn_home = QPushButton("Home")
        btn_about = QPushButton("About")
        btn_exit = QPushButton("Exit")
        btn_exit.clicked.connect(self.close)

        top_buttons.addWidget(btn_home)
        top_buttons.addWidget(btn_about)
        top_buttons.addWidget(btn_exit)

        # Asosiy layoutga qo‘shamiz
        main_layout.addLayout(top_buttons)

        # ======================================
        #   2) O‘RTA QISM — GRID (forma maydonlari)
        # ======================================
        form_grid = QGridLayout()

        # Label va Inputlar
        lbl_name = QLabel("Ism:")
        lbl_age = QLabel("Yosh:")
        lbl_phone = QLabel("Telefon:")

        self.inp_name = QLineEdit()
        self.inp_age = QLineEdit()
        self.inp_phone = QLineEdit()

        # Jadvalga joylashtirish (row, col)
        form_grid.addWidget(lbl_name, 0, 0)
        form_grid.addWidget(self.inp_name, 0, 1)

        form_grid.addWidget(lbl_age, 1, 0)
        form_grid.addWidget(self.inp_age, 1, 1)

        form_grid.addWidget(lbl_phone, 2, 0)
        form_grid.addWidget(self.inp_phone, 2, 1)

        # Asosiy layoutga qo‘shamiz
        main_layout.addLayout(form_grid)

        # ==========================================
        #   3) PASTKI QISM — VBOX (Natija chiqarish)
        # ==========================================
        bottom_area = QVBoxLayout()

        self.result_label = QLabel("Ma'lumot kiriting va 'Saqlash' tugmasini bosing.")
        btn_save = QPushButton("Saqlash")
        btn_save.clicked.connect(self.show_result)

        bottom_area.addWidget(btn_save)
        bottom_area.addWidget(self.result_label)

        main_layout.addLayout(bottom_area)

        # === Windowga asosiy layoutni o‘rnatamiz ===
        self.setLayout(main_layout)

    # =========================
    #   FUNKSIYA: Natija chiqarish
    # =========================
    def show_result(self):
        name = self.inp_name.text()
        age = self.inp_age.text()
        phone = self.inp_phone.text()

        self.result_label.setText(
            f"Kiritilgan ma'lumot:\nIsm: {name}, Yosh: {age}, Telefon: {phone}"
        )


# =========================
#   App ishga tushirish
# =========================
app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec_())