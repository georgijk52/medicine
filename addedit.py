from tkinter.font import names

from PyQt6.QtCore import QFile
from PyQt6.QtWidgets import QWidget, QDialog, QFileDialog

from gen.addedit import Ui_AddEditForm


class AddEditWindow(QDialog):
    def __init__(self, medicine :dict | None = None):
        super().__init__()
        self.ui = Ui_AddEditForm()
        self.ui.setupUi(self)
        self.__conn()
        self.medicine = medicine


    def __conn(self):
        self.ui.pushButton_add_foto.clicked.connect(self.add_image)
        self.ui.pushButton_save.clicked.connect(self.accept)

    def get(self):
        medicine_name = self.ui.medicineLineEdit.text()
        price = self.ui.priceDoubleSpinBox.value()
        manufacture = self.ui.manufactureLineEdit.text()
        category = self.ui.categoryLineEdit.text()
        discount = self.ui.discountDoubleSpinBox.value()
        photo = self.ui.imageLineEdit.text()


        return medicine_name, price, manufacture, category, discount, photo

    def load(self):
        self.ui.medicineLineEdit.setText(self.medicine['medicine_name'])
        self.ui.priceDoubleSpinBox.setValue(float(self.medicine['price']))
        self.ui.manufactureLineEdit.setText(self.medicine['manufacture'])
        self.ui.categoryLineEdit.setText(self.medicine['category'])
        self.ui.discountDoubleSpinBox.setValue(float(self.medicine['discount']))
        self.ui.imageLineEdit.setText(self.medicine['image'])

    def add_image(self):
        path, _ = QFileDialog.getOpenFileName(self, "выберите фото", "image/", "All Files (*)")
        if path:
            self.ui.imageLineEdit.setText(path)


