from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, 
    QPushButton, QStackedWidget, QLabel, QFrame, QButtonGroup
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
        self.resize(500, 400)  # Larger default window so tables have breathing room

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.main_parent_layout = QHBoxLayout(central_widget)
        self.main_parent_layout.setContentsMargins(0, 0, 0, 0)  # Edge-to-edge sidebar
        self.main_parent_layout.setSpacing(0)

        self.set_sidebar()
        self.set_context_menu()

    def set_sidebar(self):
        # Use QFrame so QSS can style its background & right border
        sidebar = QFrame()
        sidebar.setObjectName("sidebarPanel")
        sidebar.setFixedWidth(210)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(14, 20, 14, 20)
        sidebar_layout.setSpacing(6)

        self.Dashboard_button = QPushButton("  Dashboard")
        self.Inventory_button = QPushButton("  Inventory")
        self.Billing_button = QPushButton("  Billing")
        self.Report_button = QPushButton("  Reports")
        self.settings_button = QPushButton("  Settings")
        self.Logout_button = QPushButton("  Logout")

        # Group the 5 page buttons so only ONE stays checked/highlighted at a time
        self.nav_group = QButtonGroup(self)
        self.nav_group.setExclusive(True)
        nav_buttons = [
            (self.Dashboard_button, 0),
            (self.Inventory_button, 1),
            (self.Billing_button, 2),
            (self.Report_button, 3),
            (self.settings_button, 4),
        ]
        
        for btn, index in nav_buttons:
            btn.setProperty("nav", "true")
            btn.setCheckable(True)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            self.nav_group.addButton(btn, index)
            # Force Qt to re-read the dynamic property immediately
            btn.style().unpolish(btn)
            btn.style().polish(btn)

        # Style Logout as a nav button, but NOT checkable (it triggers an action, not a page)
        self.Logout_button.setProperty("nav", "true")
        self.Logout_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.Logout_button.style().unpolish(self.Logout_button)
        self.Logout_button.style().polish(self.Logout_button)

        # Select Dashboard by default on startup
        self.Dashboard_button.setChecked(True)

        self.Main_label = QLabel("MAIN")
        self.Main_label.setObjectName("sectionTitle")
        self.Reports_label = QLabel("REPORTS")
        self.Reports_label.setObjectName("sectionTitle")
        self.Additional_label = QLabel("ADDITIONALS")
        self.Additional_label.setObjectName("sectionTitle")

        # Empty QLabel styled via QSS (no manual "────" text needed)
        self.seperating_line = QLabel()
        self.seperating_line.setObjectName("dividerLine")

        sidebar_layout.addWidget(self.Main_label)
        sidebar_layout.addWidget(self.Dashboard_button)
        sidebar_layout.addWidget(self.Inventory_button)
        sidebar_layout.addWidget(self.Billing_button)
        sidebar_layout.addSpacing(12)
        sidebar_layout.addWidget(self.Reports_label)
        sidebar_layout.addWidget(self.Report_button)
        sidebar_layout.addStretch()
        sidebar_layout.addWidget(self.seperating_line)
        sidebar_layout.addSpacing(8)
        sidebar_layout.addWidget(self.Additional_label)
        sidebar_layout.addWidget(self.settings_button)
        sidebar_layout.addWidget(self.Logout_button)

        self.main_parent_layout.addWidget(sidebar)

    def set_context_menu(self):
        self.stacked_widget = QStackedWidget()
        # Add clean outer padding around pages while keeping sidebar flush to the left edge
        self.stacked_widget.setContentsMargins(16, 16, 16, 16)

        self.p1 = QWidget()
        p1_layout = QVBoxLayout(self.p1)
        p1_layout.addWidget(QLabel("WORK IN PROGRESS"))

        self.p2 = Inventory_Page(self.inventory)
        self.p3 = Billing_Window(self.inventory, self.bill_controller)
        self.p4 = Report_Window(self.inventory, self.bill_controller)
        self.p5 = Settings_Page(self.settings_manager)

        self.stacked_widget.addWidget(self.p1)
        self.stacked_widget.addWidget(self.p2)
        self.stacked_widget.addWidget(self.p3)
        self.stacked_widget.addWidget(self.p4)
        self.stacked_widget.addWidget(self.p5)

        self.main_parent_layout.addWidget(self.stacked_widget)

    def _connect_signals(self):
        self.p3.Bill_Saved.connect(self.p2.refresh_table)

        # Single clean connection handles all 5 sidebar buttons automatically
        self.nav_group.idClicked.connect(self.stacked_widget.setCurrentIndex)