import sys
from PyQt6.QtWidgets import QApplication
from main import MainWindow

app = QApplication(sys.argv)
window = MainWindow()

# Perform minimal headless tests
print("MainWindow initialized.")
