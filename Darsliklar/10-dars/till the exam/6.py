import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("QVBoxLayout misol")
        self.setGeometry(200, 200, 300, 200)
        
        # --- Layout yaratamiz ---
        layout = QVBoxLayout()
        
        # --- Widgetlar ---
        self.label = QLabel("Bu 1-label")
        self.btn1 = QPushButton("Tugma 1")
        self.btn2 = QPushButton("Tugma 2")
        
        # --- Layout qo'shish ---
        layout.addWidget(self.label)
        layout.addWidget(self.btn1)
        layout.addWidget(self.btn2)
    
    
        # --- Layoutni oynaga o'rnatish ---
        self.setLayout(layout)
        
        
app = QApplication(sys.argv)
window = MyWindow()
window.show()
sys.exit(app.exec_())