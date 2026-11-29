from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QGridLayout, 
    QVBoxLayout, QPushButton, QStackedWidget, QLabel,
)
from PyQt6.QtCore import Qt
from gui.inventory.inventory_page import Inventory_Page
from gui.bills.billing_page import Billing_Window
from gui.reports.reportwindow import Report_Window
from gui.settings.settings_page import Settings_Page

class MainWindow(QMainWindow):
    def __init__(self, inventory, bill_controller, settings_manager):
        super().__init__()
        self.inventory = inventory
        self.bill_controller = bill_controller
        self.settings_manager = settings_manager
        self._build_ui()
        self._connect_signals()

    def _build_ui(self):
        self.setWindowTitle("Inventory Management System")
        self.resize(800,400)
        
        # Main Window of the Screen That Hold the Sidebar and the Content menu.
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main Layout That is Horizontal.
        self.main_parent_layout = QHBoxLayout(central_widget)
        # Setting Up the Sidebar and Content Menu.
        self.set_sidebar()
        self.set_context_menu()
        
    def set_sidebar(self):
        sidebar = QWidget()
        sidebar.setFixedWidth(200)
        
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(10, 10, 10, 10)
        sidebar_layout.setSpacing(10)
        
        self.Dashboard_button = QPushButton("Dashboard")
        self.Inventory_button = QPushButton("Inventory")
        self.Billing_button = QPushButton("Billing")
        self.Report_button = QPushButton("Reports")
        self.settings_button = QPushButton("Setting")
        self.Logout_buton = QPushButton("Logout")
        
        self.Main_label = QLabel("Main")
        self.Main_label.setObjectName("sectionTitle")
        self.Reports_label = QLabel("Reports")
        self.Reports_label.setObjectName("sectionTitle")
        self.Additional_label = QLabel("Additionals")
        self.Additional_label.setObjectName("sectionTitle")
        
        self.seperating_line = QLabel("───────────────────────────────────────────")
        self.seperating_line.setObjectName("dividerLine")
        
        sidebar_layout.addWidget(self.Main_label)
        sidebar_layout.addWidget(self.Dashboard_button)
        sidebar_layout.addWidget(self.Inventory_button)
        sidebar_layout.addWidget(self.Billing_button)
        sidebar_layout.addWidget(self.Reports_label)
        sidebar_layout.addWidget(self.Report_button)
        sidebar_layout.addStretch()
        sidebar_layout.addWidget(self.seperating_line)
        sidebar_layout.addWidget(self.Additional_label)
        sidebar_layout.addWidget(self.settings_button)
        sidebar_layout.addWidget(self.Logout_buton)
        
        self.main_parent_layout.addWidget(sidebar)
    
    def set_context_menu(self):
        
        self.stacked_widget = QStackedWidget()
        
        self.p1 = QWidget()
        p1_layout = QVBoxLayout(self.p1)
        p1_layout.addWidget(QLabel("WORK IN PROGRESS"))
        
        self.p2 = Inventory_Page(self.inventory)
        
        self.p3 = Billing_Window(self.inventory, self.bill_controller)
                
        self.p4 = Report_Window(self.inventory, self.bill_controller)
                
        self.p5 = Settings_Page(self.settings_manager)
        """QWidget()
        p5_layout = QVBoxLayout(self.p5)
        p5_layout.addWidget(QLabel("WORK IN PROGRESS"))"""
        
        self.stacked_widget.addWidget(self.p1)
        self.stacked_widget.addWidget(self.p2)
        self.stacked_widget.addWidget(self.p3)
        self.stacked_widget.addWidget(self.p4)
        self.stacked_widget.addWidget(self.p5)
        
        self.main_parent_layout.addWidget(self.stacked_widget)
    
    def _connect_signals(self):
        
        self.p3.Bill_Saved.connect(self.p2.refresh_table)
        
        self.Dashboard_button.clicked.connect(lambda:  self.stacked_widget.setCurrentIndex(0))
        self.Inventory_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))
        self.Billing_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(2))
        self.Report_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(3))
        self.settings_button.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(4))