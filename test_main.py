import sys
from PyQt6.QtWidgets import QApplication
from main import MainWindow
from PyQt6.QtCore import QTimer

app = QApplication(sys.argv)
window = MainWindow()

def check_loaded():
    if window.book_list_widget.count() > 0:
        print("Successfully loaded books in UI.")
        app.quit()

QTimer.singleShot(5000, check_loaded) # Check after 5 seconds to give worker time
app.exec()
