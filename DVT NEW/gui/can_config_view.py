from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
from core.channel_manager import channel_manager


class CANConfigView(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        layout.addWidget(QLabel("Select Hardware Channel"))

        btn_virtual = QPushButton("Use Virtual Channel")
        btn_virtual.clicked.connect(lambda: channel_manager.set_channel("Virtual"))
        layout.addWidget(btn_virtual)

        btn_arduino = QPushButton("Use Arduino Channel")
        btn_arduino.clicked.connect(lambda: channel_manager.set_channel("Arduino"))
        layout.addWidget(btn_arduino)

        btn_vector = QPushButton("Use Vector Channel")
        btn_vector.clicked.connect(lambda: channel_manager.set_channel("Vector"))
        layout.addWidget(btn_vector)
