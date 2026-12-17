import sys
from PyQt6.QtWidgets import QApplication, QLabel, QWidget

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Rocket Ground Station")
window.resize(400, 200)
QLabel("Ground Station Ready!", parent=window).move(130, 85)
window.show()
sys.exit(app.exec())