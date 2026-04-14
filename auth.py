from PyQt6.QtWidgets import *

from client import ClientWindow
from db import dao
from gen.auth_window import Ui_AuthForm
from main_window import MainWindow


class AuthWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_AuthForm()
        self.ui.setupUi(self)
        self.ui.pushButton_vhod.clicked.connect(self.login)
        self.ui.pushButton_2.clicked.connect(self.guest)
        self.main_window = None


    def login(self):
        login = self.ui.lineEdit_login.text().strip()
        password = self.ui.lineEdit_pass.text().strip()
        user = dao.login(login, password)

        if not login or not password:
            QMessageBox.warning(self, 'ошибка', 'поля пустые')

        if not user:
            QMessageBox.warning(self, 'ошибка', 'такого пользователя не существует')

        if user['role_id'] == 1:
            self.main_window = MainWindow()
            self.main_window.show()
            self.close()

        if user['role_id'] == 2:
            self.client_window = ClientWindow()
            self.client_window.show()
            self.close()

        if user['role_id'] == 3:
            self.guest()

    def guest(self):
        self.main_window = MainWindow()
        self.main_window.show()
        self.main_window.ui.pushButton_add.hide()
        self.main_window.ui.pushButton_edit.hide()
        self.main_window.ui.pushButton_del.hide()
        self.close()