from PyQt5.QtWidgets import QApplication,QLineEdit,QPushButton,QWidget,QLabel,QMessageBox,QGridLayout
import sys

import datetime
import pymysql
from pymysql import MySQLError



try :
    connection = pymysql.connect(
        host="localhost",
        user="root",
        password="M1oilamda.",
        database="n243"
    )
    print("Database ga ulandi ")
except MySQLError as e:
    print("❌ Xato yuz berdi:", e)



cursor = connection.cursor()



class add_movie(QWidget):
    def init(self):
        super().init()
        self.setStyleSheet("""
            QLineEdit {
                font-size: 20px;
                padding: 10px;
                min-height: 35px;
            }

            QPushButton {
                font-size: 20px;
                padding: 10px;
                min-height: 35px;
            }

            QLabel {
                font-size: 20px;
            }
        """)
        self.resize(600, 400)
        self.movie_name = QLineEdit(self)
        self.movie_name.setPlaceholderText("Kino nomi")

        self.movie_rej = QLineEdit(self)
        self.movie_rej.setPlaceholderText("Rejissor ")

        self.movie_year = QLineEdit(self)
        self.movie_year.setPlaceholderText("Yili")
        
        self.movie_janr = QLineEdit(self)
        self.movie_janr.setPlaceholderText("Janr")

        self.btn = QPushButton("XXXX")
        
        loyaut = QGridLayout()
        
        loyaut.addWidget(self.movie_name,0,0)
        loyaut.addWidget(self.movie_rej,1,0)
        loyaut.addWidget(self.movie_year,2,0)
        loyaut.addWidget(self.movie_janr,3,0)
        loyaut.addWidget(self.btn,4,0)
        
        self.setLayout(loyaut)
        
        self.btn.clicked.connect(self.push_btn)
        
    def name_valid(self):
        if len(self.movie_name.text())<3:
            QMessageBox(self).warning(self,"Name error","Kino nomi xato\n Nomi 3 tadan kata bolishi kerag")
            return False
        return True
    def valid_rej(self):
        if len(self.movie_rej.text()) < 3:
            QMessageBox.warning(self, "Rejissor error", "Rejissor ismi 3 tadan katta bo'lishi kerak")
            return False
        return True
    def year_valid(self):
        try:
            year=self.movie_year.text()
            year =int(year)
            if year > datetime.datetime.now().year or year < 1895:
                QMessageBox.warning(self,"year error","Yil hato kirgizilgan")
                return False
            return True
        except ValueError as mes:
            QMessageBox.warning(self,"Warning type",f"Kino yili xato kiritilgan\n{mes}")
            return False
            
        
    def valid_janr(self):
        if len(self.movie_name.text())<3:
            QMessageBox(self).warning(self,"janr error","Janr nomi xato\n Nomi 3 tadan kata bolishi kerag")
            return False
        return True
    
    def push_btn(self):
        if self.valid_janr() and self.name_valid() and self.year_valid() and self.valid_rej():
            sql="""
            INSERT INTO movies (name,rej,year,janr)
          VALUES (%s,%s,%s,%s);
            """
            cursor.execute(sql,(
                self.movie_name.text(),
                self.movie_rej.text(),
                int(self.movie_year.text()),
                self.movie_janr.text(),
                )
                           )
            connection.commit()
            QMessageBox.information(self,"Add","Kino qoshildi")
        else:
            QMessageBox.warning(self,"error","Error")
    

app = QApplication(sys.argv)
window = add_movie()
window.show()
sys.exit(app.exec_())