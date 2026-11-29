from PyQt6.QtWidgets import (
    QGridLayout, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit, QCheckBox, QComboBox, 
    QWidget, QFormLayout, QDialog, QDialogButtonBox, QMessageBox, QStackedWidget
)
from PyQt6.QtCore import Qt

class Settings_Page(QWidget):
    def __init__(self, Settings_Manager):
        super().__init__()
        
        self.settings_manager = Settings_Manager
        self.set_ui()
        self.set_connections()
        self.fill_settings()
        
    def set_ui(self):
        
        self.layout = QVBoxLayout(self)
        
        self.Top_label = QLabel("Settings")
        self.Top_label.setObjectName("pageTitle")
        
        self.shop_name_label = QLabel("Shop Name: ")
        self.shop_name_input = QLineEdit()
        self.shop_name_input.setPlaceholderText("Enter your shop name")
        
        self.shop_slogan_label = QLabel("Shop Slogan: ")
        self.shop_slogan_input = QLineEdit()
        self.shop_slogan_input.setPlaceholderText("Enter your shop slogan")
        
        self.shop_contact_label = QLabel("Shop Contact: ")
        self.shop_contact_input = QLineEdit()
        self.shop_contact_input.setPlaceholderText("Enter your shop contact")
        
        self.shop_address_label = QLabel("Shop Address: ")
        self.shop_address_input = QLineEdit()
        self.shop_address_input.setPlaceholderText("Enter your shop address")

        self.layout.addWidget(self.Top_label, alignment=Qt.AlignmentFlag.AlignTop)
        self.layout.addWidget(self.shop_name_label, alignment=Qt.AlignmentFlag.AlignTop)
        self.layout.addWidget(self.shop_name_input, alignment=Qt.AlignmentFlag.AlignTop)
        self.layout.addWidget(self.shop_slogan_label, alignment=Qt.AlignmentFlag.AlignTop)
        self.layout.addWidget(self.shop_slogan_input, alignment=Qt.AlignmentFlag.AlignTop)
        self.layout.addWidget(self.shop_contact_label, alignment=Qt.AlignmentFlag.AlignTop)
        self.layout.addWidget(self.shop_contact_input, alignment=Qt.AlignmentFlag.AlignTop)
        self.layout.addWidget(self.shop_address_label, alignment=Qt.AlignmentFlag.AlignTop)
        self.layout.addWidget(self.shop_address_input, alignment=Qt.AlignmentFlag.AlignTop)

    def set_connections(self):
        self.shop_name_input.textChanged.connect(self.on_shop_name_changed)
        self.shop_slogan_input.textChanged.connect(self.on_shop_slogan_changed)
        self.shop_contact_input.textChanged.connect(self.on_shop_contact_changed)
        self.shop_address_input.textChanged.connect(self.on_shop_address_changed)
    
    def fill_settings(self):
        settings = self.settings_manager.load_settings()
        for setting in settings:
            if setting["name"] == "shop_name":
                self.shop_name_input.setText(setting["value"])
            elif setting["name"] == "shop_slogan":
                self.shop_slogan_input.setText(setting["value"])
            elif setting["name"] == "shop_contact":
                self.shop_contact_input.setText(setting["value"])
            elif setting["name"] == "shop_address":
                self.shop_address_input.setText(setting["value"])
    
    def on_shop_name_changed(self, text):
        self.settings_manager.change_shop_name(text)
        
    def on_shop_slogan_changed(self, text):
        self.settings_manager.change_shop_slogan(text)

    def on_shop_contact_changed(self, text):
        self.settings_manager.change_shop_contact(text)
    
    def on_shop_address_changed(self, text):
        self.settings_manager.change_shop_address(text)