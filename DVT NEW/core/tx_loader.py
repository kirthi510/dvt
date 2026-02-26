class TXLoader:
    def __init__(self):
        self.messages = []

    def load_bin(self, file_path):
        """Load raw binary file and store payload bytes"""
        self.messages.clear()

        with open(file_path, "rb") as f:
            data = f.read()

        for byte in data:
            self.messages.append(byte)

        print(f"✅ Loaded {len(self.messages)} messages from BIN")
        return self.messages
