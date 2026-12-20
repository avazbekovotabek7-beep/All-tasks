import os
os.system("cls")

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QComboBox, QPushButton, QLabel


class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Python")
        self.setGeometry(100, 100, 600, 400)
        self.setStyleSheet("font-size:25px")

        self.init_ui()
        self.show()

    def init_ui(self):
        # Layout
        layout = QVBoxLayout()

        # ComboBox
        geek_list = ("Geek", "Geeky Geek", "Legend Geek", "Ultra Legend Geek")
        self.combo_box = QComboBox()
        self.combo_box.addItems(geek_list)

        # Button
        self.button = QPushButton("Show content")
        self.button.clicked.connect(self.show_content)

        # Label
        self.label = QLabel()

        # Add widgets to layout
        layout.addWidget(self.combo_box)
        layout.addWidget(self.label)
        layout.addWidget(self.button)

        self.setLayout(layout)

    def show_content(self):
        content = self.combo_box.currentText()
        index = self.combo_box.currentIndex()
        self.label.setText(f"Content: {index} {content}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Window()
    sys.exit(app.exec())
