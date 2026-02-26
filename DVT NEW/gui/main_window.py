from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QTabWidget

# Virtual ECU
from core.virtual_ecu import virtual_ecu

# Views
from gui.trace_view import TraceView
from gui.signal_view import SignalView
from gui.dbc_view import DBCView
from gui.can_config_view import CANConfigView
from gui.analysis_view import AnalysisView
from gui.automation_view import AutomationView


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("DVT 2.0 – CANoe Style Shell")
        self.resize(1300, 750)

        # Central widget
        central = QWidget()
        layout = QVBoxLayout()
        central.setLayout(layout)
        self.setCentralWidget(central)

        # Tabs
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)

        # Create views
        self.trace_view = TraceView()
        self.signal_view = SignalView(self)
        self.dbc_view = DBCView()
        self.can_config = CANConfigView()
        self.analysis_view = AnalysisView()
        self.automation_view = AutomationView()

        # Add tabs
        self.tabs.addTab(self.trace_view, "Trace")
        self.tabs.addTab(self.signal_view, "Signals")
        self.tabs.addTab(self.dbc_view, "DBC")
        self.tabs.addTab(self.can_config, "Hardware Config")
        self.tabs.addTab(self.analysis_view, "Analysis")
        self.tabs.addTab(self.automation_view, "Automation")

        # ✅ CORRECT placement (INSIDE __init__)
        virtual_ecu.main_window = self

        # Status
        self.statusBar().showMessage("Welcome to DVT Shell 2.0")
