class ChatSession:
    def __init__(self):
        self.messages = []

    def add_message(self, message):
        self.messages.append(message)

    def clear(self):
        self.messages.clear()

    def get_count(self):
        return len(self.messages)