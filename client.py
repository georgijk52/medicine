from PyQt6.QtWidgets import QWidget

from gen.client_window import Ui_Form


class ClientWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
