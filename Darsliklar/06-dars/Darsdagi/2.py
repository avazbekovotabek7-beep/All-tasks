import os
os.system("cls")

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QGridLayout,
    QPushButton,
    QLabel,
    QVBoxLayout,
)


class MyApp(QWidget):
    def __init__(self):
        super().__init__()

        self.res = QLabel()
        self.res.setStyleSheet(
            "background-color: white;border-style: solid;border-width: 1px;"
        )
        self.res.setFixedSize(400, 30)

        self.btn_clear = QPushButton("C")
        self.btn_back = QPushButton("<")
        self.btn_percent = QPushButton("%")
        self.btn_divide = QPushButton("/")

        self.btn1 = QPushButton("1")
        self.btn2 = QPushButton("2")
        self.btn3 = QPushButton("3")
        self.btn_qoshish = QPushButton("+")

        self.btn4 = QPushButton("4")
        self.btn5 = QPushButton("5")
        self.btn6 = QPushButton("6")
        self.btn_ayrim = QPushButton("-")

        self.btn7 = QPushButton("7")
        self.btn8 = QPushButton("8")
        self.btn9 = QPushButton("9")
        self.btn_kopaytirish = QPushButton("*")

        self.btn_change = QPushButton("+/-")
        self.btn_zero = QPushButton("0")
        self.btn_point = QPushButton(".")
        self.btn_teng = QPushButton("=")

        self.store = [None, None, None]
        grid = QGridLayout()

        grid.addWidget(self.btn_clear, 0, 0)
        grid.addWidget(self.btn_back, 0, 1)
        grid.addWidget(self.btn_percent, 0, 2)
        grid.addWidget(self.btn_divide, 0, 3)

        grid.addWidget(self.btn7, 1, 0)
        grid.addWidget(self.btn8, 1, 1)
        grid.addWidget(self.btn9, 1, 2)
        grid.addWidget(self.btn_kopaytirish, 1, 3)

        grid.addWidget(self.btn4, 2, 0)
        grid.addWidget(self.btn5, 2, 1)
        grid.addWidget(self.btn6, 2, 2)
        grid.addWidget(self.btn_ayrim, 2, 3)

        grid.addWidget(self.btn1, 3, 0)
        grid.addWidget(self.btn2, 3, 1)
        grid.addWidget(self.btn3, 3, 2)
        grid.addWidget(self.btn_qoshish, 3, 3)

        grid.addWidget(self.btn_change, 4, 0)
        grid.addWidget(self.btn_zero, 4, 1)
        grid.addWidget(self.btn_point, 4, 2)
        grid.addWidget(self.btn_teng, 4, 3)

        main_loyaut = QVBoxLayout()
        main_loyaut.addWidget(self.res)
        main_loyaut.addLayout(grid)

        self.setLayout(main_loyaut)
        self.btn1.clicked.connect(self.bir)
        self.btn2.clicked.connect(self.ikki)
        self.btn3.clicked.connect(self.uch)
        self.btn4.clicked.connect(self.tort)
        self.btn5.clicked.connect(self.besh)
        self.btn6.clicked.connect(self.olti)
        self.btn7.clicked.connect(self.yetti)
        self.btn8.clicked.connect(self.sakkiz)
        self.btn9.clicked.connect(self.toqqiz)
        self.btn_zero.clicked.connect(self.zero)
        self.btn_back.clicked.connect(self.back)
        self.btn_clear.clicked.connect(self.clear)
        self.btn_qoshish.clicked.connect(self.qoshish)
        self.btn_teng.clicked.connect(self.teng)
        self.btn_point.clicked.connect(self.nuqta)

    def nuqta(self):
        old = self.res.text()
        old += "."
        self.res.setText(old)

    def teng(self):
        old = self.res.text()
        self.store[2] = int(old)

        res = eval("".join([str(x) for x in self.store]))
        self.store = [res, None, None]
        self.res.setText(str(res))

    def qoshish(self):
        old = self.res.text()
        old += "+"
        self.store[0] = int(old[0 : len(old) - 1])
        self.store[1] = "+"
        # self.res.setText(old)

    def clear(self):
        self.res.setText("")

    def bir(self):
        if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
            self.store[2] = 0
            self.res.setText("")

        old = self.res.text()
        old += "1"
        self.res.setText(old)

    def ikki(self):
        if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
            self.store[2] = 0
            self.res.setText("")
        old = self.res.text()
        old += "2"
        self.res.setText(old)
    

    def uch(self):
        if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
            self.store[2] = 0
            self.res.setText("")
        old = self.res.text()
        old += "3"
        self.res.setText(old)

    def tort(self):
        if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
            self.store[2] = 0
            self.res.setText("")
        old = self.res.text()
        old += "4"
        self.res.setText(old)

    def besh(self):
        if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
            self.store[2] = 0
            self.res.setText("")
        old = self.res.text()
        old += "5"
        self.res.setText(old)

    def olti(self):
        if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
            self.store[2] = 0
            self.res.setText("")
        old = self.res.text()
        old += "6"
        self.res.setText(old)

    def yetti(self):
        if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
            self.store[2] = 0
            self.res.setText("")
        old = self.res.text()
        old += "7"
        self.res.setText(old)

    def sakkiz(self):
        if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
            self.store[2] = 0
            self.res.setText("")
        old = self.res.text()
        old += "8"
        self.res.setText(old)

    def toqqiz(self):
        if self.store[1] in ["+", "-", "*", "/"] and self.store[2] == None:
            self.store[2] = 0
            self.res.setText("")
        old = self.res.text()
        old += "9"
        self.res.setText(old)

    def zero(self):
        old = self.res.text()
        old += "0"
        self.res.setText(old)

    def back(self):
        old = list(self.res.text())
        old.pop(-1)
        old = "".join(old)
        self.res.setText(old)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    myApp = MyApp()
    myApp.show()
    sys.exit(app.exec_())
