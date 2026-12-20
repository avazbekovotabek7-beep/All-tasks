import sys
from turtle import title
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QPushButton, QLabel, QLineEdit
)
from PyQt5.QtCore import Qt 
import sys


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Create Free Account")
        self.setGeometry(200, 200, 400, 300)
        self.setStyleSheet("background-color: #1c262d; color: white;")

        layout = QVBoxLayout()
        layout.setContentsMargins(40, 30, 40, 30)
        layout. setSpacing(15)

        title = QLabel("Create a Free Account")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 22px; font-weight: bold;")

        self.inp_username = QLineEdit()


        self.inp_username.setPlaceholderText("Enter Your Username ... ")

        self.inp_password = QLineEdit()
        self.inp_password.setPlaceholderText("Enter Your Password) ... ")
        self.inp_password. setEchoMode(QLineEdit.Password)

        self.inp_email = QLineEdit()
        self.inp_email.setPlaceholderText("Enter Your Email ... ")

        self.inp_phone_num = QLineEdit()
        self.inp_phone_num.setPlaceholderText("Enter Your Phone Number ... ")

        for inp in (self.inp_username, self.inp_password,
                    self.inp_email, self.inp_phone_num):
            inp.setStyleSheet( 
            "background: white; color: black; padding: 10px;"
"border-radius: 5px; font-size: 14px;" )


        btn_register = QPushButton("Register")
        btn_register.setStyleSheet(
"background: #34a853; color: white; font-weight: bold;"
"padding: 12px; border-radius: 5px;")

        btn_register.clicked.connect(self.show_result)

        btn_login = QPushButton("< I'm already register back to login !! ")
        btn_login.setStyleSheet("border: none; color: white;")
        btn_login.setCursor(Qt.PointingHandCursor)

        self.result_label = QLabel("")
        self.result_label.setWordWrap(True)

        layout. addWidget(title)
        layout.addWidget(self.inp_username)
        layout.addWidget(self.inp_password)
        layout. addWidget(self.inp_email)
        layout.addWidget(self.inp_phone_num)
        layout. addWidget (btn_register)
        layout. addWidget(btn_login)
        layout.addWidget(self.result_label)
        self.setLayout(layout)

    def show_result(self):
        username = self.inp_username.text()
        password = self.inp_password.text()
        email = self.inp_email.text()
        phone = self.inp_phone_num.text()

        self.result_label.setText(
            f"Ism: {username}\nParol: {password}\nEmail: {email}\nTelefon: {phone}"
        )

app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec_())