import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QAplication Example")
        self.setGeometry(300, 200, 350, 200)
        
        label = QLabel("QApplication normal ishlitti!", self)
        label.move(50, 80)
        
app = QApplication(sys.argv)

main_win= MyApp()
main_win.show()

sys.exit(app.exec_())