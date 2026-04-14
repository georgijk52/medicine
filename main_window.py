from PyQt6.QtWidgets import QWidget

from cards import CardWindow
from db import dao
from gen.main_window import Ui_MainForm


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainForm()
        self.ui.setupUi(self)
        self.card = None
        self.insert_card()

    def insert_card(self):
        medicines = dao.get_all_medicines()
        for medicine in medicines:
            self.card = CardWindow(medicine)
            self.ui.verticalLayout_4.addWidget(self.card)


