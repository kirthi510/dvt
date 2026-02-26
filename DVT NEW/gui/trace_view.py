from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QLabel
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor


class TraceView(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("Live CAN Trace")
        title.setAlignment(Qt.AlignLeft)
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title)

        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "Timestamp",
            "Delta (ms)",
            "CAN ID",
            "Dir",
            "DLC",
            "Data",
            "Signal",
            "Value"
        ])

        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)

        layout.addWidget(self.table)

        # Store last timestamp per CAN ID
        self.last_timestamp = {}

    def add_row(self, timestamp, can_id, direction, dlc, data, signal, value):
        row = self.table.rowCount()
        self.table.insertRow(row)

        # Delta time calculation
        if can_id in self.last_timestamp:
            delta_ms = (timestamp - self.last_timestamp[can_id]) * 1000
            delta_ms = f"{delta_ms:.2f}"
        else:
            delta_ms = "—"

        self.last_timestamp[can_id] = timestamp

        values = [
            f"{timestamp:.6f}",
            delta_ms,
            can_id,
            direction,
            str(dlc),
            data,
            signal,
            value
        ]

        for col, val in enumerate(values):
            item = QTableWidgetItem(str(val))
            item.setTextAlignment(Qt.AlignCenter)

            # Color rows by direction
            if direction == "Rx":
                item.setBackground(QColor(220, 235, 255))  # Light blue
            elif direction == "Tx":
                item.setBackground(QColor(220, 255, 220))  # Light green

            self.table.setItem(row, col, item)

        self.table.scrollToBottom()
