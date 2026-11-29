from PyQt6.QtWidgets import QApplication
from gui.mainwindow import MainWindow
from users.authenticate import authentication
from inventory.inventory import Inventory
from data.datamanager import Data_Manager
from bill.billingmanager import Billing_Manager
from settings.settings import Settings_Manager

if __name__ == "__main__":
    database = Data_Manager()
    inventory = Inventory(database)
    billing_manager = Billing_Manager(database)
    settings_manager = Settings_Manager(database)
    
    app = QApplication([])
    
    with open("gui/Modern_dark_theme.qss", "r", encoding="utf-8") as f:
        app.setStyleSheet(f.read())
    
    window = MainWindow(inventory, billing_manager, settings_manager)
        
    window.show()
    app.exec()