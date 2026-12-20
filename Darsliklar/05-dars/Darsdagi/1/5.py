import os
os.system("cls")

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QLabel,
    QWidget,
    QLineEdit,
    QPushButton,
    QMessageBox,
)

app = QApplication(sys.argv)
oyna = QWidget()
oyna.setWindowTitle("Parol")
oyna.resize(400, 450)

username = QLineEdit(oyna)
username.move(10, 30)
username.resize(150, 30)
username.setPlaceholderText("username:")

password = QLineEdit(oyna)
password.move(10, 70)
password.resize(150, 30)
password.setPlaceholderText("password:")


btn = QPushButton("Login", oyna)
btn.move(10, 110)
btn.resize(150, 30)


def valid_username():
    login = username.text()
    if len(login) == 0:
        QMessageBox().warning(oyna, "Warning", "user name maydoni bo'sh qolgan")
        return False
    return True


def valid_password():
    parol = password.text()
    if len(parol) == 0:
        QMessageBox().warning(oyna, "Warning", "passwor maydoni bo'sh qolgan")
        return False
    return True


def check():
    if valid_password() and valid_username():
        if password.text() == "admin" and username.text() == "admin":
            QMessageBox().about(oyna, "admin", "Hush kelibsiz")
        else:
            QMessageBox().warning(oyna, "warning", f"Login yoki parol Xato!")


btn.clicked.connect(check)
oyna.show()
sys.exit(app.exec_())