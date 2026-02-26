from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout

class AlertsView(QWidget):
    def __init__(self):
        super().__init__()
        
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Alerts View – Coming Soon"))
        self.setLayout(layout)
