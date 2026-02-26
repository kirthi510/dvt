from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout

class AnalysisView(QWidget):
    def __init__(self):
        super().__init__()
        
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Analysis View – Coming Soon"))
        self.setLayout(layout)

