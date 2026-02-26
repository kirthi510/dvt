from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout

class DBCView(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        layout.addWidget(QLabel("DBC View – Coming Soon"))
        self.setLayout(layout)
