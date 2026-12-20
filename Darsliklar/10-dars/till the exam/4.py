import sys
from PyQt5.QtWidgets import QApplication, QWidget

app = QApplication(sys.argv)

app.setStyleSheet(""" 
    QWidget {
        background-color: #2b2b2b;
        color: #ffffff;
        font-size: 16px;
        }
    """)

window = QWidget()
window.setWindowTitle(" Dark mode example ")
window.resize(400, 200)
window.show()

sys.exit(app.exec_())

