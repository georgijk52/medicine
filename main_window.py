from PyQt6.QtWidgets import QWidget, QDialog, QMessageBox

from addedit import AddEditWindow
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
        self.selected = None
        self.__conn()

    def insert_card(self):
        while self.ui.verticalLayout_4.count():
            item = self.ui.verticalLayout_4.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        medicines = dao.get_all_medicines()
        for medicine in medicines:
            self.card = CardWindow(medicine)
            self.card.clicked.connect(self.click)
            self.ui.verticalLayout_4.addWidget(self.card)


    def __conn(self):
        self.ui.pushButton_add.clicked.connect(self.add_med)
        self.ui.pushButton_edit.clicked.connect(self.edit_med)
        self.ui.pushButton_del.clicked.connect(self.del_med)

    def add_med(self):
        self.add_edit_window = AddEditWindow()
        if self.add_edit_window.exec() == QDialog.DialogCode.Accepted:
            medicine_name, price, manufacture, category, discount, photo = self.add_edit_window.get()
            print(photo)
            photo = photo.split("/")[-1]
            dao.insert_med(medicine_name, price, manufacture, category, discount, photo)
            self.insert_card()
            QMessageBox.information(self, 'успешно', 'леккарство добавлено')


    def click(self, medicine):
        self.selected = medicine

    def edit_med(self):
        if not self.selected:
            QMessageBox.warning(self, 'ошибка', 'выберите лекарство')
            return

        self.add_edit_window = AddEditWindow()

        if self.add_edit_window.exec() == QDialog.DialogCode.Accepted:
            medicine_name, price, manufacture, category, discount, photo = self.add_edit_window.get()
            print(photo)
            photo = photo.split("/")[-1]
            dao.edit_medicine(self.selected['medicine_id'], medicine_name, price, manufacture, category, discount, photo)
            self.insert_card()
            QMessageBox.information(self, 'успешно', 'леккарство отредактировано')


    def del_med(self):
        if not self.selected:
            QMessageBox.warning(self, 'ошибка', 'выберите лекарство')
            return

        dao.del_medicine(self.selected['medicine_id'])
        self.insert_card()
        QMessageBox.information(self, 'успешно', 'лекарство удалено')




