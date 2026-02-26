import random
import time


class VirtualECU:
    def __init__(self, main_window=None):
        self.main_window = main_window

    def process_tx(self, tx_msg):
        """
        Generate simulated ECU responses based on TX message
        """
        if not self.main_window:
            return

        can_id = tx_msg["can_id"]

        # Example logic: respond differently per message
        if can_id == "0x100":
            self._send_ack("0x200", "FuelAck", random.randint(0, 100))

        elif can_id == "0x200":
            self._send_status()

        else:
            # Generic heartbeat response
            self._send_heartbeat()

    # ---------------------------------------------------
    def _send_ack(self, can_id, signal, value):
        data = f"{value:02X} 00 00 00 00 00 00 00"
        self.main_window.trace_view.add_row(
            time.time(),
            can_id,
            "Rx",
            8,
            data,
            signal,
            value
        )

    def _send_status(self):
        status = random.choice(["OK", "WARN", "ERROR"])
        data = "AA BB CC DD EE FF 00 01"
        self.main_window.trace_view.add_row(
            time.time(),
            "0x300",
            "Rx",
            8,
            data,
            "ECU_Status",
            status
        )

    def _send_heartbeat(self):
        data = "01 00 00 00 00 00 00 00"
        self.main_window.trace_view.add_row(
            time.time(),
            "0x700",
            "Rx",
            8,
            data,
            "Heartbeat",
            "Alive"
        )


# Global instance (assigned later)
virtual_ecu = VirtualECU()
