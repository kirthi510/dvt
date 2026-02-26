class ChannelManager:
    def __init__(self):
        self.active_channel = "Virtual"

    def set_channel(self, name):
        self.active_channel = name
        print(f"Active channel set to: {name}")

    def get_channel(self):
        return self.active_channel


# Global instance
channel_manager = ChannelManager()
