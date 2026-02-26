import serial


class ArduinoSender:
    def __init__(self, port="COM3", baud=115200):
        try:
            self.ser = serial.Serial(port, baud, timeout=1)
            print(f"Arduino connected on {port}")
        except Exception as e:
            print("Arduino connection failed:", e)
            self.ser = None

    def send(self, can_id, data_hex):
        if not self.ser:
            print("Arduino not connected")
            return

        clean = data_hex.replace(" ", "")
        msg = f"{can_id.replace('0x','')}#{clean}\n"
        self.ser.write(msg.encode())
        print("Sent to Arduino:", msg.strip())


# ✅ THIS LINE IS CRITICAL
arduino_sender = ArduinoSender()
