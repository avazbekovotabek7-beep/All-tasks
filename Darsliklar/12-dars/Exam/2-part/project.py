import sys
import json
from PyQt5.QtWidgets import QWidget, QLineEdit, QFormLayout, QPushButton, QMessageBox,QApplication

class Window(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Yangi film qo'shish ilovasi")
        self.resize(450,250)
        self.setStyleSheet("minimal style")

        self.title_input = QLineEdit()
        self.director_input = QLineEdit()
        self.year_input = QLineEdit()
        self.genre_input = QLineEdit()

        self.add_button = QPushButton("Qo'shish")

        layout = QFormLayout()

        layout.addRow("Film nomi:", self.title_input)
        layout.addRow("Rejissor:", self.director_input)
        layout.addRow("Yili:", self.year_input)
        layout.addRow("Janri", self.genre_input)

        layout.addRow(self.add_button)
        self.add_button.clicked.connect(self.saqlash_btn)


        self.setLayout(layout)

    def saqlash_btn(self):
        name = self.title_input.text()
        rejisor = self.director_input.text()
        yil = self.year_input.text()
        janr = self.genre_input.text()

        if len(name) == 0 or len(rejisor) == 0 or len(janr) == 0:
            QMessageBox.warning(self,"Xatolik", "Iltimos barcha ma'lumotni to'ldiring!")
            return None
        
        if yil.isdigit() == False:
            QMessageBox.warning(self, "Xatolik", "Yil raqam bo'lishi kerak!")
            return None

        film = {
            "title": name,
            "director": rejisor,
            "year": yil,
            "genre": janr
        }

        try:
            with open("movies.json", "r", encoding="utf-8") as file:
                kino = json.load(file)
        except:
            kino = []
        with open("movies.json", "w", encoding="utf-8") as f:
            kino.append(film)
            json.dump(kino,f,indent=4)
        QMessageBox.information(self, "Muvaffaqiyatli","Film muvaffaqiyatli qo'shildi!")
        self.title_input.clear()
        self.director_input.clear()
        self.year_input.clear()
        self.genre_input.clear()        
        
app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec_())