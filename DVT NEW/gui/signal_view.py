from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QFileDialog, QLabel
)
from PyQt5.QtCore import QTimer
import time

# Channel manager
from core.channel_manager import channel_manager

# ✅ ADD THIS (Arduino sender)
from core.arduino_sender import arduino_sender


class SignalView(QWidget):
    def __init__(self, main_window=None):
        super().__init__()

        self.main_window = main_window
        self.messages = []
        self.current_index = 0

        layout = QVBoxLayout(self)

        self.label = QLabel("No file loaded")
        layout.addWidget(self.label)

        # -------- LOAD BUTTONS --------
        self.load_bin_btn = QPushButton("Load BIN File")
        self.load_bin_btn.clicked.connect(self.load_bin)
        layout.addWidget(self.load_bin_btn)

        self.load_txd_btn = QPushButton("Load TXD File")
        self.load_txd_btn.clicked.connect(self.load_txd)
        layout.addWidget(self.load_txd_btn)

        # -------- PLAYBACK BUTTONS --------
        self.send_btn = QPushButton("Send Next")
        self.send_btn.clicked.connect(self.send_next)
        layout.addWidget(self.send_btn)

        self.play_btn = QPushButton("▶ Play Auto")
        self.play_btn.clicked.connect(self.start_auto)
        layout.addWidget(self.play_btn)

        self.pause_btn = QPushButton("⏸ Pause")
        self.pause_btn.clicked.connect(self.stop_auto)
        layout.addWidget(self.pause_btn)

        self.timer = QTimer()
        self.timer.timeout.connect(self.send_next)

    # ============================================================
    # BIN LOADING
    # ============================================================
    def load_bin(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open BIN", "", "*.bin")
        if not path:
            return

        self.messages = self.parse_bin(path)
        self.current_index = 0
        self.label.setText(f"Loaded BIN: {len(self.messages)} messages")

    def parse_bin(self, path):
        messages = []
        with open(path, "rb") as f:
            raw = f.read()

        for i in range(0, len(raw), 8):
            chunk = raw[i:i + 8]
            if len(chunk) < 8:
                continue

            hex_data = " ".join(f"{b:02X}" for b in chunk)

            messages.append({
                "can_id": "0x100",
                "dlc": 8,
                "data": hex_data,
                "signal": "BIN",
                "value": chunk[0]
            })
        return messages

    # ============================================================
    # TXD LOADING
    # ============================================================
    def load_txd(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open TXD", "", "*.txd")
        if not path:
            return

        self.messages = self.parse_txd(path)
        self.current_index = 0
        self.label.setText(f"Loaded TXD: {len(self.messages)} messages")

    def parse_txd(self, path):
        messages = []

        with open(path, "r") as f:
            lines = f.readlines()

        for line in lines:
            if "ID=" not in line:
                continue

            try:
                parts = line.strip().split()
                can_id = parts[0].split("=")[1]
                data = parts[1].split("=")[1]

                messages.append({
                    "can_id": can_id,
                    "dlc": 8,
                    "data": data,
                    "signal": "TXD",
                    "value": data.split()[0] if " " in data else data
                })
            except:
                continue

        return messages

    # ============================================================
    # SEND MESSAGE (CHANNEL AWARE)
    # ============================================================
    def send_next(self):
        if not self.messages:
            print("No file loaded")
            return

        if self.current_index >= len(self.messages):
            print("All messages sent")
            self.stop_auto()
            return

        msg = self.messages[self.current_index]
        self.current_index += 1

        # Get selected channel
        channel = channel_manager.get_channel()
        print(f"Sending via {channel} channel")

        # -------- VIRTUAL MODE --------
        if channel == "Virtual":
            if self.main_window:
                self.main_window.trace_view.add_row(
                    time.time(),
                    msg["can_id"],
                    "Tx",
                    msg["dlc"],
                    msg["data"],
                    msg["signal"],
                    msg["value"]
                )

        # -------- ARDUINO MODE --------
        elif channel == "Arduino":
            arduino_sender.send(msg["can_id"], msg["data"])

        # -------- VECTOR MODE --------
        elif channel == "Vector":
            print(">>> Vector support coming soon")

    # ============================================================
    # AUTO PLAYBACK
    # ============================================================
    def start_auto(self):
        if not self.messages:
            print("Load a file first")
            return

        self.timer.start(500)
        print("▶ Auto playback started")

    def stop_auto(self):
        self.timer.stop()
        print("⏸ Auto playback stopped")
