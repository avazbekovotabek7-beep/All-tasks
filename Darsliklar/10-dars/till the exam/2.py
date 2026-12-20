
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout

app = QApplication(sys.argv)
app.setStyle("Fusion")

window = QWidget()
window.setWindowTitle("Fushion Style App")

btn = QPushButton("Bos!")
btn.setStyleSheet("font-size: 18px; padding: 8px;")

layout = QVBoxLayout()
layout.addWidget(btn)

window.setLayout(layout)
window.show()

sys.exit(app.exec_())