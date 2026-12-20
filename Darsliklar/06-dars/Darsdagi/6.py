import os
os.system("cls")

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




