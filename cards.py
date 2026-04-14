from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QWidget

from gen.card import Ui_CardForm


class CardWindow(QWidget):
    def __init__(self, medicine):
        super().__init__()
        self.ui = Ui_CardForm()
        self.ui.setupUi(self)
        self.medicine = medicine
        self.insert_items()

    def insert_items(self):
        self.ui.label_name.setText(self.medicine['medicine_name'])
        self.ui.label_price.setText(str(self.medicine['price']))
        self.ui.label_discount.setText(str(self.medicine['discount']))

        image_path = 'C:\\Users\\georg\\PycharmProjects\\PythonProject9\\image\\' + self.medicine['image'] + '.png'
        pixmap = QPixmap(image_path).scaled(100, 100)
        self.ui.label_image.setPixmap(pixmap)
