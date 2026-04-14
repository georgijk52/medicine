import os
import sys
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *

from auth import AuthWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AuthWindow()
    window.show()
    sys.exit(app.exec())
