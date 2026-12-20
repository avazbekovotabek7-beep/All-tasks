import os
os.system("cls")


import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QComboBox, QVBoxLayout

class Example(QWidget):
    def __init__(self):
        super().__init__()

        self.setFixedSize(500,500)
        self.setWindowTitle("QComboBox Example")
        self.setStyleSheet("font-size:25px")

        self.vbox = QVBoxLayout()

        self.setLayout(self.vbox)
        # Label
        self.qlabel = QLabel("Select a fruit")
        self.vbox.addWidget(self.qlabel)

        # ComboBox
        self.combo = QComboBox()

        fricts = ["Apple", "Pear", "Lemon", "Banana","KIWI"]

        self.combo.addItems(fricts)
        self.vbox.addWidget(self.combo)

        # Signal
        self.combo.activated[str].connect(self.onChanged)

        self.show()

    def onChanged(self, text):
        self.qlabel.setText(text)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = Example()
    sys.exit(app.exec_())



python
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QMessageBox

class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QMessageBox Misollar")
        self.setMinimumSize(300, 200)

        layout = QVBoxLayout()

        # 1) Information
        info_btn = QPushButton("Information")
        info_btn.clicked.connect(self.show_info)
        layout.addWidget(info_btn)

        # 2) Warning
        warn_btn = QPushButton("Warning")
        warn_btn.clicked.connect(self.show_warning)
        layout.addWidget(warn_btn)

        # 3) Critical
        crit_btn = QPushButton("Critical")
        crit_btn.clicked.connect(self.show_critical)
        layout.addWidget(crit_btn)

        # 4) Question
        ques_btn = QPushButton("Question")
        ques_btn.clicked.connect(self.ask_question)
        layout.addWidget(ques_btn)

        self.setLayout(layout)

    def show_info(self):
        QMessageBox.information(self, "Ma'lumot", "Bu Information xabari!")

    def show_warning(self):
        QMessageBox.warning(self, "Ogohlantirish", "Bu Warning xabari!")

    def show_critical(self):
        QMessageBox.critical(self, "Xatolik", "Bu Critical xabari!")

    def ask_question(self):
        javob = QMessageBox.question(
            self,
            "Savol",
            "Haqiqatan ham davom etmoqchimisiz?",
            QMessageBox.Yes | QMessageBox.No
        )

        if javob == QMessageBox.Yes:
            QMessageBox.information(self, "OK", "Siz YES tanladingiz.")
        else:
            QMessageBox.information(self, "OK", "Siz NO tanladingiz.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())