from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout

class AutomationView(QWidget):
    def __init__(self):
        super().__init__()
        
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Automation / Test Runner – Coming Soon"))
        self.setLayout(layout)
