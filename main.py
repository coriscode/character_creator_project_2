import sys
from PyQt6.QtWidgets import QApplication
from gui import MenuWindow

app = QApplication(sys.argv)

window = MenuWindow()
window.show()

sys.exit(app.exec())

